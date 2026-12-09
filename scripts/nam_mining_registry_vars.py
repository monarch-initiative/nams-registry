#!/usr/bin/env python3
"""Collect the variables a registry NAM-mining prompt needs.

templates/nam_mining_registry.md asks a deep-research provider to describe each
system in one paper well enough to write one NAM record per system, and to report
the mechanisms the paper establishes in its own terms. The spec for one paper is
templates/nam_mining_registry/<slug>.yaml.

Seven variables are written by hand in the spec, because which systems a paper
holds and which of its claims are worth checking are the curator's judgement.
One is generated: ``record_field_definitions``, the registry's own definitions
of the fields a record holds, read from src/nams_registry/schema/nam_records.yaml
and the NAMO schema it imports. Generating it means the prompt cannot describe a
field differently from the schema the record is validated against.

This script only gathers the variables. `just nam-mining-registry` passes each
one as a ``--var`` to deep-research-client, through the same wrapper as
`just deep-research`, so no rendered prompt is ever committed.

    uv run python scripts/nam_mining_registry_vars.py ringers_2026_3d_cell_painting --format stem
    uv run python scripts/nam_mining_registry_vars.py ringers_2026_3d_cell_painting --format fields
    uv run python scripts/nam_mining_registry_vars.py ringers_2026_3d_cell_painting --format prompt

``--format prompt`` renders through the client's own TemplateProcessor, so the
preview cannot drift from what a run sends. It needs the ``research`` dependency
group; the other formats do not.

The DisMech counterpart is dismech's `nam-mining-dismech` skill and its
templates/nam_mining_research.md, which test a paper's systems against named
DisMech nodes. This one starts from the registry record instead.
"""

from __future__ import annotations

import pathlib

from nams_registry import templated_research

TEMPLATE = pathlib.Path("templates/nam_mining_registry.md")
USE_CASES = pathlib.Path("templates/nam_mining_registry")
SCHEMA = pathlib.Path("src/nams_registry/schema/nam_records.yaml")
HAND_WRITTEN = (
    "reference",
    "access",
    "paper_summary",
    "systems",
    "claims_to_verify",
    "does_not_model",
    "dismech_handoff",
)
GENERATED = ("record_field_definitions",)

# The record slots a run can inform. The rest (source_resources, dismech_status,
# the dates) are written by the curator, not read from a paper.
RECORD_SLOTS = (
    "model",
    "synonyms",
    "species",
    "applications",
    "limitations",
    "measured_targets",
    "compared_with",
)
# Classes whose attributes a run fills inside those slots.
NESTED_CLASSES = ("NAMStatement", "Excerpt", "MeasuredTarget", "Comparison")


def use_case(slug: str) -> dict:
    """Load one spec, insisting on every field the template needs."""
    return templated_research.load_spec(USE_CASES, slug, HAND_WRITTEN)


def _text(description: str | None) -> str:
    return " ".join((description or "").split())


def _values(view, range_name: str | None) -> str:
    enum = view.get_enum(range_name) if range_name else None
    if not enum or not enum.permissible_values:
        return ""
    return " Values: " + ", ".join(enum.permissible_values) + "."


def _slot_line(view, slot, indent: str = "") -> str:
    line = f"{indent}- `{slot.name}`"
    if slot.range and slot.range != "string":
        line += f" ({slot.range}{', list' if slot.multivalued else ''})"
    description = _text(slot.description)
    if description:
        line += f": {description}"
    return line + _values(view, slot.range)


def record_field_definitions(schema: pathlib.Path = SCHEMA) -> str:
    """The registry's definitions of a record's fields, as a markdown list."""
    from linkml_runtime.utils.schemaview import SchemaView

    view = SchemaView(str(schema))
    lines = ["**The record** (NAMRecord):", ""]
    for name in RECORD_SLOTS:
        lines.append(_slot_line(view, view.induced_slot(name, "NAMRecord")))

    root = view.induced_slot("model", "NAMRecord").range
    shared = {s.name for s in view.class_induced_slots(root)}
    lines += ["", f"**The model** ({root}, from NAMO), fields every model has:", ""]
    for slot in view.class_induced_slots(root):
        if slot.name not in ("id", "models"):
            lines.append(_slot_line(view, slot))

    lines += [
        "",
        "**Model types.** Set the model's `type` to the most specific that fits, "
        "and give the fields that type adds where the paper supports them:",
        "",
    ]
    added = {}
    for name in sorted(view.class_descendants(root, reflexive=False)):
        cls = view.get_class(name)
        if cls.abstract:
            continue
        slots = [s for s in view.class_induced_slots(name) if s.name not in shared]
        for slot in slots:
            added.setdefault(slot.name, slot)
        line = f"- `{name}`: {_text(cls.description)}"
        if slots:
            line += " Adds: " + ", ".join(f"`{s.name}`" for s in slots) + "."
        lines.append(line)

    lines += ["", "**What the type-specific fields mean:**", ""]
    for name in sorted(added):
        lines.append(_slot_line(view, added[name]))

    for name in NESTED_CLASSES:
        cls = view.get_class(name)
        lines += ["", f"**{name}**: {_text(cls.description)}", ""]
        for slot in view.class_induced_slots(name):
            lines.append(_slot_line(view, slot))
    return "\n".join(lines)


def variables(spec: dict, fields: str | None = None) -> dict[str, str]:
    """Return every template variable for one paper."""
    values = templated_research.hand_written(spec, HAND_WRITTEN)
    values["record_field_definitions"] = (
        fields if fields is not None else record_field_definitions()
    )
    return values


def main(argv: list[str] | None = None) -> int:
    return templated_research.run(
        argv,
        doc=__doc__,
        template=TEMPLATE,
        spec_dir=USE_CASES,
        use_case=use_case,
        variables=variables,
        extra_formats={
            "fields": ("the generated field definitions", record_field_definitions)
        },
    )


if __name__ == "__main__":
    raise SystemExit(main())
