"""Every registry NAM-mining spec must fill every placeholder its template has.

`just nam-mining-registry` renders templates/nam_mining_registry.md from a spec
in templates/nam_mining_registry/<slug>.yaml, plus one variable generated from
the schema. A field missing from the spec is a hole in the prompt, and a run
costs real time and credit, so these tests make the mistake fail offline in
milliseconds instead.

They do not import deep-research-client, which is in the `research` dependency
group that `just test` does not install; the contract under test is the
template's, not the renderer's.
"""

from __future__ import annotations

import importlib.util
import pathlib
import re

import pytest
import yaml

REPO = pathlib.Path(__file__).resolve().parent.parent
TEMPLATE = REPO / "templates" / "nam_mining_registry.md"
USE_CASES = REPO / "templates" / "nam_mining_registry"
SCRIPT = REPO / "scripts" / "nam_mining_registry_vars.py"

# deep-research-client's f-string templates treat every {word} as a variable.
PLACEHOLDER = re.compile(r"\{(\w+)\}")


@pytest.fixture
def module(monkeypatch: pytest.MonkeyPatch):
    """Import the script with cwd at the repo root, which its paths assume."""
    monkeypatch.chdir(REPO)
    spec = importlib.util.spec_from_file_location(SCRIPT.stem, SCRIPT)
    loaded = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(loaded)
    return loaded


@pytest.fixture(scope="module")
def fields() -> str:
    """The generated field definitions, built once: SchemaView is slow."""
    spec = importlib.util.spec_from_file_location(SCRIPT.stem, SCRIPT)
    loaded = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(loaded)
    return loaded.record_field_definitions(
        REPO / "src" / "nams_registry" / "schema" / "nam_records.yaml"
    )


def template_placeholders() -> set[str]:
    return set(PLACEHOLDER.findall(TEMPLATE.read_text(encoding="utf-8")))


def spec_paths() -> list[pathlib.Path]:
    return sorted(USE_CASES.glob("*.yaml"))


def test_the_template_and_the_script_agree_on_the_variables(module) -> None:
    assert set(module.HAND_WRITTEN) | set(module.GENERATED) == template_placeholders()


def test_hand_written_and_generated_do_not_overlap(module) -> None:
    """A spec must never carry the generated definitions as a hand-written copy."""
    assert not set(module.HAND_WRITTEN) & set(module.GENERATED)


def test_at_least_one_spec_is_committed() -> None:
    """A passing sweep over zero specs would prove nothing."""
    assert spec_paths(), f"no specs found in {USE_CASES}"


@pytest.mark.parametrize("path", spec_paths(), ids=lambda p: p.stem)
def test_spec_does_not_write_a_generated_field(path, module) -> None:
    spec = yaml.safe_load(path.read_text(encoding="utf-8"))
    assert not set(spec) & set(module.GENERATED)


@pytest.mark.parametrize("path", spec_paths(), ids=lambda p: p.stem)
def test_spec_renders_with_no_placeholder_left(path, module, fields) -> None:
    values = module.variables(module.use_case(path.stem), fields)
    rendered = TEMPLATE.read_text(encoding="utf-8")
    for name, value in values.items():
        rendered = rendered.replace("{" + name + "}", value)
    leftover = sorted(set(PLACEHOLDER.findall(rendered)))
    assert not leftover, f"{path.name} leaves unsubstituted: {', '.join(leftover)}"


def test_field_definitions_come_from_the_schema(fields) -> None:
    """The record's slots, NAMO's model types and the quote fields are all there."""
    for expected in (
        "`applications`",
        "`limitations`",
        "`description_scope`",
        "METHOD, USE",
        "`ThreeDCellCulture`",
        "`cell_source`",
        "**Excerpt**",
        "`snippet`",
    ):
        assert expected in fields


def test_unknown_slug_is_refused_and_names_the_available_ones(module) -> None:
    with pytest.raises(SystemExit) as excinfo:
        module.use_case("no_such_paper")
    message = str(excinfo.value)
    assert "no_such_paper" in message
    for path in spec_paths():
        assert path.stem in message


def test_spec_missing_a_field_is_refused(module, tmp_path, monkeypatch) -> None:
    (tmp_path / "incomplete.yaml").write_text(
        "stem: someone2026-topic\nreference: Someone et al.\n", encoding="utf-8"
    )
    monkeypatch.setattr(module, "USE_CASES", tmp_path)
    with pytest.raises(SystemExit) as excinfo:
        module.use_case("incomplete")
    for field in ("access", "systems", "dismech_handoff"):
        assert field in str(excinfo.value)
