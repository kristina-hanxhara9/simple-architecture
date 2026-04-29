"""Agent factory functions.

Construct the chat client and both pipeline agents in one place so the rest
of the codebase doesn't need to know the SDK construction details. The
chat client is reused across both agents to avoid repeated auth calls.
"""

import os

from agent_framework import Agent
from agent_framework.azure import AzureOpenAIChatClient
from azure.identity import DefaultAzureCredential

from .middleware import agent_logging_middleware
from .prompts import CLASSIFICATION_SYSTEM_PROMPT, ENRICHMENT_SYSTEM_PROMPT
from .tools import scrape_page


def build_chat_client() -> AzureOpenAIChatClient:
    """Build an ``AzureOpenAIChatClient`` from environment variables.

    Required env vars:
        AZURE_OPENAI_ENDPOINT
    Optional:
        AZURE_OPENAI_DEPLOYMENT_NAME (default: gpt-4o-mini)
    Auth uses ``DefaultAzureCredential``, which works for both local dev
    (Azure CLI sign-in) and production (managed identity).
    """
    return AzureOpenAIChatClient(
        endpoint=os.environ["AZURE_OPENAI_ENDPOINT"],
        credential=DefaultAzureCredential(),
        deployment_name=os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4o-mini"),
    )


def build_enrichment_agent(client: AzureOpenAIChatClient) -> Agent:
    """Enrichment agent: web search + page scrape, returns a ``RetailerProfile`` JSON."""
    web_search_tool = client.get_web_search_tool()
    return Agent(
        name="RetailerEnrichmentAgent",
        client=client,
        instructions=ENRICHMENT_SYSTEM_PROMPT,
        tools=[web_search_tool, scrape_page],
        middleware=[agent_logging_middleware],
    )


def build_classification_agent(client: AzureOpenAIChatClient) -> Agent:
    """Classification agent: no tools, reasons over the enriched profile + channel KB."""
    return Agent(
        name="RetailerClassificationAgent",
        client=client,
        instructions=CLASSIFICATION_SYSTEM_PROMPT,
        tools=[],
        middleware=[agent_logging_middleware],
    )
