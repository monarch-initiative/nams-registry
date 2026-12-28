"""The NAMO types the writer scripts set, checked on the committed records.

The scripts rewrite their own records on each run, so a record whose type is
not what its script would give would lose or change its type on the next run.
The sources are fetched, not committed, but the parts the type depends on (the
name, the method type, the cells, the ids) are in the records themselves.
"""

import importlib.util
from pathlib import Path

import pytest
import yaml
from linkml_runtime.utils.schemaview import SchemaView

from nams_registry.datamodel import NAM_SCHEMA_PATH

ROOT = Path(__file__).resolve().parent.parent


def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / f"scripts/{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


toxcast = load("write_toxcast")
namsnetwork = load("write_namsnetwork")
camera = load("write_camera")


def toxcast_type(record):
    model, source = record["model"], record["source_resources"][0]
    return toxcast.namo_class(
        int(source["source_ids"][0].removeprefix("aid:")),
        model["name"],
        model.get("description"),
        source.get("method_type"),
        source.get("cell_lines", []),
    )


def namsnetwork_type(record):
    source = record["source_resources"][0]
    return namsnetwork.propose_class(
        source["method_type"], record["model"]["name"], source["source_ids"]
    )


def camera_type(record):
    source = record["source_resources"][0]
    if source["method_type"] == camera.DEFINED_APPROACH:
        return None
    return camera.NAMO_CLASS.get(source["source_ids"][0])


@pytest.fixture(scope="module")
def records():
    return [
        yaml.load(path.read_text(), yaml.CSafeLoader)
        for path in sorted((ROOT / "namo_records").glob("*.yaml"))
    ]


@pytest.mark.parametrize(
    ("writer", "type_of"),
    [
        (toxcast, toxcast_type),
        (namsnetwork, namsnetwork_type),
        (camera, camera_type),
    ],
    ids=["toxcast", "namsnetwork", "camera"],
)
def test_generated_records_have_the_type_their_script_gives(records, writer, type_of):
    generated = [r for r in records if writer.is_generated(r)]
    assert generated
    wrong = {
        r["model"]["id"]: (r["model"].get("type"), type_of(r))
        for r in generated
        if r["model"].get("type") != type_of(r)
    }
    assert not wrong


def test_every_type_is_a_namo_class():
    classes = set(SchemaView(str(NAM_SCHEMA_PATH)).all_classes())
    patterns = {c for rows in namsnetwork.CLASS_PATTERNS.values() for c, _ in rows}
    assert set(namsnetwork.NAMO_CLASS.values()) | patterns <= classes


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        ((1, "NVS_X", "", "in chemico", []), "BiochemicalAssay"),
        ((689, "TOX21_MSTI_p2", "", "in chemico", []), "CellFreeSystem"),
        ((1, "ACEA_ER", "", "in vitro", ["T-47D"]), "CellularSystem"),
        ((1, "BSK_X", "", "in vitro", ["B cell", "macrophage"]), "CoCulture"),
        ((1, "BSK_X", "a primary cell co-culture", "in vitro", []), "CoCulture"),
        ((1, "TSHR_3D_Agonist", "", "in vitro", []), "ThreeDCellCulture"),
        # Which class a zebrafish embryo assay belongs in is not settled.
        ((1, "Tanguay_ZF", "", "in vivo", []), None),
        ((1, "X", "", None, []), None),
    ],
)
def test_toxcast_type_rules(args, expected):
    assert toxcast.namo_class(*args) == expected


def test_air_liquid_interface_culture_has_its_own_class():
    propose = namsnetwork.propose_class
    ali = "Air-Liquid Interface: "
    assert propose("in vitro", ali + "mono-culture (A549)", ["1"]) == (
        "AirLiquidInterfaceCulture"
    )
    assert propose("in vitro", ali + "co-culture (A549, THP-1)", ["1"]) == "CoCulture"
    assert propose("in vitro", "Submerged mono-culture (A549)", ["1"]) == (
        "TwoDCellCulture"
    )
    # An exposure device: no cells named.
    assert propose("in vitro", ali + "P.R.I.T. ExpoCube", ["1"]) is None


def test_in_silico_nam_that_is_not_one_model_has_no_type():
    propose = namsnetwork.propose_class
    assert propose("in silico", "Some prediction", ["1"]) == "InSilicoModel"
    assert propose("in silico", "Decision support system", ["498"]) is None
    assert propose("in vitro", "An exposure device", ["1"]) is None
