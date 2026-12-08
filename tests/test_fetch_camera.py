"""scripts/fetch_camera.py, run against a stand-in for CAMERA's API."""

import http.client
import importlib.util
import io
import json
import urllib.error
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent

spec = importlib.util.spec_from_file_location(
    "fetch_camera", ROOT / "scripts/fetch_camera.py"
)
fetch_camera = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fetch_camera)


class Api:
    """Answers the script's queries for the given camids; ``fail`` maps a
    (query field, camid) to the exception to raise instead."""

    def __init__(self, camids, fail=None):
        self.camids = list(camids)
        self.fail = fail or {}

    def __call__(self, query, variables=None, **_):
        camid = (variables or {}).get("camid")
        for field in (
            "getTestMethodFilters",
            "getTestMethodSearchData",
            "getTestMethodByCamid",
            "getAllReferenceChemicalsByCamid",
        ):
            if field + "(" in query or field + " {" in query:
                break
        if (field, camid) in self.fail:
            raise self.fail[field, camid]
        if field == "getTestMethodFilters":
            return {field: {}}
        if field == "getTestMethodSearchData":
            rows = [
                {"camid": c, "testMethodType": "In Vitro", "modifiedDate": None}
                for c in self.camids
            ]
            return {
                field: {
                    "edges": [{"node": row} for row in rows],
                    "pageInfo": {"hasNext": False},
                    "totalCount": len(rows),
                }
            }
        if field == "getTestMethodByCamid":
            return {field: {"camid": camid}}
        return {field: [{"id": "1"}]}


def run(monkeypatch, output, api, *extra):
    monkeypatch.setattr(fetch_camera, "graphql", api)
    return fetch_camera.main(["--output", str(output), "--pause", "0", *extra])


def files(output):
    return sorted(str(p.relative_to(output)) for p in output.rglob("*") if p.is_file())


def test_output_holds_one_fetch_only(tmp_path, monkeypatch, capsys):
    assert run(monkeypatch, tmp_path, Api(["1", "2"])) == 0
    assert "methods/2.json" in files(tmp_path)
    # CAMERA delists entry 2; its files from the first fetch must not stay.
    assert run(monkeypatch, tmp_path, Api(["1"])) == 0
    assert files(tmp_path) == [
        "filters.json",
        "manifest.json",
        "methods/1.json",
        "reference_chemicals/1.json",
        "test_methods_list.json",
    ]
    assert run(monkeypatch, tmp_path, Api(["1"]), "--no-chemicals") == 0
    assert "reference_chemicals/1.json" not in files(tmp_path)


def test_failed_method_query_is_recorded_and_leaves_no_file(tmp_path, monkeypatch):
    assert run(monkeypatch, tmp_path, Api(["1", "2"])) == 0
    fail = {("getTestMethodByCamid", "2"): fetch_camera.FetchError("timed out")}
    assert run(monkeypatch, tmp_path, Api(["1", "2"], fail)) == 1
    manifest = json.loads((tmp_path / "manifest.json").read_text())
    assert manifest["failed_queries"] == [
        {"camid": "2", "query": "getTestMethodByCamid", "error": "timed out"}
    ]
    assert not (tmp_path / "methods/2.json").exists()
    assert (tmp_path / "methods/1.json").exists()


def test_failed_list_leaves_the_earlier_fetch(tmp_path, monkeypatch):
    assert run(monkeypatch, tmp_path, Api(["1", "2"])) == 0
    before = {name: (tmp_path / name).read_text() for name in files(tmp_path)}
    fail = {("getTestMethodSearchData", None): fetch_camera.FetchError("down")}
    assert run(monkeypatch, tmp_path, Api(["1"], fail)) == 1
    assert {name: (tmp_path / name).read_text() for name in files(tmp_path)} == before


class Response(io.BytesIO):
    def __enter__(self):
        return self

    def __exit__(self, *_):
        return False


@pytest.mark.parametrize(
    "problem",
    [
        TimeoutError("timed out"),
        http.client.RemoteDisconnected("closed"),
        http.client.IncompleteRead(b""),
        urllib.error.URLError("refused"),
        urllib.error.HTTPError("u", 503, "Unavailable", {}, None),
        b"<html>Bad gateway</html>",
    ],
)
def test_graphql_retries_what_may_pass_later(monkeypatch, problem):
    answers = [problem, b'{"data": {"ok": 1}}']

    def urlopen(request, timeout):
        answer = answers.pop(0)
        if isinstance(answer, Exception):
            raise answer
        return Response(answer)

    monkeypatch.setattr(fetch_camera.urllib.request, "urlopen", urlopen)
    assert fetch_camera.graphql("query", pause=0) == {"ok": 1}


def test_graphql_gives_up_with_a_fetch_error(monkeypatch):
    def urlopen(request, timeout):
        return Response(b"<html>Bad gateway</html>")

    monkeypatch.setattr(fetch_camera.urllib.request, "urlopen", urlopen)
    with pytest.raises(fetch_camera.FetchError):
        fetch_camera.graphql("query", pause=0)

    def not_found(request, timeout):
        raise urllib.error.HTTPError("u", 404, "Not Found", {}, None)

    monkeypatch.setattr(fetch_camera.urllib.request, "urlopen", not_found)
    with pytest.raises(fetch_camera.FetchError):
        fetch_camera.graphql("query", pause=0)
