#!/usr/bin/env python3
"""Collect the variables a NAM method-survey prompt needs.

templates/nam_method_survey.md asks a deep-research provider for a broad overview
of one method across its literature: its variants, how it changed over time, who
develops it, what it is used for and what it cannot do. The spec for one method
is templates/nam_method_surveys/<slug>.yaml.

Every variable is written by hand in the spec. Which papers open the question
and what counts as the method are the curator's judgement, and a survey fills no
record, so nothing here is generated from the schema.

This script only gathers the variables. `just nam-method-survey` passes each one
as a ``--var`` to deep-research-client, through the same wrapper as
`just deep-research`, so no rendered prompt is ever committed.

    uv run python scripts/nam_method_survey_vars.py cell_painting --format stem
    uv run python scripts/nam_method_survey_vars.py cell_painting --format prompt

``--format prompt`` renders through the client's own TemplateProcessor, so the
preview cannot drift from what a run sends. It needs the ``research`` dependency
group; the other formats do not.

The per-paper counterpart is scripts/nam_mining_registry_vars.py. A survey finds
the papers worth reading one at a time; that one reads them.
"""

from __future__ import annotations

import pathlib

from nams_registry import templated_research

TEMPLATE = pathlib.Path("templates/nam_method_survey.md")
USE_CASES = pathlib.Path("templates/nam_method_surveys")
HAND_WRITTEN = (
    "method",
    "definition",
    "scope",
    "literature",
    "seed_papers",
    "variant_dimensions",
    "known_variants",
    "improvement_measures",
    "example_uses",
    "data_and_software",
    "questions",
)


def use_case(slug: str) -> dict:
    """Load one spec, insisting on every field the template needs."""
    return templated_research.load_spec(USE_CASES, slug, HAND_WRITTEN)


def variables(spec: dict) -> dict[str, str]:
    """Return every template variable for one method."""
    return templated_research.hand_written(spec, HAND_WRITTEN)


def main(argv: list[str] | None = None) -> int:
    return templated_research.run(
        argv,
        doc=__doc__,
        template=TEMPLATE,
        spec_dir=USE_CASES,
        use_case=use_case,
        variables=variables,
    )


if __name__ == "__main__":
    raise SystemExit(main())
