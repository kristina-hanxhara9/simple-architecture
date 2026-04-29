"""Function tools made available to agents via the Agent Framework 1.2 ``@ai_function`` decorator."""

from typing import Annotated

import requests
from agent_framework import ai_function
from bs4 import BeautifulSoup
from pydantic import Field

DESKTOP_UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/125.0.0.0 Safari/537.36"
)

MAX_CHARS = 4000
HTTP_TIMEOUT_SECONDS = 10
STRIP_TAGS = ("script", "style", "nav", "footer", "aside")


@ai_function(
    name="scrape_page",
    description="Fetch a web page and return its visible text content (first 4000 chars).",
)
def scrape_page(
    url: Annotated[str, Field(description="The full URL of the web page to scrape")],
) -> str:
    try:
        resp = requests.get(
            url,
            headers={"User-Agent": DESKTOP_UA},
            timeout=HTTP_TIMEOUT_SECONDS,
        )
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")
        for tag in soup.find_all(STRIP_TAGS):
            tag.decompose()
        text = soup.get_text(separator=" ", strip=True)
        text = " ".join(text.split())
        return text[:MAX_CHARS]
    except Exception as exc:
        return f"[scrape_error] Could not fetch {url}: {exc}"
