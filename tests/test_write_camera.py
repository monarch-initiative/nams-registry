"""scripts/write_camera.py, run on a fixture of real CAMERA records.

tests/data/camera/methods holds six test methods as scripts/fetch_camera.py
saved them on 2026-12-07, with the lists the writer does not read
(performance values, supporting documents, images) emptied: DPRA (1), h-CLAT
(4), BCOP (12), two "2 of 3" defined approach entries (9 and 32) and the
Defined Approach for Solids (20).
"""

import importlib.util
from pathlib import Path

import pytest
import yaml
from linkml.validator import validate

from nams_registry.datamodel import NAM_SCHEMA_PATH

ROOT = Path(__file__).resolve().parent.parent
FIXTURE = Path(__file__).parent / "data" / "camera"

spec = importlib.util.spec_from_file_location(
    "write_camera", ROOT / "scripts/write_camera.py"
)
write_camera = importlib.util.module_from_spec(spec)
spec.loader.exec_module(write_camera)


def run(output, *extra):
    return write_camera.main(["--input", str(FIXTURE), "--output", str(output), *extra])


def read(directory):
    return {p.stem: yaml.safe_load(p.read_text()) for p in directory.glob("*.yaml")}


@pytest.fixture
def written(tmp_path):
    run(tmp_path)
    return read(tmp_path)


def test_one_record_per_method_and_per_rule(written):
    # Three methods, and four defined approach entries under two rules.
    assert set(written) == {
        "direct-peptide-reactivity-assay",
        "human-cell-line-activation-test",
        "bovine-corneal-opacity-and-permeability",
        "2-of-3-defined-approach-for-skin-sensitization",
        "defined-approach-for-solids",
    }


def test_records_validate(written):
    for stem, record in written.items():
        report = validate(record, str(NAM_SCHEMA_PATH), "NAMRecord")
        assert not report.results, (stem, [r.message for r in report.results])


def test_method_record(written):
    record = written["direct-peptide-reactivity-assay"]
    assert record["synonyms"] == ["DPRA"]
    assert record["model"]["description"].startswith("The Direct Peptide Reactivity")
    (source,) = record["source_resources"]
    assert source["source_urls"] == ["https://camera.od.nih.gov/method-detail/1"]
    assert source["accessed_on"] == "2026-12-07"
    assert source["methods_biomarkers"] == ["Cysteine Depletion", "Lysine Depletion"]
    assert source["guidelines"][0] == "OECD TG 442C"
    assert source["aops"] == ["aop:40"]
    assert source["key_events"] == ["aop.events:396"]


def test_species_named_as_the_term_cache_names_it(written):
    # CAMERA gives BCOP's species as cattle, with a lower-case prefix.
    assert written["bovine-corneal-opacity-and-permeability"]["species"] == [
        {"id": "NCBITaxon:9913", "name": "Bos taurus"}
    ]


def test_defined_approach_entries_merge_into_their_rule(written):
    record = written["2-of-3-defined-approach-for-skin-sensitization"]
    (source,) = record["source_resources"]
    assert source["source_ids"] == ["9", "32"]
    assert source["methods_biomarkers"] == ["DPRA", "KeratinoSens", "h-CLAT", "ADRA"]
    # The two entries' overviews each name their own methods.
    assert "description" not in record["model"]
    assert "description" in written["defined-approach-for-solids"]["model"]


def test_rerun_is_stable_and_dry_run_writes_nothing(tmp_path):
    run(tmp_path, "--dry-run")
    assert not list(tmp_path.glob("*.yaml"))
    run(tmp_path)
    first = {p.name: p.read_text() for p in tmp_path.glob("*.yaml")}
    run(tmp_path)
    assert {p.name: p.read_text() for p in tmp_path.glob("*.yaml")} == first


def test_curated_records_are_left_alone(tmp_path):
    run(tmp_path)
    # A person curates the DPRA record, and another record already has
    # h-CLAT's id and names its CAMERA entry.
    dpra = tmp_path / "direct-peptide-reactivity-assay.yaml"
    record = yaml.safe_load(dpra.read_text())
    record["limitations"] = [{"description": "No metabolic activation."}]
    dpra.write_text(yaml.safe_dump(record, sort_keys=False))
    curated = dpra.read_text()
    (tmp_path / "human-cell-line-activation-test.yaml").unlink()
    (tmp_path / "h-clat.yaml").write_text(
        yaml.safe_dump(
            {
                "model": {"id": "h-clat", "name": "h-CLAT"},
                "source_resources": [
                    {"resource": "namsnetwork"},
                    {"resource": "camera", "source_ids": ["4"]},
                ],
            }
        )
    )
    run(tmp_path)
    after = read(tmp_path)
    assert dpra.read_text() == curated
    assert "human-cell-line-activation-test" not in after
    assert not any(
        stem.startswith("direct-peptide") and stem != dpra.stem for stem in after
    )


def test_id_taken_by_another_record_gets_a_suffix(tmp_path):
    taken = tmp_path / "bovine-corneal-opacity-and-permeability.yaml"
    taken.write_text(
        yaml.safe_dump(
            {
                "model": {"id": taken.stem, "name": "BCOP"},
                "source_resources": [{"resource": "namsnetwork"}],
            }
        )
    )
    run(tmp_path)
    assert "bovine-corneal-opacity-and-permeability-camera-12" in read(tmp_path)
