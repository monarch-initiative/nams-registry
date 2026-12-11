#!/usr/bin/env python3
"""Collect the variables a model-kind survey prompt needs.

templates/model_kind_survey.md asks a deep-research provider to find, for each
kind of model under one NAMO class, a primary source that defines it in a
sentence that can be quoted exactly, the paper that founded it, and where it
ends and its neighbours begin. The spec for one survey is
templates/model_kind_surveys/<slug>.yaml. The first, in_silico_models.yaml,
covers the subclasses of NAMO's InSilicoModel (monarch-initiative/namo#87).

Most variables are written by hand in the spec: which boundaries are disputed
and which adjacent kinds to look for are the curator's judgement. One is
generated: ``namo_kinds``, the kinds the survey covers, each with NAMO's own
description and the links NAMO already gives it. It is read from the NAMO the
registry pins (through src/nams_registry/schema/nam_records.yaml), as every
concrete descendant of the spec's ``parent_class``. Generating it means the
survey cannot leave out a class NAMO has, or describe one in words NAMO no
longer uses.

This script only gathers the variables. `just model-kind-survey` passes each
one as a ``--var`` to deep-research-client, through the same wrapper as
`just deep-research`, so no rendered prompt is ever committed.

    uv run python scripts/model_kind_survey_vars.py in_silico_models --format stem
    uv run python scripts/model_kind_survey_vars.py in_silico_models --format kinds
    uv run python scripts/model_kind_survey_vars.py in_silico_models --format prompt

``--format prompt`` renders through the client's own TemplateProcessor, so the
preview cannot drift from what a run sends. It needs the ``research`` dependency
group; the other formats do not.
"""

from __future__ import annotations

import pathlib

from nams_registry import templated_research

TEMPLATE = pathlib.Path("templates/model_kind_survey.md")
USE_CASES = pathlib.Path("templates/model_kind_surveys")
SCHEMA = pathlib.Path("src/nams_registry/schema/nam_records.yaml")
HAND_WRITTEN = (
    "parent_class",
    "scope",
    "kind_notes",
    "boundaries",
    "adjacent_kinds",
    "questions",
)
GENERATED = ("namo_kinds",)

# The links NAMO already gives a class, which a survey should check rather than
# repeat. Mappings are shown as given; see_also as URLs.
LINK_FIELDS = (
    "see_also",
    "exact_mappings",
    "close_mappings",
    "narrow_mappings",
    "broad_mappings",
    "related_mappings",
)


def use_case(slug: str) -> dict:
    """Load one spec, insisting on every field the template needs."""
    return templated_research.load_spec(USE_CASES, slug, HAND_WRITTEN)


def _text(description: str | None) -> str:
    return " ".join((description or "").split())


def kind_names(parent: str, schema: pathlib.Path = SCHEMA) -> list[str]:
    """Every concrete NAMO class under ``parent``, sorted."""
    from linkml_runtime.utils.schemaview import SchemaView

    view = SchemaView(str(schema))
    if parent not in view.all_classes():
        raise SystemExit(f"parent_class {parent!r} is not a class in {schema}")
    return sorted(
        name
        for name in view.class_descendants(parent, reflexive=False)
        if not view.get_class(name).abstract
    )


def namo_kinds(parent: str, schema: pathlib.Path = SCHEMA) -> str:
    """The kinds under ``parent``, with NAMO's wording, as a markdown list."""
    from linkml_runtime.utils.schemaview import SchemaView

    view = SchemaView(str(schema))
    names = kind_names(parent, schema)
    root = view.get_class(parent)
    lines = [
        f"NAMO's `{parent}`: {_text(root.description)}",
        "",
        f"The {len(names)} kinds under it:",
        "",
    ]
    for name in names:
        cls = view.get_class(name)
        line = f"- `{name}`"
        if cls.is_a and cls.is_a != parent:
            line += f" (a kind of `{cls.is_a}`)"
        line += f": {_text(cls.description) or 'no description.'}"
        links = []
        for field in LINK_FIELDS:
            values = getattr(cls, field, None) or []
            if values:
                links.append(f"{field.replace('_', ' ')}: {', '.join(values)}")
        if links:
            line += " NAMO links it to " + "; ".join(links) + "."
        lines.append(line)
    return "\n".join(lines)


def variables(spec: dict, kinds: str | None = None) -> dict[str, str]:
    """Return every template variable for one survey."""
    values = templated_research.hand_written(spec, HAND_WRITTEN)
    values["parent_class"] = values["parent_class"].strip()
    values["namo_kinds"] = (
        kinds if kinds is not None else namo_kinds(values["parent_class"])
    )
    return values


def main(argv: list[str] | None = None) -> int:
    # run() loads the spec before it calls an extra format, so keep it for one.
    loaded: dict = {}

    def load(slug: str) -> dict:
        loaded.update(use_case(slug))
        return loaded

    def kinds() -> str:
        return namo_kinds(loaded["parent_class"].strip())

    return templated_research.run(
        argv,
        doc=__doc__,
        template=TEMPLATE,
        spec_dir=USE_CASES,
        use_case=load,
        variables=variables,
        extra_formats={"kinds": ("the generated list of NAMO kinds", kinds)},
    )


if __name__ == "__main__":
    raise SystemExit(main())
