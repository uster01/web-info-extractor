"""Tests for page fetching, extraction and formatting (fully offline)."""

import requests

from web_info_extractor import ExtractionError, WebInfoExtractor, format_result


class FakeResponse:
    def __init__(self, text: str = "", error: Exception | None = None) -> None:
        self.text = text
        self._error = error

    def raise_for_status(self) -> None:
        if self._error is not None:
            raise self._error


class FakeSession:
    def __init__(
        self, response: FakeResponse | None = None, error: Exception | None = None
    ):
        self.response = response or FakeResponse()
        self.error = error
        self.calls: list[tuple[str, float]] = []

    def get(self, url: str, timeout: float) -> FakeResponse:
        self.calls.append((url, timeout))
        if self.error is not None:
            raise self.error
        return self.response


def test_extract_success_and_timeout_is_passed():
    html = "<title>OK</title><a href='/a'>A</a><a href='/a'>A again</a>"
    session = FakeSession(FakeResponse(html))
    extractor = WebInfoExtractor(timeout=3.5, session=session)  # type: ignore[arg-type]
    result = extractor.extract("https://example.com/")
    assert session.calls == [("https://example.com/", 3.5)]
    assert result == {
        "title": "OK",
        "links": ["https://example.com/a"],
        "count": 1,
    }
    assert format_result(result) == "Title: OK\nLinks: 1\n- https://example.com/a"


def test_extract_http_error_raises_extraction_error():
    session = FakeSession(FakeResponse(error=requests.HTTPError("404 Not Found")))
    extractor = WebInfoExtractor(session=session)  # type: ignore[arg-type]
    try:
        extractor.extract("https://example.com/missing")
    except ExtractionError as exc:
        assert "https://example.com/missing" in str(exc)
        assert "404 Not Found" in str(exc)
    else:
        raise AssertionError("ExtractionError was not raised")


def test_extract_request_exception_raises_extraction_error():
    session = FakeSession(error=requests.Timeout("timed out"))
    extractor = WebInfoExtractor(timeout=0.1, session=session)  # type: ignore[arg-type]
    try:
        extractor.extract("https://example.com/slow")
    except ExtractionError as exc:
        assert "timed out" in str(exc)
    else:
        raise AssertionError("ExtractionError was not raised")
