"""End-to-end pipeline orchestration.

Each retailer is processed in two stages:
    1. ``enrich_retailer`` — calls the enrichment agent with
       ``response_format=RetailerProfile`` for typed structured output.
    2. ``classify_retailer`` — calls the classification agent and parses the
       four-field JSON response into the same ``RetailerProfile``.

Failures in either stage are caught and recorded on the profile rather than
halted, so a single bad row never aborts the run.
"""

import asyncio
import json
import logging
from datetime import datetime, timezone

from agent_framework import Agent, AgentFrameworkException
from pydantic import ValidationError

from .agents import (
    build_chat_client,
    build_classification_agent,
    build_enrichment_agent,
)
from .channels import CHANNEL_DEFINITIONS
from .excel_io import load_input_retailers, write_output_workbook
from .models import RetailerProfile

logger = logging.getLogger(__name__)

INTER_ROW_SLEEP_SECONDS = 1.5
LOW_CONFIDENCE_THRESHOLD = 0.65


async def enrich_retailer(
    agent: Agent,
    name: str,
    address: str,
) -> RetailerProfile:
    """Stage 1: run the enrichment agent and return a ``RetailerProfile``.

    On any agent or validation failure, returns a minimal profile with the
    error captured in ``enrichment_error`` and ``flagged_for_review=True``.
    """
    prompt = (
        "Research the following retailer and return a complete RetailerProfile JSON.\n\n"
        f"Retailer Name: {name}\n"
        f"Full Address: {address}"
    )
    try:
        response = await agent.run(prompt, response_format=RetailerProfile)
        profile = response.value
        if profile is None:
            raise AgentFrameworkException("response.value was None")
        profile.input_address = address
        return profile
    except (AgentFrameworkException, ValidationError) as exc:
        logger.error("Enrichment failed for %s: %s", name, exc)
        return RetailerProfile(
            retailer_name=name,
            input_address=address,
            confidence_score=0.0,
            enrichment_error=str(exc),
            flagged_for_review=True,
        )


async def classify_retailer(
    agent: Agent,
    profile: RetailerProfile,
    channel_defs_text: str,
) -> RetailerProfile:
    """Stage 2: run the classification agent and merge results into ``profile``.

    Mutates and returns the same profile instance for chaining.
    """
    prompt = (
        "Classify the following retailer into a channel.\n\n"
        f"Retailer Profile:\n{profile.model_dump_json(indent=2)}\n\n"
        f"Channel Definitions:\n{channel_defs_text}"
    )
    try:
        response = await agent.run(prompt)
        raw_text = response.last_message.text
        data = json.loads(raw_text)
        profile.channel_assigned = data.get("channel_assigned")
        profile.channel_confidence = data.get("channel_confidence")
        profile.channel_reasoning = data.get("channel_reasoning")
        profile.runner_up_channels = data.get("runner_up_channels", [])
        if (
            profile.channel_confidence is not None
            and profile.channel_confidence < LOW_CONFIDENCE_THRESHOLD
        ):
            profile.flagged_for_review = True
    except (AgentFrameworkException, json.JSONDecodeError, ValidationError) as exc:
        logger.error(
            "Classification failed for %s: %s", profile.retailer_name, exc
        )
        profile.classification_error = str(exc)
        profile.flagged_for_review = True
    return profile


async def run_full_pipeline(
    input_filepath: str,
    output_filepath: str,
    dry_run: bool = False,
) -> None:
    """Read input, enrich + classify each row, then write the three-sheet output.

    Args:
        input_filepath: Path to the input Excel (col A: name, col B: address).
        output_filepath: Path for the output Excel. Ignored when ``dry_run`` is True.
        dry_run: When True, process only the first 3 rows and print to console.
    """
    run_start = datetime.now(timezone.utc)

    retailers = load_input_retailers(input_filepath)
    logger.info("Loaded %d retailer(s) from %s", len(retailers), input_filepath)

    if dry_run:
        retailers = retailers[:3]
        logger.info("--dry-run active: processing first %d rows only", len(retailers))

    client = build_chat_client()
    enrichment_agent = build_enrichment_agent(client)
    classification_agent = build_classification_agent(client)

    channel_defs_text = json.dumps(CHANNEL_DEFINITIONS, indent=2)
    total = len(retailers)
    results: list[RetailerProfile] = []

    for idx, (name, address) in enumerate(retailers, start=1):
        logger.info("[%d/%d] Enriching: %s", idx, total, name)
        profile = await enrich_retailer(enrichment_agent, name, address)

        logger.info("[%d/%d] Classifying: %s", idx, total, name)
        profile = await classify_retailer(
            classification_agent, profile, channel_defs_text
        )

        if profile.flagged_for_review:
            logger.warning(
                "[%d/%d] Flagged: %s (conf %.2f)",
                idx,
                total,
                name,
                profile.confidence_score,
            )
        logger.info(
            "[%d/%d] Done: %s → %s (conf %.2f)",
            idx,
            total,
            name,
            profile.channel_assigned or "UNCLASSIFIED",
            profile.confidence_score,
        )
        results.append(profile)

        if idx < total:
            await asyncio.sleep(INTER_ROW_SLEEP_SECONDS)

    if dry_run:
        for p in results:
            print(json.dumps(p.model_dump(), indent=2, default=str))
        logger.info("Dry run complete — no output file written.")
        return

    write_output_workbook(
        output_filepath,
        profiles=results,
        input_filepath=input_filepath,
        run_start=run_start,
    )
    flagged_count = sum(1 for p in results if p.flagged_for_review)
    logger.info(
        "Results saved to %s (%d rows, %d flagged)",
        output_filepath,
        len(results),
        flagged_count,
    )
