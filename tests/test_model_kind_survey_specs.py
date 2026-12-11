"""What is specific to a model-kind survey spec: the generated list of kinds.

`just model-kind-survey` adds one variable generated from the pinned NAMO, the
kinds under the spec's ``parent_class``, to the ones a spec writes by hand. The
checks every templated prompt shares, such as that a spec fills every
placeholder, are in tests/test_templated_research_specs.py.
"""

from __future__ import annotations

import re

import pytest
import yaml
from tests.templated_specs import MODEL_KINDS, PLACEHOLDER, REPO

SCHEMA = REPO / "src" / "nams_registry" / "schema" / "nam_records.yaml"
# A backticked CamelCase name, the way a spec names a NAMO class.
CLASS_NAME = re.compile(r"`([A-Z][A-Za-z0-9]+)`")
SPECS = MODEL_KINDS.spec_paths()


@pytest.fixture(scope="module")
def module():
    return MODEL_KINDS.load()


@pytest.fixture(autouse=True)
def at_repo_root(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(REPO)


@pytest.fixture(scope="module")
def generated(module) -> dict[str, tuple[list[str], str]]:
    """Each spec's kinds and generated text, built once: SchemaView is slow."""
    out = {}
    for path in SPECS:
        parent = yaml.safe_load(path.read_text(encoding="utf-8"))["parent_class"]
        out[path.stem] = (
            module.kind_names(parent, SCHEMA),
            module.namo_kinds(parent, SCHEMA),
        )
    return out


def test_hand_written_and_generated_do_not_overlap(module) -> None:
    assert not set(module.HAND_WRITTEN) & set(module.GENERATED)


@pytest.mark.parametrize("path", SPECS, ids=lambda p: p.stem)
def test_spec_does_not_write_a_generated_field(path, module) -> None:
    spec = yaml.safe_load(path.read_text(encoding="utf-8"))
    assert not set(spec) & set(module.GENERATED)


@pytest.mark.parametrize("path", SPECS, ids=lambda p: p.stem)
def test_every_kind_is_listed_with_namos_wording(path, generated) -> None:
    names, text = generated[path.stem]
    assert names, f"no concrete NAMO classes under {path.stem}'s parent_class"
    for name in names:
        assert f"- `{name}`" in text


@pytest.mark.parametrize("path", SPECS, ids=lambda p: p.stem)
def test_generated_kinds_hold_no_placeholder(path, generated) -> None:
    """A {word} in a NAMO description would be read as a template variable."""
    assert not PLACEHOLDER.findall(generated[path.stem][1])


@pytest.mark.parametrize("path", SPECS, ids=lambda p: p.stem)
def test_spec_names_only_classes_it_surveys(path, module, generated) -> None:
    """A misspelt or removed class in the notes would send the run looking for it."""
    spec = module.use_case(path.stem)
    known = set(generated[path.stem][0]) | {spec["parent_class"].strip()}
    named = set()
    for field in ("kind_notes", "boundaries"):
        named |= set(CLASS_NAME.findall(spec[field]))
    assert named, "the notes name no class"
    assert not named - known, f"not NAMO kinds: {sorted(named - known)}"


def test_unknown_parent_class_is_refused(module) -> None:
    with pytest.raises(SystemExit) as excinfo:
        module.kind_names("NoSuchModel", SCHEMA)
    assert "NoSuchModel" in str(excinfo.value)


def test_variables_carry_the_generated_kinds(module) -> None:
    spec = module.use_case(SPECS[0].stem)
    values = module.variables(spec, "generated")
    assert values["namo_kinds"] == "generated"
    assert set(values) == set(module.HAND_WRITTEN) | set(module.GENERATED)
