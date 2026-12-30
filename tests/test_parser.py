"""Tests for HTML parsing and link normalization."""

from web_info_extractor import parse_html


def test_parse_html_title_and_deduplicated_links():
    html = """<html>
      <head><title>Example Page</title></head>
      <body>
        <a href="/docs">Documentation</a>
        <a href="https://example.com/about">About</a>
        <a href="/docs">Documentation</a>
      </body>
    </html>"""
    title, links = parse_html(html, "https://example.com/")
    assert title == "Example Page"
    assert links == ["https://example.com/docs", "https://example.com/about"]


def test_parse_html_without_title_or_links():
    title, links = parse_html(
        "<html><body><p>Plain text</p></body></html>", "https://example.com/"
    )
    assert title == ""
    assert links == []


def test_parse_html_filters_invalid_and_relative_hrefs():
    html = """<html><head><title>Links</title></head><body>
      <a href="  /guide  ">Guide</a>
      <a href="mailto:someone@example.com">Mail</a>
      <a href="javascript:void(0)">JS</a>
      <a href="">Empty</a>
      <a href="../home">Home</a>
      <a href="http://other.org/x">External</a>
    </body></html>"""
    title, links = parse_html(html, "https://example.com/a/b/page")
    assert title == "Links"
    assert links == [
        "https://example.com/guide",
        "https://example.com/a/home",
        "http://other.org/x",
    ]
