"""CLI entrypoint for the retailer desk research pipeline.

Required environment variables (set in .env or export directly):
    AZURE_OPENAI_ENDPOINT          — Full Azure OpenAI resource endpoint URL
    AZURE_OPENAI_API_KEY           — API key for Azure OpenAI resource
    AZURE_OPENAI_DEPLOYMENT_NAME   — Deployed model name (default: gpt-4o-mini)

Usage:
    python retailer_research_pipeline.py --input retailers.xlsx --output results.xlsx
    python retailer_research_pipeline.py --dry-run            # first 3 rows, console output

Install:
    pip install -r requirements.txt
"""

import argparse
import asyncio

from dotenv import load_dotenv

from retailer_pipeline.logging_config import configure_logging
from retailer_pipeline.pipeline import run_full_pipeline


async def main() -> None:
    load_dotenv()
    configure_logging()

    parser = argparse.ArgumentParser(
        description="Retailer desk research and channel classification pipeline."
    )
    parser.add_argument(
        "--input",
        default="retailers_input.xlsx",
        help="Path to input Excel file (default: retailers_input.xlsx)",
    )
    parser.add_argument(
        "--output",
        default="retailers_enriched_classified.xlsx",
        help="Path to output Excel file (default: retailers_enriched_classified.xlsx)",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Process only the first 3 rows and print results to console.",
    )
    args = parser.parse_args()

    await run_full_pipeline(
        input_filepath=args.input,
        output_filepath=args.output,
        dry_run=args.dry_run,
    )


if __name__ == "__main__":
    asyncio.run(main())
