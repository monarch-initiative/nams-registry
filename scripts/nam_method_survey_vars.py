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

import argparse
import pathlib
import re
import sys

import yaml

TEMPLATE = pathlib.Path("templates/nam_method_survey.md")
USE_CASES = pathlib.Path("templates/nam_method_surveys")
HAND_WRITTEN = (
    "method",
    "definition",
    "scope",
    "literature",
    "seed_papers",
    "known_variants",
    "questions",
)
STEM = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def use_case(slug: str) -> dict:
    """Load one spec, insisting on every field the template needs."""
    spec_path = USE_CASES / f"{slug}.yaml"
    if not spec_path.is_file():
        available = (
            ", ".join(sorted(p.stem for p in USE_CASES.glob("*.yaml"))) or "none"
        )
        raise SystemExit(f"No spec {slug!r}. Available: {available}")
    spec = yaml.safe_load(spec_path.read_text(encoding="utf-8")) or {}
    missing = [k for k in ("stem", *HAND_WRITTEN) if not spec.get(k)]
    if missing:
        raise SystemExit(f"{spec_path} is missing: {', '.join(missing)}")
    if not STEM.match(spec["stem"]):
        raise SystemExit(f"{spec_path}: stem must be lower-case words joined by '-'")
    return spec


def variables(spec: dict) -> dict[str, str]:
    """Return every template variable for one method."""
    return {k: str(spec[k]).rstrip() for k in HAND_WRITTEN}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument("slug", help="spec in templates/nam_method_surveys/, without .yaml")
    ap.add_argument(
        "--format",
        choices=("null", "stem", "prompt"),
        default="null",
        help="NUL-separated name=value records (default), the report stem, "
        "or the rendered prompt",
    )
    args = ap.parse_args(argv)

    if not TEMPLATE.is_file():
        print(f"{TEMPLATE} not found. Run from the repository root.", file=sys.stderr)
        return 1

    spec = use_case(args.slug)
    if args.format == "stem":
        print(spec["stem"])
        return 0

    values = variables(spec)
    if args.format == "prompt":
        from deep_research_client.processing.template_processor import (
            TemplateProcessor,
        )

        print(TemplateProcessor().render_template(TEMPLATE, values))
        return 0

    for name, value in values.items():
        sys.stdout.write(f"{name}={value}\0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
