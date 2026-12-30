"""Fetch a web page and extract its title and valid links."""

import requests

from .parser import parse_html


class ExtractionError(Exception):
    """Raised when the target page cannot be fetched or read."""


class WebInfoExtractor:
    """Fetch an HTML page and extract title, absolute links and link count."""

    def __init__(
        self, timeout: float = 10.0, session: requests.Session | None = None
    ) -> None:
        self.timeout = timeout
        self.session = session or requests.Session()

    def extract(self, url: str) -> dict[str, object]:
        """Fetch `url` and return title, deduplicated links and their count."""
        try:
            response = self.session.get(url, timeout=self.timeout)
            response.raise_for_status()
        except requests.RequestException as exc:
            raise ExtractionError(f"failed to fetch {url}: {exc}") from exc
        title, links = parse_html(response.text, url)
        return {"title": title, "links": links, "count": len(links)}


def format_result(result: dict[str, object]) -> str:
    """Format an extraction result for terminal output."""
    lines = [f"Title: {result['title']}", f"Links: {result['count']}"]
    lines.extend(f"- {link}" for link in result["links"])  # type: ignore[union-attr]
    return "\n".join(lines)
