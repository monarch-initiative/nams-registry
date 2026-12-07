#!/usr/bin/env python3
"""Write NAM records from the test methods fetched from CAMERA.

Reads what scripts/fetch_camera.py saves (``methods/<camid>.json`` and
``manifest.json``) and writes NAMRecords (see
src/nams_registry/schema/nam_records.yaml) into nams/.

One record per test method, and one per defined approach rule. CAMERA lists a
defined approach once for every combination of methods it can be run with,
e.g. "2 of 3 [DPRA, KeratinoSens, h-CLAT]" and "2 of 3 [ADRA, LuSens,
U-SENS]". The rule is the NAM and the combinations are variants of it, so
entries whose names match before the bracket are merged into one record that
lists every CAMERA entry it covers and every method the rule is run with. The
2026-12-07 fetch gave 27 methods and 40 defined approach entries under 5
rules.

What a record holds:

- ``model``: the name and, as the description, CAMERA's overview of the
  method. A merged defined approach has a description only when all of its
  entries share one overview, because CAMERA's overviews name the methods of
  one combination. No NAMO type: CAMERA's method type (in vitro, in chemico,
  in silico, defined approach) does not make the class clear.
- ``synonyms``: CAMERA's short name, e.g. DPRA.
- ``species``: the species CAMERA gives for the cells, named as the
  registry's term cache names it (CAMERA calls NCBITaxon:9986 "Lepus
  cuniculus").
- ``source_resources``: one ``camera`` entry with the CAMERA ids and pages,
  the method type, predicted endpoint, organ, cell lines, guidance and test
  guideline identifiers, and the AOP-Wiki AOPs and Key Events CAMERA links.
  ``methods_biomarkers`` holds the measured effects of a method, or the
  methods a defined approach combines.

CAMERA's performance values, reference chemicals, applicability domain,
supporting documents and validating and approving organisations are not in
the records: the schema has no slot for them. They stay in the fetched files
and on the CAMERA page each record links to.

The script owns only the records it writes. A record in nams/ with anything
the script does not write (applications, another source, ...) has been
curated and is left alone, and a CAMERA entry that a curated record already
names (in a camera source_ids) gets no record of its own. The script's own
records are rewritten on each run, so a hand edit to a field it writes is
lost: curate a record by adding to it. Records of entries CAMERA no longer
lists are removed.

Many CAMERA methods already have a record from another resource. The script
does not merge into those; it writes its own record and reports the records
that look like the same NAM, as leads for a person to check. To merge one by
hand, add the camera source entry to the existing record: the script then
stops writing its own.

    uv run python scripts/fetch_camera.py
    uv run python scripts/write_camera.py --dry-run     # report only, write nothing
    uv run python scripts/write_camera.py
"""

import argparse
import csv
import datetime
import json
import re
import sys
import unicodedata
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
RESOURCE = "camera"
PAGE = "https://camera.od.nih.gov/method-detail/{}"
MAX_ID_LENGTH = 60
DEFINED_APPROACH = "Defined Approach"

# Spellings CAMERA uses for one method inside defined approach names, by the
# spelling it uses for the method's own entry.
PART_SPELLINGS = {"QSARtb": "QSAR TB", "GARDSkin": "GARDskin", "Il-8 Luc": "IL-8 Luc"}

# Words too common in method names to suggest two records are the same NAM.
GENERIC_WORDS = {
    "a", "an", "and", "approach", "approaches", "assay", "defined", "for",
    "in", "method", "model", "of", "on", "or", "test", "the", "to", "v6",
    "eit", "sit", "sct", "eitl", "eits",
}  # fmt: skip

# The keys a record this script writes can have. A record with any other key
# has been curated, and the script leaves it alone.
RECORD_KEYS = {"model", "synonyms", "species", "source_resources"}
MODEL_KEYS = {"id", "name", "description", "description_scope"}
SOURCE_KEYS = {
    "resource",
    "source_urls",
    "accessed_on",
    "source_ids",
    "method_type",
    "endpoints",
    "organs",
    "cell_lines",
    "guidelines",
    "methods_biomarkers",
    "aops",
    "key_events",
}


# Misspellings in CAMERA's text, corrected in the records. Kept here, not in
# the record files, so they survive a rerun. Report new ones to CAMERA as well.
WORD_CORRECTIONS = {"accpted": "accepted"}
WORD_PATTERN = re.compile(r"\b(" + "|".join(WORD_CORRECTIONS) + r")\b")


def clean(text):
    """Collapse whitespace, including non-breaking spaces, and correct known misspellings."""
    if not text:
        return text
    return WORD_PATTERN.sub(
        lambda m: WORD_CORRECTIONS[m.group(1)], " ".join(text.split())
    )


def split(text):
    """The values of one of CAMERA's semicolon-separated fields."""
    return [clean(part) for part in (text or "").split(";") if part.strip()]


def union(values):
    """The values in first-seen order, without blanks or repeats."""
    return list(dict.fromkeys(v for v in values if v))


def slug(name):
    ascii_name = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode()
    text = re.sub(r"[^a-z0-9]+", "-", ascii_name.lower()).strip("-")
    if len(text) > MAX_ID_LENGTH:
        text = text[:MAX_ID_LENGTH].rsplit("-", 1)[0]
    return text


def words(text):
    return set(re.findall(r"[a-z0-9]+", (text or "").lower())) - GENERIC_WORDS


def rule_name(name):
    """A defined approach's name without the methods in brackets."""
    return clean(name.split("[")[0])


def parts(name):
    """The methods named in brackets in a defined approach's name."""
    inside = re.search(r"\[(.*)\]", name)
    names = re.split(r"[,;]", inside.group(1)) if inside else []
    return [PART_SPELLINGS.get(clean(n), clean(n)) for n in names if n.strip()]


def numbers(text, label):
    """The ids in text such as "KE 396: Covalent Binding, Protein; KE 826: ..."."""
    return [int(n) for n in re.findall(rf"\b{label} (\d+):", text or "")]


def group_key(method):
    if method["testMethodType"] == DEFINED_APPROACH:
        return "rule:" + rule_name(method["testMethodFullname"]).lower()
    return "method:" + method["camid"]


def taxon_names(root):
    """NCBITaxon labels from the registry's term cache, by id."""
    path = root / "cache/ncbitaxon/terms.csv"
    if not path.exists():
        return {}
    with path.open() as handle:
        return {row[0]: row[1] for row in csv.reader(handle) if len(row) > 1}


def species(methods, names, report):
    found = {}
    for method in methods:
        taxon = method.get("cellNcbiTaxid")
        if not taxon:
            continue
        taxon = "NCBITaxon:" + taxon.split(":")[-1]
        if taxon not in names:
            report["taxa_not_in_cache"].add(taxon)
        found[taxon] = names.get(taxon) or method.get("cellSpeciesLatinName")
    return [{"id": taxon, "name": name} for taxon, name in found.items()]


def build_record(methods, accessed_on, names, report):
    """One record from a method, or from the entries of a defined approach rule."""
    methods = sorted(methods, key=lambda m: int(m["camid"]))
    first = methods[0]
    defined_approach = first["testMethodType"] == DEFINED_APPROACH
    endpoints = union(m["predictedEndpoint"] for m in methods)

    if defined_approach:
        name = rule_name(first["testMethodFullname"])
        short = rule_name(first["testMethodShortname"])
        if "defined approach" not in name.lower():
            name = f"{name} defined approach for {endpoints[0].lower()}"
        linked = union(p for m in methods for p in parts(m["testMethodFullname"]))
    else:
        name = clean(first["testMethodFullname"])
        short = clean(first["testMethodShortname"])
        linked = union(e for m in methods for e in split(m["measuredEffect"]))

    model = {"id": None, "name": name}  # the caller sets the id
    overviews = union(clean(m["testMethodOverview"]) for m in methods)
    if len(overviews) == 1:
        model["description"] = overviews[0]
        model["description_scope"] = "METHOD"

    aops, events = [], []
    for method in methods:
        aops += numbers(method.get("relatedAop"), "AOP")
        events += numbers(method.get("relatedKeyEvents"), "KE")
        for entry in method.get("aopWikiEntry") or []:
            (aops if entry["entryType"] == "AOP" else events).append(entry["aopWikiId"])

    source = {
        "resource": RESOURCE,
        "source_urls": [PAGE.format(m["camid"]) for m in methods],
        "accessed_on": accessed_on,
        "source_ids": [m["camid"] for m in methods],
        "method_type": first["testMethodType"],
        "endpoints": endpoints,
        "organs": union(o for m in methods for o in split(m["organ"])),
        "cell_lines": union(c for m in methods for c in split(m["cellLineName"])),
        "guidelines": union(
            clean(g["guidanceGuidelineIdentifier"])
            for m in methods
            for g in m.get("guidanceGuideline") or []
        ),
        "methods_biomarkers": linked,
        "aops": [f"aop:{n}" for n in sorted(set(aops))],
        "key_events": [f"aop.events:{n}" for n in sorted(set(events))],
    }
    record = {
        "model": model,
        "synonyms": [short] if short and short.lower() != name.lower() else [],
        "species": species(methods, names, report),
        "source_resources": [{k: v for k, v in source.items() if v not in (None, [])}],
    }
    return {k: v for k, v in record.items() if v != []}


def is_generated(record):
    """Whether a record in nams/ is one this script writes, not a curated one."""
    sources = record.get("source_resources") or []
    return (
        set(record) <= RECORD_KEYS
        and set(record.get("model") or {}) <= MODEL_KEYS
        and len(sources) == 1
        and sources[0].get("resource") == RESOURCE
        and set(sources[0]) <= SOURCE_KEYS
    )


def read_nams(nams_dir):
    """The records in nams/, split into this script's and curated ones, by path."""
    generated, curated = {}, {}
    for path in sorted(nams_dir.glob("*.yaml")):
        record = yaml.safe_load(path.read_text())
        (generated if is_generated(record) else curated)[path] = record
    return generated, curated


def curated_camids(curated):
    """The CAMERA ids that curated NAM records name."""
    camids = set()
    for record in curated.values():
        for source in record.get("source_resources", []):
            if source.get("resource") == RESOURCE:
                camids.update(str(i) for i in source.get("source_ids", []))
    return camids


def possible_overlaps(records, curated):
    """Records from other sources that may be the same NAM as a CAMERA record.

    A lead for a person to check, not a match. A method's lead is a record
    whose name, synonyms or id hold every distinctive word of the method's
    short or full name: "h-CLAT" finds "Human Cell Line Activation (h-CLAT)
    Test", and "DPRA" also finds the kinetic DPRA, which is another method. A
    defined approach's lead is a record named as a defined approach for the
    same organ.
    """
    others = []
    for path, record in curated.items():
        model = record.get("model") or {}
        text = " ".join([path.stem, model.get("name", ""), *record.get("synonyms", [])])
        others.append((path.stem, text.lower(), words(text)))

    leads = {}
    for record in records:
        source = record["source_resources"][0]
        if source["method_type"] == DEFINED_APPROACH:
            organs = {o.lower() for o in source.get("organs", [])}
            found = [
                stem
                for stem, text, have in others
                if "defined approach" in text and organs & have
            ]
        else:
            names = [record["model"]["name"], *record.get("synonyms", [])]
            wanted = [w for w in map(words, names) if w]
            found = [
                stem for stem, _, have in others if any(want <= have for want in wanted)
            ]
        if found:
            leads[record["model"]["id"]] = found
    return leads


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument(
        "--input",
        type=Path,
        default=ROOT / "tmp/camera",
        help="Directory fetch_camera.py wrote into (default: tmp/camera)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "nams",
        help="Directory of NAM records to write into (default: nams)",
    )
    parser.add_argument(
        "--accessed-on",
        help="The date CAMERA was fetched (default: the fetched_at date in manifest.json)",
    )
    parser.add_argument(
        "--dry-run", action="store_true", help="Report only; write and remove nothing"
    )
    args = parser.parse_args(argv)

    accessed_on = args.accessed_on
    if not accessed_on:
        manifest = json.loads((args.input / "manifest.json").read_text())
        accessed_on = manifest["fetched_at"][:10]
    datetime.date.fromisoformat(accessed_on)

    methods = [
        json.loads(path.read_text())
        for path in sorted((args.input / "methods").glob("*.json"))
    ]
    methods.sort(key=lambda m: int(m["camid"]))

    args.output.mkdir(parents=True, exist_ok=True)
    generated, curated = read_nams(args.output)
    named = curated_camids(curated)
    groups = {}
    for method in methods:
        if method["camid"] not in named:
            groups.setdefault(group_key(method), []).append(method)

    report = {"taxa_not_in_cache": set()}
    names = taxon_names(ROOT)
    records = [build_record(g, accessed_on, names, report) for g in groups.values()]

    # Ids from names; a name that slugs the same as another's, or as a
    # curated record's id, gets "camera" and its first CAMERA id appended.
    taken = {path.stem for path in curated}
    for record in records:
        record_id = slug(record["model"]["name"])
        if record_id in taken:
            record_id = (
                f"{record_id}-camera-{record['source_resources'][0]['source_ids'][0]}"
            )
        taken.add(record_id)
        record["model"]["id"] = record_id

    written = {args.output / f"{r['model']['id']}.yaml" for r in records}
    removed = [path for path in generated if path not in written]
    if not args.dry_run:
        for record in records:
            path = args.output / f"{record['model']['id']}.yaml"
            path.write_text(
                yaml.safe_dump(record, sort_keys=False, allow_unicode=True, width=88)
            )
        for path in removed:
            path.unlink()

    merged = {
        r["model"]["id"]: len(r["source_resources"][0]["source_ids"])
        for r in records
        if len(r["source_resources"][0]["source_ids"]) > 1
    }
    summary = {
        "camera_entries": len(methods),
        "named_by_a_curated_record": len([m for m in methods if m["camid"] in named]),
        "records": len(records),
        "new": len([p for p in written if p not in generated]),
        "removed": len(removed),
        "dry_run": args.dry_run,
        "entries_merged_into_one_record": merged,
        "without_description": [
            r["model"]["id"] for r in records if "description" not in r["model"]
        ],
        "taxa_not_in_cache": sorted(report["taxa_not_in_cache"]),
        "possible_overlaps": possible_overlaps(records, curated),
    }
    print(json.dumps(summary, indent=1), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
