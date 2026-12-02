"""Every method-survey spec must fill every placeholder its template has.

`just nam-method-survey` renders templates/nam_method_survey.md from a spec in
templates/nam_method_surveys/<slug>.yaml. A field missing from the spec is a hole
in the prompt, and a run costs real time and credit, so these tests make the
mistake fail offline instead.

They do not import deep-research-client, which is in the `research` dependency
group that `just test` does not install.
"""

from __future__ import annotations

import importlib.util
import pathlib
import re

import pytest

REPO = pathlib.Path(__file__).resolve().parent.parent
TEMPLATE = REPO / "templates" / "nam_method_survey.md"
USE_CASES = REPO / "templates" / "nam_method_surveys"
SCRIPT = REPO / "scripts" / "nam_method_survey_vars.py"

# deep-research-client's f-string templates treat every {word} as a variable.
PLACEHOLDER = re.compile(r"\{(\w+)\}")
IDENTIFIER = re.compile(r"PMID:\d+|doi:10\.\S+")


@pytest.fixture
def module(monkeypatch: pytest.MonkeyPatch):
    """Import the script with cwd at the repo root, which its paths assume."""
    monkeypatch.chdir(REPO)
    spec = importlib.util.spec_from_file_location(SCRIPT.stem, SCRIPT)
    loaded = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(loaded)
    return loaded


def spec_paths() -> list[pathlib.Path]:
    return sorted(USE_CASES.glob("*.yaml"))


def test_the_template_and_the_script_agree_on_the_variables(module) -> None:
    placeholders = set(PLACEHOLDER.findall(TEMPLATE.read_text(encoding="utf-8")))
    assert set(module.HAND_WRITTEN) == placeholders


def test_at_least_one_spec_is_committed() -> None:
    """A passing sweep over zero specs would prove nothing."""
    assert spec_paths(), f"no specs found in {USE_CASES}"


@pytest.mark.parametrize("path", spec_paths(), ids=lambda p: p.stem)
def test_spec_renders_with_no_placeholder_left(path, module) -> None:
    rendered = TEMPLATE.read_text(encoding="utf-8")
    for name, value in module.variables(module.use_case(path.stem)).items():
        rendered = rendered.replace("{" + name + "}", value)
    leftover = sorted(set(PLACEHOLDER.findall(rendered)))
    assert not leftover, f"{path.name} leaves unsubstituted: {', '.join(leftover)}"


@pytest.mark.parametrize("path", spec_paths(), ids=lambda p: p.stem)
def test_every_seed_paper_carries_an_identifier(path, module) -> None:
    """A seed with no PMID or DOI invites the provider to guess which paper."""
    seeds = module.use_case(path.stem)["seed_papers"]
    entries = [e for e in re.split(r"^- ", seeds, flags=re.MULTILINE) if e.strip()]
    assert entries
    for entry in entries:
        assert IDENTIFIER.search(entry), f"no PMID or DOI in: {entry[:60]}"


def test_unknown_slug_is_refused_and_names_the_available_ones(module) -> None:
    with pytest.raises(SystemExit) as excinfo:
        module.use_case("no_such_method")
    message = str(excinfo.value)
    assert "no_such_method" in message
    for path in spec_paths():
        assert path.stem in message


def test_spec_missing_a_field_is_refused(module, tmp_path, monkeypatch) -> None:
    (tmp_path / "incomplete.yaml").write_text(
        "stem: some-method-survey\nmethod: Some method\n", encoding="utf-8"
    )
    monkeypatch.setattr(module, "USE_CASES", tmp_path)
    with pytest.raises(SystemExit) as excinfo:
        module.use_case("incomplete")
    for field in ("definition", "seed_papers", "questions"):
        assert field in str(excinfo.value)
