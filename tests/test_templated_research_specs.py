"""Every spec must fill every placeholder its template has.

A templated run renders templates/<kind>.md from a spec in
templates/<kind>/<slug>.yaml. A field missing from the spec is a hole in the
prompt, and a run costs real time and credit, so these tests make the mistake
fail offline in milliseconds instead. They run once per kind of prompt.

They do not import deep-research-client, which is in the `research` dependency
group that `just test` does not install; the contract under test is the
template's, not the renderer's.
"""

from __future__ import annotations

import pytest
import yaml
from tests.templated_specs import KINDS, PLACEHOLDER, REPO

SPECS = [(kind, path) for kind in KINDS for path in kind.spec_paths()]


@pytest.fixture(autouse=True)
def at_repo_root(monkeypatch: pytest.MonkeyPatch) -> None:
    """The scripts' paths assume cwd is the repo root."""
    monkeypatch.chdir(REPO)


def by_kind(kind) -> str:
    return kind.name


def by_spec(value) -> str:
    return getattr(value, "stem", getattr(value, "name", str(value)))


def all_variables(module) -> set[str]:
    return set(module.HAND_WRITTEN) | set(getattr(module, "GENERATED", ()))


@pytest.mark.parametrize("kind", KINDS, ids=by_kind)
def test_the_template_and_the_script_agree_on_the_variables(kind) -> None:
    placeholders = set(PLACEHOLDER.findall(kind.template.read_text(encoding="utf-8")))
    assert all_variables(kind.load()) == placeholders


@pytest.mark.parametrize("kind", KINDS, ids=by_kind)
def test_at_least_one_spec_is_committed(kind) -> None:
    """A passing sweep over zero specs would prove nothing."""
    assert kind.spec_paths(), f"no specs found for {kind.name}"


@pytest.mark.parametrize(("kind", "path"), SPECS, ids=by_spec)
def test_spec_renders_with_no_placeholder_left(kind, path) -> None:
    """Generated variables are stubbed here; each kind tests its own."""
    module = kind.load()
    values = dict.fromkeys(getattr(module, "GENERATED", ()), "generated")
    spec = module.use_case(path.stem)
    values.update({k: spec[k].rstrip() for k in module.HAND_WRITTEN})
    rendered = kind.template.read_text(encoding="utf-8")
    for name, value in values.items():
        rendered = rendered.replace("{" + name + "}", value)
    leftover = sorted(set(PLACEHOLDER.findall(rendered)))
    assert not leftover, f"{path.name} leaves unsubstituted: {', '.join(leftover)}"


@pytest.mark.parametrize("kind", KINDS, ids=by_kind)
def test_unknown_slug_is_refused_and_names_the_available_ones(kind) -> None:
    module = kind.load()
    with pytest.raises(SystemExit) as excinfo:
        module.use_case("no_such_spec")
    message = str(excinfo.value)
    assert "no_such_spec" in message
    for path in kind.spec_paths():
        assert path.stem in message


@pytest.mark.parametrize("kind", KINDS, ids=by_kind)
def test_spec_missing_a_field_is_refused(kind, tmp_path, monkeypatch) -> None:
    module = kind.load()
    first = module.HAND_WRITTEN[0]
    (tmp_path / "incomplete.yaml").write_text(
        f"stem: some-stem\n{first}: Some text\n", encoding="utf-8"
    )
    monkeypatch.setattr(module, "USE_CASES", tmp_path)
    with pytest.raises(SystemExit) as excinfo:
        module.use_case("incomplete")
    for field in kind.missing_when_incomplete:
        assert field in str(excinfo.value)


@pytest.mark.parametrize("kind", KINDS, ids=by_kind)
def test_field_written_as_a_yaml_list_is_refused(kind, tmp_path, monkeypatch) -> None:
    """str() of a list would send a Python repr to the provider."""
    module = kind.load()
    spec = dict.fromkeys(module.HAND_WRITTEN, "Some text")
    spec["stem"] = "some-stem"
    as_list = module.HAND_WRITTEN[-1]
    spec[as_list] = ["first item", "second item"]
    (tmp_path / "listed.yaml").write_text(yaml.safe_dump(spec), encoding="utf-8")
    monkeypatch.setattr(module, "USE_CASES", tmp_path)
    with pytest.raises(SystemExit) as excinfo:
        module.use_case("listed")
    assert as_list in str(excinfo.value)
    assert "must be text" in str(excinfo.value)
