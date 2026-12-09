"""What every templated deep-research prompt shares.

A templated prompt is a committed template (``templates/<kind>.md``) filled from
a committed spec (``templates/<kind>/<slug>.yaml``). Each kind has a small script
in ``scripts/`` that names its template, its spec directory and its fields, and
adds whatever it generates itself. The private just recipe
``_templated-research`` runs any of them, and relies on each honouring the same
command line: ``<slug> --format null|stem|prompt``. That contract lives here so
the scripts cannot drift apart.

A spec's fields are text. ``load_spec`` refuses one written as a YAML list or
mapping, because ``str()`` of either would put a Python repr into a prompt that
a paid run then sends.
"""

from __future__ import annotations

import argparse
import pathlib
import re
import sys
from collections.abc import Callable, Mapping, Sequence

import yaml

STEM = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def load_spec(spec_dir: pathlib.Path, slug: str, fields: Sequence[str]) -> dict:
    """Load one spec, insisting on a stem and on every field, each as text."""
    spec_path = spec_dir / f"{slug}.yaml"
    if not spec_path.is_file():
        available = ", ".join(sorted(p.stem for p in spec_dir.glob("*.yaml"))) or "none"
        raise SystemExit(f"No spec {slug!r}. Available: {available}")
    spec = yaml.safe_load(spec_path.read_text(encoding="utf-8")) or {}
    required = ("stem", *fields)
    missing = [k for k in required if not spec.get(k)]
    if missing:
        raise SystemExit(f"{spec_path} is missing: {', '.join(missing)}")
    not_text = [k for k in required if not isinstance(spec[k], str)]
    if not_text:
        raise SystemExit(
            f"{spec_path}: these fields must be text, not a YAML list or mapping "
            f"(write a list as a '|-' block): {', '.join(not_text)}"
        )
    if not STEM.match(spec["stem"]):
        raise SystemExit(f"{spec_path}: stem must be lower-case words joined by '-'")
    return spec


def hand_written(spec: Mapping, fields: Sequence[str]) -> dict[str, str]:
    """The spec's own fields, as template variables."""
    return {k: spec[k].rstrip() for k in fields}


def run(
    argv: list[str] | None,
    *,
    doc: str | None,
    template: pathlib.Path,
    spec_dir: pathlib.Path,
    use_case: Callable[[str], dict],
    variables: Callable[[dict], dict[str, str]],
    extra_formats: Mapping[str, tuple[str, Callable[[], str]]] | None = None,
) -> int:
    """The command line every vars script shares.

    ``extra_formats`` maps a format name to its help text and a function
    returning what to print, for output only one kind has.
    """
    extra_formats = extra_formats or {}
    ap = argparse.ArgumentParser(
        description=doc, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    ap.add_argument("slug", help=f"spec in {spec_dir}/, without .yaml")
    described = [
        "NUL-separated name=value records (default)",
        "the report stem",
        *(text for text, _ in extra_formats.values()),
        "or the rendered prompt",
    ]
    ap.add_argument(
        "--format",
        choices=("null", "stem", *extra_formats, "prompt"),
        default="null",
        help=", ".join(described),
    )
    args = ap.parse_args(argv)

    if not template.is_file():
        print(f"{template} not found. Run from the repository root.", file=sys.stderr)
        return 1

    spec = use_case(args.slug)
    if args.format == "stem":
        print(spec["stem"])
        return 0
    if args.format in extra_formats:
        print(extra_formats[args.format][1]())
        return 0

    values = variables(spec)
    if args.format == "prompt":
        from deep_research_client.processing.template_processor import (
            TemplateProcessor,
        )

        print(TemplateProcessor().render_template(template, values))
        return 0

    for name, value in values.items():
        sys.stdout.write(f"{name}={value}\0")
    return 0
