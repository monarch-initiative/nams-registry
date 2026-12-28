"""scripts/write_camera.py, run on a fixture of real CAMERA records.

tests/data/camera/methods holds six test methods as scripts/fetch_camera.py
saved them on 2026-12-07, with the lists the writer does not read
(performance values, supporting documents, images) emptied: DPRA (1), h-CLAT
(4), BCOP (12), two "2 of 3" defined approach entries (9 and 32) and the
Defined Approach for Solids (20). test_methods_list.json holds the same six
entries' rows, cut down to their ids and names, and manifest.json says the
fetch listed six and none failed.
"""

import importlib.util
import json
import shutil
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


def run(output, *extra, fetched=FIXTURE):
    return write_camera.main(["--input", str(fetched), "--output", str(output), *extra])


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


def test_defined_approach_has_the_species_of_its_methods(written):
    # CAMERA enters the Defined Approach for Solids as human; it includes BCOP.
    assert written["defined-approach-for-solids"]["species"] == [
        {"id": "NCBITaxon:9606", "name": "Homo sapiens"},
        {"id": "NCBITaxon:9913", "name": "Bos taurus"},
    ]
    (source,) = written["defined-approach-for-solids"]["source_resources"]
    # "BCOP LLBO" is BCOP with another reader, and is kept as CAMERA writes it.
    assert source["methods_biomarkers"] == ["SkinEthic HCE EITS", "BCOP LLBO"]


def test_part_of_a_name_is_written_as_its_own_entry_spells_it():
    methods = [
        json.loads(p.read_text()) for p in sorted((FIXTURE / "methods").glob("*.json"))
    ]
    catalogue = write_camera.Catalogue(methods)
    entry = dict(
        catalogue.by_id["9"],
        testMethodFullname="2 of 3 [dpra, KeratinoSens, H CLAT]",
        associatedTestMethodData=[],
    )
    report = {
        "components_from_the_name_only": [],
        "components_differ_from_camera_list": {},
    }
    found, _ = catalogue.components(entry, report)
    assert [label for label, _ in found] == ["DPRA", "KeratinoSens", "h-CLAT"]
    assert report["components_from_the_name_only"] == ["9"]


@pytest.fixture
def fetched(tmp_path):
    """A copy of the fixture fetch, to damage."""
    return Path(shutil.copytree(FIXTURE, tmp_path / "fetched"))


def test_incomplete_fetch_writes_and_removes_nothing(tmp_path, fetched):
    output = tmp_path / "namo_records"
    assert run(output, fetched=fetched) == 0
    before = {p.name: p.read_text() for p in output.glob("*.yaml")}

    # A method file is missing, as after a failed query.
    (fetched / "methods/12.json").unlink()
    assert run(output, fetched=fetched) == 1
    assert {p.name: p.read_text() for p in output.glob("*.yaml")} == before

    # The file is there, left by an earlier fetch, but this fetch's query failed.
    shutil.copy(FIXTURE / "methods/12.json", fetched / "methods/12.json")
    manifest = json.loads((fetched / "manifest.json").read_text())
    manifest["failed_queries"] = [
        {"camid": "12", "query": "getTestMethodByCamid", "error": "timed out"}
    ]
    (fetched / "manifest.json").write_text(json.dumps(manifest))
    assert run(output, fetched=fetched) == 1

    # No method files at all.
    shutil.rmtree(fetched / "methods")
    assert run(output, fetched=fetched) == 1
    assert {p.name: p.read_text() for p in output.glob("*.yaml")} == before


def test_failed_reference_chemicals_query_does_not_stop_the_writer(tmp_path, fetched):
    manifest = json.loads((fetched / "manifest.json").read_text())
    manifest["failed_queries"] = [
        {"camid": "12", "query": "getAllReferenceChemicalsByCamid", "error": "x"}
    ]
    (fetched / "manifest.json").write_text(json.dumps(manifest))
    assert run(tmp_path / "namo_records", fetched=fetched) == 0


def test_record_keeps_its_id_when_the_record_it_collided_with_goes(tmp_path):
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
    taken.unlink()
    run(tmp_path)
    after = read(tmp_path)
    assert "bovine-corneal-opacity-and-permeability-camera-12" in after
    assert "bovine-corneal-opacity-and-permeability" not in after


def test_curated_defined_approach_stands_for_its_whole_rule(tmp_path, capsys):
    run(tmp_path)
    # A person curates the 2 of 3 record while it names only entry 9.
    path = tmp_path / "2-of-3-defined-approach-for-skin-sensitization.yaml"
    record = yaml.safe_load(path.read_text())
    record["source_resources"][0]["source_ids"] = ["9"]
    record["applications"] = [{"description": "Hazard identification."}]
    path.write_text(yaml.safe_dump(record, sort_keys=False))
    curated = path.read_text()
    capsys.readouterr()
    run(tmp_path)
    after = read(tmp_path)
    # Entry 32, the same rule, gets no second record; the run reports it.
    assert path.read_text() == curated
    assert [stem for stem in after if stem.startswith("2-of-3")] == [path.stem]
    summary = json.loads(capsys.readouterr().err)
    assert summary["entries_to_add_to_a_curated_record"] == {path.stem: ["32"]}


def test_cell_free_method_takes_the_species_of_its_protein():
    # CAMERA id 65, the Human Recombinant Microsomal Aromatase Assay.
    entry = {
        "cellNcbiTaxid": None,
        "cellSpeciesLatinName": None,
        "transfectNcbiTaxid": "ncbitaxon:9606",
        "transfectSpeciesLatinName": "Homo sapiens",
    }
    report = {"taxa_not_in_cache": set()}
    names = {"NCBITaxon:9606": "Homo sapiens"}
    assert write_camera.species([entry], names, report) == [
        {"id": "NCBITaxon:9606", "name": "Homo sapiens"}
    ]


def test_applicability_domain_becomes_limitations(written):
    (limitation,) = written["direct-peptide-reactivity-assay"]["limitations"]
    assert limitation["description"].startswith("The DPRA test method has been shown")
    assert limitation["source_urls"] == ["https://camera.od.nih.gov/method-detail/1"]
    # The two 2 of 3 entries share one text, so the rule has one limitation.
    (limitation,) = written["2-of-3-defined-approach-for-skin-sensitization"][
        "limitations"
    ]
    assert limitation["source_urls"] == [
        "https://camera.od.nih.gov/method-detail/9",
        "https://camera.od.nih.gov/method-detail/32",
    ]


def test_limitation_added_by_a_person_makes_a_record_curated(tmp_path):
    run(tmp_path)
    path = tmp_path / "direct-peptide-reactivity-assay.yaml"
    record = yaml.safe_load(path.read_text())
    assert write_camera.is_generated(record)
    record["limitations"].append(
        {"description": "x", "source_urls": ["https://doi.org/10.1/x"]}
    )
    assert not write_camera.is_generated(record)


def test_namo_type_comes_from_the_table(written):
    assert written["direct-peptide-reactivity-assay"]["model"]["type"] == (
        "PeptideReactivityAssay"
    )
    assert written["human-cell-line-activation-test"]["model"]["type"] == (
        "TwoDCellCulture"
    )
    assert written["human-cell-line-activation-test"]["model"]["cell_source"] == [
        "IMMORTALIZED_CELL_LINE"
    ]
    assert written["bovine-corneal-opacity-and-permeability"]["model"]["type"] == (
        "ExplantSystem"
    )
    # NAMO has no class for a defined approach.
    assert "type" not in written["defined-approach-for-solids"]["model"]


def test_every_namo_class_in_the_table_is_a_namo_class():
    from linkml_runtime.utils.schemaview import SchemaView

    classes = SchemaView(str(NAM_SCHEMA_PATH)).all_classes()
    assert set(write_camera.NAMO_CLASS.values()) <= set(classes)
