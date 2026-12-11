"""Shared helpers for the tests of the templated deep-research prompts.

Each kind of prompt (per-paper mining, method survey, model-kind survey) has
a template, a directory of specs and a vars script. The checks every kind must pass are in
tests/test_templated_research_specs.py; what is specific to one kind stays in
that kind's own test file.
"""

from __future__ import annotations

import dataclasses
import importlib.util
import pathlib
import re

REPO = pathlib.Path(__file__).resolve().parent.parent

# deep-research-client's f-string templates treat every {word} as a variable.
PLACEHOLDER = re.compile(r"\{(\w+)\}")


@dataclasses.dataclass(frozen=True)
class Kind:
    """One kind of templated prompt."""

    name: str
    # Fields a spec with only a stem and its first field is refused for.
    missing_when_incomplete: tuple[str, ...]

    @property
    def template(self) -> pathlib.Path:
        return REPO / "templates" / f"{self.name}.md"

    @property
    def script(self) -> pathlib.Path:
        return REPO / "scripts" / f"{self.name}_vars.py"

    def load(self):
        """Import the vars script. Its paths assume cwd is the repo root."""
        spec = importlib.util.spec_from_file_location(self.script.stem, self.script)
        loaded = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(loaded)
        return loaded

    def spec_paths(self) -> list[pathlib.Path]:
        return sorted((REPO / self.load().USE_CASES).glob("*.yaml"))


MINING = Kind("nam_mining_registry", ("access", "systems", "dismech_handoff"))
SURVEY = Kind("nam_method_survey", ("definition", "seed_papers", "questions"))
MODEL_KINDS = Kind("model_kind_survey", ("scope", "boundaries", "questions"))
KINDS = (MINING, SURVEY, MODEL_KINDS)
