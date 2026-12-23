"""scripts/render_oecd_tg.py: the guideline text a quote is checked against.

What these protect is one claim: a sentence read in a committed paragraph index can be
quoted as `OECDTG:<number>` and will verify. It would break silently, because a file
that re-wraps or re-encodes a paragraph still looks right.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest
import yaml

from nams_registry.check_records import reference_validator
from scripts.render_oecd_tg import (
    CACHE_DIR,
    MANIFEST,
    load_guidelines,
    main,
    normalize_identifier,
    render,
    title_case_section,
)

DATA = MANIFEST.parent
GUIDELINES = load_guidelines()


@pytest.fixture(scope="module")
def body() -> str:
    return render(GUIDELINES["OECDTG:442D"])


@pytest.mark.parametrize("guideline", GUIDELINES.values(), ids=GUIDELINES)
def test_the_committed_file_is_what_the_script_writes(guideline):
    """If this fails, run `just oecd-tg-rebuild` and commit the file."""
    path = CACHE_DIR / guideline.cache_name
    assert path.read_text(encoding="utf-8") == render(guideline)


@pytest.mark.parametrize("guideline", GUIDELINES.values(), ids=GUIDELINES)
def test_every_paragraph_is_in_the_file_unchanged(guideline):
    text = render(guideline)
    assert [p.citation_key for p in guideline.paragraphs if p.text not in text] == []


def test_every_extracted_quote_is_in_the_file(body):
    """A fact can be moved from the extraction to a record with its quote unchanged."""
    records = json.loads((DATA / "tg442d-methods.json").read_text())["methods"]
    quotes = [
        (record["method"], name, field["quote"])
        for record in records
        for name, field in record["fields"].items()
        if "quote" in field
    ]
    assert quotes
    assert [(m, n) for m, n, quote in quotes if quote not in body] == []


def test_the_reference_validator_checks_a_quote_against_the_file():
    """The registry's own validator reads the file as a reference, offline."""
    validator = reference_validator()
    found = validator.validate(
        "The current knowledge of the chemical and biological mechanisms "
        "associated with skin sensitisation",
        "OECDTG:442D",
    )
    assert found.is_valid, found.message
    absent = validator.validate(
        "The KeratinoSens assay was validated in zebrafish larvae", "OECDTG:442D"
    )
    assert not absent.is_valid


def test_out_of_scope_text_is_not_in_the_file(body):
    """Each string is verbatim in the PDF, in a PROCEDURE section."""
    assert "PROCEDURE and DATA AND REPORTING sections" in body
    for procedural in (
        "Promega limited use licence",
        "obtained from Japan Tissue Engineering",
        "the α-Sens® cell line from the JCRB Cell",
    ):
        assert procedural not in body


@pytest.mark.parametrize(
    "spelling", ["OECDTG:442D", "oecdtg:442d", "442D", "442d", " OECDTG:442D "]
)
def test_spellings_of_one_guideline(spelling):
    assert normalize_identifier(spelling) == "OECDTG:442D"


def test_another_prefix_is_refused():
    with pytest.raises(ValueError, match="not an OECDTG: identifier"):
        normalize_identifier("PMID:558")


def test_a_guideline_not_in_the_manifest_is_refused(tmp_path):
    with pytest.raises(SystemExit, match="OECDTG:999Z not in"):
        main(["999Z", "--output", str(tmp_path)])
    assert list(tmp_path.iterdir()) == []


def test_list_writes_nothing(tmp_path, capsys):
    main(["--list", "--output", str(tmp_path)])
    assert "OECDTG:442D\t51 paragraphs" in capsys.readouterr().out
    assert list(tmp_path.iterdir()) == []


def write_manifest(tmp_path: Path, entry: dict, index: dict | None = None) -> Path:
    if index is not None:
        (tmp_path / entry["index"]).write_text(json.dumps(index))
    path = tmp_path / "MANIFEST.yaml"
    path.write_text(yaml.safe_dump({"guidelines": [entry]}))
    return path


ENTRY = {"id": "OECD TG 442D", "index": "x.json", "sha256": "abc"}


@pytest.mark.parametrize(
    "entry,index,message",
    [
        ({"id": "Some Other Document", "index": "x.json"}, None, "not of the form"),
        (ENTRY, None, "just extract-oecd-tg 442D"),
        (ENTRY, {"source": {"sha256": "def"}, "paragraphs": []}, "extracted from def"),
        (ENTRY, {"source": {"sha256": "abc"}, "paragraphs": []}, "no paragraphs"),
        (
            ENTRY,
            {
                "source": {"sha256": "abc"},
                "paragraphs": [{"citation_key": "442E/GI/1", "text": "Text."}],
            },
            "is not 442D/<division>/<paragraph>",
        ),
        (
            ENTRY,
            {
                "source": {"sha256": "abc"},
                "paragraphs": [{"citation_key": "442D/GI/1", "text": "Text."}] * 2,
            },
            "two paragraphs are both 442D/GI/1",
        ),
    ],
    ids=[
        "not-a-tg",
        "no-index",
        "other-pdf",
        "empty",
        "other-guideline",
        "duplicate-key",
    ],
)
def test_a_manifest_that_does_not_match_its_index_is_refused(
    tmp_path, entry, index, message
):
    with pytest.raises((ValueError, FileNotFoundError), match=message):
        load_guidelines(write_manifest(tmp_path, entry, index))


def test_all_caps_section_headings_become_running_text():
    assert (
        title_case_section("INITIAL CONSIDERATIONS, APPLICABILITY AND LIMITATIONS")
        == "Initial Considerations, Applicability and Limitations"
    )
    assert title_case_section("Principle of the Test") == "Principle of the Test"
