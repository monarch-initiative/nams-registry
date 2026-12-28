#!/usr/bin/env python3
"""Inventory the models DisMech holds, as candidate NAM records for this registry.

DisMech curates a model because a paper used it to establish something about a
disease mechanism, so the same model is curated again in every entry that uses
it, and a model instance is not yet a NAM. This script reads the model slots of
DisMech entries and modules, groups the instances into candidate NAMs, works out
what each candidate's NAMO class would be, and says which candidates the
registry already holds.

It is read-only. It writes no records and does not touch ``namo_records/``: drafting is
scripts/write_dismech_models.py, and the decisions in between belong to a
curator. See https://github.com/monarch-initiative/nams-registry/issues/150.

DisMech's knowledge base is never copied into this repository. It is read from,
in order:

1. ``DISMECH_DIR``, if it is set: a local checkout, read in place.
2. ``dismech`` next to this repository, read in place. This is the usual case,
   since most people working in this registry have DisMech checked out, and it
   needs no configuration. A warning says when the checkout is not at the
   commit pyproject.toml pins, because an entry curated since then may hold
   enum values this registry's crosswalk has not seen.
3. GitHub, only when there is no local checkout, at the commit pinned for the
   ``dismech`` dependency in pyproject.toml, or ``DISMECH_REF``. A named entry
   is fetched as the one file it is, a few tens of kilobytes; the repository
   tarball is downloaded only for ``--all``, or for a name GitHub does not
   serve. Either way it is cached under ``cache/dismech/<commit>/``, which is
   not committed.

What the crosswalk cannot decide, the inventory reports rather than guesses: an
unmapped model type, a DisMech field with nowhere to go, two instances that may
or may not be one NAM. Every such case becomes a question in the output.

Models can also be selected by what they model rather than where they are
curated: ``--mechanism`` matches the mechanism nodes a model is linked to, and
``--classification`` the classification values of its entry. With either and
no entries named, the whole knowledge base is read.

    just dismech-model-inventory Contact_Dermatitis
    just dismech-model-inventory --mechanism 'insulin|beta[- ]cell' --format tsv
    just dismech-model-inventory --classification ENDOCRINOLOGY_METABOLISM
    uv run python scripts/fetch_dismech_models.py --entry Contact_Dermatitis
    uv run python scripts/fetch_dismech_models.py --all --format md
    DISMECH_DIR=~/src/dismech uv run python scripts/fetch_dismech_models.py --entry Psoriasis
"""

import argparse
import contextlib
import re
import sys
from pathlib import Path

from nams_registry.dismech_models import (
    CROSSWALK,
    dismech_files,
    group,
    harvest,
    notes_for,
    questions_for,
    registry_index,
    select,
    variant_overlaps,
    yaml,
)
from nams_registry.dismech_models import existing as existing_record

# --------------------------------------------------------------------------
# Output


def rows(candidates, crosswalk, index, overlaps=None):
    """Return one row per candidate, with its class, overlap, decisions and notes.

    ``overlaps`` is variant_overlaps() over every candidate read. When a
    selection has narrowed ``candidates``, it is passed in so that a candidate
    is still asked about a similarly named one outside the selection.
    """
    out = []
    if overlaps is None:
        overlaps = variant_overlaps(candidates)
    for candidate in sorted(candidates, key=lambda c: c["name"].lower()):
        namo_type, source, questions = questions_for(candidate, crosswalk, overlaps)
        record, how = existing_record(candidate, index)
        out.append(
            {
                "name": candidate["name"],
                "instances": len(candidate["instances"]),
                "entries": sorted({i["entry"] for i in candidate["instances"]}),
                "slots_from_dismech": sorted(candidate["slots"]),
                "dismech_types": sorted(
                    {
                        str(i["type_value"])
                        for i in candidate["instances"]
                        if i["type_value"]
                    }
                ),
                "namo_type": namo_type,
                "namo_type_source": source,
                "publications": sorted(candidate["publications"]),
                "cited_references": sorted(candidate["cited_references"]),
                "mechanism_targets": sorted(
                    {t for i in candidate["instances"] for t in i["mechanism_targets"]}
                ),
                "evidence": sum(1 for i in candidate["instances"] if i["has_evidence"]),
                "existing_record": record,
                "matched_by": how,
                "to_decide": questions,
                "notes": notes_for(candidate),
            }
        )
    return out


def write_tsv(rows_, out):
    columns = [
        "name",
        "slots_from_dismech",
        "dismech_types",
        "namo_type",
        "existing_record",
        "matched_by",
        "namo_type_source",
        "instances",
        "entries",
        "publications",
        "cited_references",
        "mechanism_targets",
        "evidence",
        "to_decide",
        "notes",
    ]
    print("\t".join(columns), file=out)
    for row in rows_:
        values = []
        for column in columns:
            value = row[column]
            if isinstance(value, list):
                value = " | ".join(str(v) for v in value)
            values.append("" if value is None else str(value).replace("\t", " "))
        print("\t".join(values), file=out)


def cell(value):
    """Return a value safe to put in a markdown table cell.

    A model name holding a "|" would otherwise shift every column after it.
    """
    return str(value or "").replace("|", r"\|")


def write_md(rows_, out, provenance, unmapped, selection=""):
    new = [r for r in rows_ if not r["existing_record"]]
    held = [r for r in rows_ if r["existing_record"]]
    print(f"# DisMech model inventory\n\nRead from {provenance}.\n", file=out)
    if selection:
        print(f"Selected: {selection}.\n", file=out)
    print(
        f"{len(rows_)} candidate NAMs from "
        f"{sum(r['instances'] for r in rows_)} model instances: "
        f"{len(new)} with no registry record, {len(held)} already held.\n",
        file=out,
    )
    print(
        "A registry record with a note in brackets is a likely match for a "
        "curator to confirm; one with no note matched on its name.\n",
        file=out,
    )
    print(
        "| Candidate | Instances | DisMech type | NAMO class | Registry record |",
        file=out,
    )
    print("|---|---|---|---|---|", file=out)
    for row in rows_:
        matched = (
            f" ({row['matched_by']})" if row["matched_by"] not in ("", "name") else ""
        )
        print(
            f"| {cell(row['name'])} | {row['instances']} "
            f"| {cell(', '.join(row['dismech_types'])) or '--'} "
            f"| {row['namo_type'] or '**none**'} "
            f"| {cell(row['existing_record']) or '--'}{matched} |",
            file=out,
        )
    print("\n## For a curator to decide\n", file=out)
    asked = False
    for row in rows_:
        if not row["to_decide"]:
            continue
        asked = True
        print(f"**{row['name']}**", file=out)
        for question in row["to_decide"]:
            print(f"- {question}", file=out)
        print(file=out)
    if not asked:
        print("None.\n", file=out)
    print("## Notes\n", file=out)
    noted = {}
    for row in rows_:
        for note in row["notes"]:
            noted.setdefault(note, []).append(row["name"])
    for note, names in noted.items():
        print(f"- {len(names)} of {len(rows_)} candidates: {note}", file=out)
    if not noted:
        print("None.", file=out)
    print(file=out)
    if unmapped:
        print("## DisMech fields with no mapping\n", file=out)
        print(
            "Present on a model read here and absent from the crosswalk's "
            "`fields`, so nothing carries them over:\n",
            file=out,
        )
        for field, where in sorted(unmapped.items()):
            print(f"- `{field}` — on {', '.join(sorted(where)[:4])}", file=out)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "entries",
        nargs="*",
        metavar="NAME",
        help="DisMech entries or modules, e.g. Contact_Dermatitis.",
    )
    parser.add_argument(
        "--entry",
        action="append",
        default=[],
        metavar="NAME",
        help="The same, named explicitly. Repeatable.",
    )
    parser.add_argument("--all", action="store_true", help="Every entry and module.")
    parser.add_argument(
        "--mechanism",
        metavar="REGEX",
        help="Keep models linked to a mechanism node whose name matches, "
        "ignoring case. Reads every entry unless entries are named.",
    )
    parser.add_argument(
        "--classification",
        metavar="REGEX",
        help="Keep models curated in an entry with a classification value "
        "that matches, e.g. ENDOCRINOLOGY_METABOLISM. With --mechanism, a "
        "model matching either is kept.",
    )
    parser.add_argument("--format", choices=("tsv", "md"), default="md")
    parser.add_argument("--out", type=Path, help="Write here instead of stdout.")
    args = parser.parse_args()
    entries = args.entries + args.entry
    selecting = bool(args.mechanism or args.classification)
    if not entries and not args.all and not selecting:
        parser.error(
            "name an entry, e.g. Contact_Dermatitis, pass --all, or select "
            "with --mechanism or --classification"
        )
    # Checked before DisMech is read, so a typo fails at once rather than
    # after every file in the knowledge base has been loaded.
    for option, pattern in (
        ("--mechanism", args.mechanism),
        ("--classification", args.classification),
    ):
        if pattern:
            try:
                re.compile(pattern)
            except re.error as error:
                parser.error(f"{option} {pattern!r} is not a valid regex: {error}")

    crosswalk = yaml.safe_load(CROSSWALK.read_text())
    files, provenance = dismech_files(crosswalk, entries, args.all or not entries)
    instances, unmapped = harvest(files, crosswalk)
    # Grouped before selecting, so a selected model keeps all its instances,
    # and asked about similar names among every candidate, not just the
    # selected ones.
    grouped = group(instances)
    candidates = select(grouped, args.mechanism, args.classification)
    selection = " or ".join(
        part
        for part in (
            args.mechanism
            and f"models linked to a mechanism node matching /{args.mechanism}/",
            args.classification
            and f"models in entries classified /{args.classification}/",
        )
        if part
    )
    inventory = rows(candidates, crosswalk, registry_index(), variant_overlaps(grouped))
    kept = sum(len(c["instances"]) for c in candidates)

    with contextlib.ExitStack() as stack:
        out = stack.enter_context(args.out.open("w")) if args.out else sys.stdout
        if args.format == "tsv":
            write_tsv(inventory, out)
        else:
            write_md(inventory, out, provenance, unmapped, selection)
    if args.out:
        print(f"DisMech: wrote {args.out}", file=sys.stderr)
    if selecting:
        print(
            f"DisMech: selected {len(candidates)} of {len(grouped)} candidate "
            f"NAM(s): {selection}",
            file=sys.stderr,
        )
    print(
        f"DisMech: {len(files)} file(s), {kept} model instance(s), "
        f"{len(candidates)} candidate NAM(s), "
        f"{sum(1 for r in inventory if not r['existing_record'])} not in the registry",
        file=sys.stderr,
    )


if __name__ == "__main__":
    main()
