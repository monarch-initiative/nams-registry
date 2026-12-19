"""What is specific to a registry NAM-mining spec: the generated variable.

`just nam-mining-registry` adds one variable generated from the schema to the
ones a spec writes by hand. The checks every templated prompt shares, such as
that a spec fills every placeholder, are in
tests/test_templated_research_specs.py.
"""

from __future__ import annotations

import pytest
import yaml
from tests.templated_specs import MINING, PLACEHOLDER, REPO


@pytest.fixture(scope="module")
def module():
    return MINING.load()


@pytest.fixture(scope="module")
def fields(module) -> str:
    """The generated field definitions, built once: SchemaView is slow."""
    return module.record_field_definitions(
        REPO / "src" / "nams_registry" / "schema" / "nam_records.yaml"
    )


def test_hand_written_and_generated_do_not_overlap(module) -> None:
    """A spec must never carry the generated definitions as a hand-written copy."""
    assert not set(module.HAND_WRITTEN) & set(module.GENERATED)


@pytest.mark.parametrize("path", MINING.spec_paths(), ids=lambda p: p.stem)
def test_spec_does_not_write_a_generated_field(path, module) -> None:
    spec = yaml.safe_load(path.read_text(encoding="utf-8"))
    assert not set(spec) & set(module.GENERATED)


def test_generated_definitions_hold_no_placeholder(fields) -> None:
    """A {word} in a schema description would be read as a template variable."""
    assert not PLACEHOLDER.findall(fields)


def test_variables_carry_the_generated_definitions(module, fields, monkeypatch) -> None:
    monkeypatch.chdir(REPO)
    spec = module.use_case(MINING.spec_paths()[0].stem)
    values = module.variables(spec, fields)
    assert values["record_field_definitions"] == fields
    assert set(values) == set(module.HAND_WRITTEN) | set(module.GENERATED)


def test_field_definitions_come_from_the_schema(fields) -> None:
    """The record's slots, NAMO's model types and the quote fields are all there."""
    for expected in (
        "`applications`",
        "`limitations`",
        "`cell_populations`",
        "IMMORTALIZED_CELL_LINE",
        "`ThreeDCellCulture`",
        "`cell_source`",
        "**Excerpt**",
        "`snippet`",
    ):
        assert expected in fields
