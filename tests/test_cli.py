"""Tests for the command-line interface."""

import runpy
import sys

import pytest

from web_info_extractor import ExtractionError
from web_info_extractor import cli


class FakeExtractor:
    def __init__(self, timeout: float = 10.0) -> None:
        self.timeout = timeout

    def extract(self, url: str) -> dict[str, object]:
        return {"title": "CLI Page", "links": ["https://example.com/x"], "count": 1}


class FailingExtractor:
    def __init__(self, timeout: float = 10.0) -> None:
        self.timeout = timeout

    def extract(self, url: str) -> dict[str, object]:
        raise ExtractionError(f"failed to fetch {url}: 503")


def test_cli_prints_result(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
):
    monkeypatch.setattr(cli, "WebInfoExtractor", FakeExtractor)
    code = cli.main(["https://example.com/", "--timeout", "2.0"])
    assert code == 0
    assert capsys.readouterr().out == (
        "Title: CLI Page\nLinks: 1\n- https://example.com/x\n"
    )


def test_cli_reports_error(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
):
    monkeypatch.setattr(cli, "WebInfoExtractor", FailingExtractor)
    code = cli.main(["https://example.com/down"])
    assert code == 1
    assert "503" in capsys.readouterr().err


def test_module_entry_point(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
):
    monkeypatch.setattr(cli, "WebInfoExtractor", FakeExtractor)
    monkeypatch.setattr(sys, "argv", ["web_info_extractor", "https://example.com/"])
    with pytest.raises(SystemExit) as exc:
        runpy.run_module("web_info_extractor", run_name="__main__")
    assert exc.value.code == 0
    assert capsys.readouterr().out == (
        "Title: CLI Page\nLinks: 1\n- https://example.com/x\n"
    )
