"""Test the registry browser page."""

import json
import re
from pathlib import Path

from nams_registry import build_table

ROOT = Path(__file__).parent.parent


def page_data(path):
    """The records embedded in a built page."""
    text = path.read_text()
    return json.loads(re.search(r"const DATA = (.*);\nconst TABS", text).group(1))


def test_page_lists_resources_and_nams(tmp_path):
    """Every resource and NAM record is on the page, with its kind."""
    output = tmp_path / "index.html"
    build_table.main(
        [
            "--resources",
            str(ROOT / "resources"),
            "--nams",
            str(ROOT / "namo_records"),
            "--output",
            str(output),
        ]
    )
    rows = page_data(output)
    kinds = {k: [r for r in rows if r["kind"] == k] for k in ("resource", "nam")}
    assert len(kinds["resource"]) == len(list((ROOT / "resources").glob("*.yaml")))
    assert len(kinds["nam"]) == len(list((ROOT / "namo_records").glob("*.yaml")))
    assert len(rows) == len(kinds["resource"]) + len(kinds["nam"])
    assert all(r["kind_label"] for r in rows)


def test_page_marks_nams_whose_source_holds_more(tmp_path):
    """A NAM record whose resource holds more than it gives publicly is marked,
    and its rows carry the resource's own terms."""
    output = tmp_path / "index.html"
    build_table.main(
        [
            "--resources",
            str(ROOT / "resources"),
            "--nams",
            str(ROOT / "namo_records"),
            "--output",
            str(output),
        ]
    )
    marked = [
        r
        for r in page_data(output)
        if r["kind"] == "nam" and r["source_holds_more_details"]
    ]
    assert marked
    assert all("namsnetwork" in r["source_resource_ids"] for r in marked)
    assert any(r["cell_lines"] for r in marked)
    # The mark belongs to the source that holds more, not to the record, so
    # only the sources that hold more are named -- which is fewer than all of
    # them for a record that also cites the paper it was curated from.
    assert all(r["sources_holding_more"] for r in marked)
    assert all(set(r["sources_holding_more"]) <= set(r["sources"]) for r in marked)
    assert any(set(r["sources_holding_more"]) < set(r["sources"]) for r in marked)
