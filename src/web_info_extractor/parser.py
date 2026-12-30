"""HTML parsing for page title and absolute HTTP(S) links."""

from urllib.parse import urljoin, urlparse

from bs4 import BeautifulSoup


def parse_html(html: str, base_url: str) -> tuple[str, list[str]]:
    """Return the page title and deduplicated absolute HTTP(S) links in order."""
    soup = BeautifulSoup(html, "html.parser")
    title = soup.title.get_text(" ", strip=True) if soup.title else ""
    links: list[str] = []
    seen: set[str] = set()
    for tag in soup.find_all("a", href=True):
        href = str(tag["href"]).strip()
        if not href:
            continue
        url = urljoin(base_url, href)
        parsed = urlparse(url)
        if parsed.scheme not in {"http", "https"} or not parsed.netloc:
            continue
        if url not in seen:
            seen.add(url)
            links.append(url)
    return title, links
