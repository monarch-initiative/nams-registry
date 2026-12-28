"""The NAMO download in scripts/link_namo.py is retried when that may help."""

import http.client
import importlib.util
import io
import urllib.error
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parent.parent / "scripts/link_namo.py"
spec = importlib.util.spec_from_file_location("link_namo", SCRIPT)
link_namo = importlib.util.module_from_spec(spec)
spec.loader.exec_module(link_namo)


def http_error(code):
    return urllib.error.HTTPError("u", code, "problem", {}, None)


def serve(monkeypatch, answers):
    """Answer each urlopen with the next item, and return the waits asked for."""
    waits = []

    def urlopen(url, timeout):
        answer = answers.pop(0)
        if isinstance(answer, Exception):
            raise answer
        return io.BytesIO(answer)

    monkeypatch.setattr(link_namo.urllib.request, "urlopen", urlopen)
    monkeypatch.setattr(link_namo.time, "sleep", waits.append)
    return waits


@pytest.mark.parametrize(
    "problem",
    [
        http_error(503),
        http_error(429),
        urllib.error.URLError("refused"),
        TimeoutError("timed out"),
        http.client.IncompleteRead(b""),
    ],
)
def test_download_retries_what_may_pass_later(monkeypatch, problem):
    waits = serve(monkeypatch, [problem, problem, b"name: namo"])
    assert link_namo.download("u") == b"name: namo"
    assert waits == [2, 4]


def test_download_gives_up_after_the_last_attempt(monkeypatch):
    waits = serve(monkeypatch, [http_error(503) for _ in range(5)])
    with pytest.raises(urllib.error.HTTPError):
        link_namo.download("u")
    assert waits == [2, 4, 8, 16]


def test_download_does_not_retry_a_missing_page(monkeypatch):
    waits = serve(monkeypatch, [http_error(404)])
    with pytest.raises(urllib.error.HTTPError):
        link_namo.download("u")
    assert waits == []
