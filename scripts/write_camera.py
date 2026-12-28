#!/usr/bin/env python3
"""Write NAM records from the test methods fetched from CAMERA.

Reads what scripts/fetch_camera.py saves (``methods/<camid>.json`` and
``manifest.json``) and writes NAMRecords (see
src/nams_registry/schema/nam_records.yaml) into namo_records/.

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
  one combination. The NAMO type comes from the table NAMO_CLASS below, by
  CAMERA id. CAMERA's method type alone does not give it ("In Vitro" covers
  cell lines, reconstructed tissues, excised tissue and a recombinant
  enzyme), so each class was chosen by reading CAMERA's description of the
  method and its cell line. A record has no type when NAMO has no class for
  it: a defined approach (monarch-initiative/namo#70) and a method on
  excised animal tissue. A method CAMERA adds later has none until it is
  added to the table; the run reports the records without a type.
- ``synonyms``: CAMERA's short name, e.g. DPRA.
- ``species``: the species CAMERA gives for the cells, named as the
  registry's term cache names it (CAMERA calls NCBITaxon:9986 "Lepus
  cuniculus"). A defined approach also has the species of the methods it
  combines: CAMERA gives a defined approach entry one species, and the
  Defined Approach for Solids, entered as human, includes the bovine BCOP.
  An entry with no cells takes the species of its recombinant protein
  (CAMERA's "transfect" fields): the Human Recombinant Microsomal Aromatase
  Assay, a cell-free system with a human enzyme, is Homo sapiens.
- ``source_resources``: one ``camera`` entry with the CAMERA ids and pages,
  the method type, predicted endpoint, organ, cell lines, guidance and test
  guideline identifiers, and the AOP-Wiki AOPs and Key Events CAMERA links.
  ``methods_biomarkers`` holds the measured effects of a method, or the
  methods a defined approach combines.

The methods a defined approach combines are read from the brackets of its
name and matched to CAMERA's own entries by short name, ignoring case and
spacing ("QSARtb" is "QSAR TB"), so each is written as its entry spells it.
A part with no entry of its own is kept as written: "PCP", the
physicochemical properties, and "BCOP LLBO", the BCOP read with a laser
light-based opacitometer, which is matched to BCOP through the entry's list
of associated methods. That list (``associatedTestMethodData``) is not the
main source because, in the 2026-12-07 fetch, 10 of the 40 defined approach
entries have none and one names a method its own name does not; the run
reports both.

- ``limitations``: what CAMERA calls the applicability domain, and shows as
  "Validated Chemical Applicability": a paragraph on which substances the
  method can and cannot test and what it cannot detect. It is copied as
  given, so a limitation may open with what the method is applicable to.
  Each one links the CAMERA pages it is from. A merged defined approach has
  one limitation per distinct text among its entries.

CAMERA's performance values, reference chemicals, supporting documents and validating and approving organisations are not in
the records: the schema has no slot for them. They are on the CAMERA page
each record links to, and in the fetched files, which are not committed.

The script owns only the records it writes. A record in namo_records/ with anything
the script does not write (applications, another source, a limitation that
does not link a CAMERA page, ...) has been curated and is left alone, and a CAMERA entry that a curated record already
names (in a camera source_ids) gets no record of its own. Nor does any other
entry of the same defined approach rule: a curated record that names one "2
of 3" entry stands for the rule, and the run reports the rule's entries it
does not name yet, to be added to it by hand. The script's own records are
rewritten on each run, so a hand edit to a field it writes is lost: curate a
record by adding to it. Records of entries CAMERA no longer lists are
removed.

Nothing is written or removed unless the fetch is complete: the manifest
reports no failed method query, and ``methods/`` holds exactly the entries in
``test_methods_list.json``. Otherwise a method whose query failed would look
like one CAMERA had delisted.

A record keeps its id. The id is made from the name when the record is first
written, with "-camera-" and the entry's CAMERA id appended if another record
has that id already. Later runs find the record by its CAMERA ids and reuse
its id, whatever has since happened to the record it once collided with, and
whether or not CAMERA has renamed the method.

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

METHOD_QUERY = "getTestMethodByCamid"

# The methods run on an immortalised cell line: h-CLAT (THP-1), KeratinoSens
# and LuSens (HaCaT), STE (SIRC), IL-8 Luc (THP-G8), U-SENS (U937), GARDskin
# (SenzaCell), ER-STTA (hERa-HeLa-9903), H295R. NAMO types them by culture
# format, TwoDCellCulture, with cell_source IMMORTALIZED_CELL_LINE (namo#95).
# THP-1, THP-G8, U937 and SenzaCell grow in suspension, which TwoDCellCulture,
# defined as cells on a flat surface, does not quite describe; NAMO has no
# closer class (monarch-initiative/namo#138).
IMMORTALIZED = ["4", "5", "6", "14", "29", "30", "31", "66", "67"]

# The NAMO class of each CAMERA method, by CAMERA id, chosen from CAMERA's
# description of the method (testMethodTypeDetails) and its cell line. An id
# not listed here gets no type.
NAMO_CLASS = {
    # A synthetic peptide or amino acid derivative, no cells: DPRA, ADRA.
    **dict.fromkeys(["1", "2"], "PeptideReactivityAssay"),
    # Structural alerts and structure-activity relationships: the OECD QSAR
    # Toolbox, Derek Nexus.
    **dict.fromkeys(["7", "8"], "QSARModel"),
    # Reconstructed human epidermis or cornea-like epithelium: EpiSensA,
    # LabCyte CORNEA-MODEL, EpiOcular, SkinEthic HCE (liquids, solids),
    # KeraSkin, LabCyte EPI-MODEL24 (irritation, corrosion), EpiDerm, EpiSkin.
    **dict.fromkeys(
        ["3", "13", "15", "16", "21", "22", "23", "24", "27", "28"],
        "ThreeDCellCulture",
    ),
    # An immortalised cell line in conventional culture; see IMMORTALIZED.
    **dict.fromkeys(IMMORTALIZED, "TwoDCellCulture"),
    # Corrositex: a reconstituted collagen matrix, no cells.
    "26": "CellFreeSystem",
    # Microsomes carrying recombinant human aromatase, no cells.
    "65": "BiochemicalAssay",
    # No class: BCOP (12, excised bovine cornea) and the TER test (25,
    # excised rat skin) are ex vivo, and NAMO has none for that.
}

# Words too common in method names to suggest two records are the same NAM.
GENERIC_WORDS = {
    "a", "an", "and", "approach", "approaches", "assay", "defined", "for",
    "in", "method", "model", "of", "on", "or", "test", "the", "to", "v6",
    "eit", "sit", "sct", "eitl", "eits",
}  # fmt: skip

# The keys a record this script writes can have. A record with any other key
# has been curated, and the script leaves it alone.
RECORD_KEYS = {"model", "synonyms", "species", "limitations", "source_resources"}
LIMITATION_KEYS = {"description", "source_urls"}
MODEL_KEYS = {"id", "type", "name", "description", "cell_source"}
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
    return [clean(n) for n in names if n.strip()]


def name_key(name):
    """A name without case, spacing or punctuation: "QSARtb" and "QSAR TB" agree."""
    return re.sub(r"[^a-z0-9]", "", name.lower())


class Catalogue:
    """Every fetched CAMERA entry, by id and, for a method, by short name."""

    def __init__(self, methods):
        self.by_id = {m["camid"]: m for m in methods}
        self.by_short = {
            name_key(m["testMethodShortname"]): m
            for m in methods
            if m["testMethodType"] != DEFINED_APPROACH
        }

    def components(self, method, report):
        """A defined approach entry's parts, as (label, method entry or None).

        A part is matched by short name. One with no match is matched to a
        method CAMERA lists for the entry whose short name it starts with
        ("BCOP LLBO" to BCOP), and otherwise has no entry ("PCP").
        """
        listed = {
            str(d["id"]): self.by_id.get(str(d["id"]))
            for d in method.get("associatedTestMethodData") or []
        }
        found = []
        for part in parts(method["testMethodFullname"]):
            match = self.by_short.get(name_key(part))
            if match:
                found.append((clean(match["testMethodShortname"]), match))
                continue
            match = next(
                (
                    m
                    for m in listed.values()
                    if m
                    and name_key(part).startswith(name_key(m["testMethodShortname"]))
                ),
                None,
            )
            found.append((part, match))
        named = {m["camid"] for _, m in found if m}
        if not listed:
            report["components_from_the_name_only"].append(method["camid"])
        elif set(listed) != named:
            report["components_differ_from_camera_list"][method["camid"]] = {
                "in_the_name": sorted(named, key=int),
                "listed_by_camera": sorted(listed, key=int),
            }
        return found, [m for m in listed.values() if m]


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
    """The species across the given entries, in first-seen order.

    An entry's species is that of its cells. A cell-free entry, with no
    cells' species, takes that of its recombinant protein.
    """
    found = {}
    for method in methods:
        taxon, latin = method.get("cellNcbiTaxid"), method.get("cellSpeciesLatinName")
        if not taxon:
            taxon = method.get("transfectNcbiTaxid")
            latin = method.get("transfectSpeciesLatinName")
        if not taxon:
            continue
        taxon = "NCBITaxon:" + taxon.split(":")[-1]
        if taxon not in names:
            report["taxa_not_in_cache"].add(taxon)
        found[taxon] = names.get(taxon) or latin
    return [{"id": taxon, "name": name} for taxon, name in found.items()]


def build_record(methods, accessed_on, names, catalogue, report):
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
        # The entries' own species first, then those of the methods combined.
        linked, combined = [], []
        for method in methods:
            found, listed = catalogue.components(method, report)
            linked += [label for label, _ in found]
            combined += [m for _, m in found if m] + listed
        linked = union(linked)
    else:
        combined = []
        name = clean(first["testMethodFullname"])
        short = clean(first["testMethodShortname"])
        linked = union(e for m in methods for e in split(m["measuredEffect"]))

    model = {"id": None, "name": name}  # the caller sets the id
    namo_class = None if defined_approach else NAMO_CLASS.get(first["camid"])
    if namo_class:
        model = {"id": None, "type": namo_class, "name": name}
    overviews = union(clean(m["testMethodOverview"]) for m in methods)
    if len(overviews) == 1:
        model["description"] = overviews[0]
    if first["camid"] in IMMORTALIZED:
        model["cell_source"] = ["IMMORTALIZED_CELL_LINE"]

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
    # CAMERA's applicability domain, one limitation per distinct text.
    domains = {}
    for method in methods:
        text = clean(method.get("applicabilityDomain"))
        if text:
            domains.setdefault(text, []).append(PAGE.format(method["camid"]))
    record = {
        "model": model,
        "synonyms": [short] if short and short.lower() != name.lower() else [],
        "species": species(methods + combined, names, report),
        "limitations": [
            {"description": text, "source_urls": urls} for text, urls in domains.items()
        ],
        "source_resources": [{k: v for k, v in source.items() if v not in (None, [])}],
    }
    return {k: v for k, v in record.items() if v != []}


def is_generated(record):
    """Whether a record in namo_records/ is one this script writes, not a curated one.

    The script's limitations each link CAMERA pages and nothing else; one
    without a link, or with another page or a quote, was added by a person.
    """
    sources = record.get("source_resources") or []
    prefix = PAGE.format("")
    return (
        set(record) <= RECORD_KEYS
        and all(
            set(limitation) <= LIMITATION_KEYS
            and limitation.get("source_urls")
            and all(url.startswith(prefix) for url in limitation["source_urls"])
            for limitation in record.get("limitations") or []
        )
        and set(record.get("model") or {}) <= MODEL_KEYS
        and len(sources) == 1
        and sources[0].get("resource") == RESOURCE
        and set(sources[0]) <= SOURCE_KEYS
    )


def read_nams(nams_dir):
    """The records in namo_records/, split into this script's and curated ones, by path."""
    generated, curated = {}, {}
    for path in sorted(nams_dir.glob("*.yaml")):
        record = yaml.safe_load(path.read_text())
        (generated if is_generated(record) else curated)[path] = record
    return generated, curated


def curated_camids(curated):
    """The CAMERA ids that curated NAM records name, with the record's id."""
    camids = {}
    for path, record in curated.items():
        for source in record.get("source_resources", []):
            if source.get("resource") == RESOURCE:
                for camid in source.get("source_ids", []):
                    camids.setdefault(str(camid), path.stem)
    return camids


def fetch_problems(input_dir, manifest, methods):
    """Why the fetched files are not one whole fetch; empty when they are."""
    problems = []
    failed = [
        f["camid"]
        for f in manifest.get("failed_queries") or []
        if f.get("query") == METHOD_QUERY
    ]
    if failed:
        problems.append(f"the fetch failed for methods {', '.join(failed)}")
    reported, listed_n = (
        manifest.get("methods_reported"),
        manifest.get("methods_listed"),
    )
    if reported != listed_n:
        problems.append(f"CAMERA reported {reported} methods and listed {listed_n}")
    list_path = input_dir / "test_methods_list.json"
    if not list_path.exists():
        return [*problems, f"{list_path} is missing"]
    listed = {row["camid"] for row in json.loads(list_path.read_text())}
    have = {m["camid"] for m in methods}
    if not listed:
        problems.append("the list of methods is empty")
    if listed - have:
        missing = ", ".join(sorted(listed - have, key=int))
        problems.append(f"methods/ has no file for listed methods {missing}")
    if have - listed:
        extra = ", ".join(sorted(have - listed, key=int))
        problems.append(f"methods/ has files for methods not in the list: {extra}")
    return problems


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
        default=ROOT / "namo_records",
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

    manifest_path = args.input / "manifest.json"
    if not manifest_path.exists():
        print(f"error: {manifest_path} is missing; nothing written", file=sys.stderr)
        return 1
    manifest = json.loads(manifest_path.read_text())
    accessed_on = args.accessed_on or manifest["fetched_at"][:10]
    datetime.date.fromisoformat(accessed_on)

    methods = [
        json.loads(path.read_text())
        for path in sorted((args.input / "methods").glob("*.json"))
    ]
    methods.sort(key=lambda m: int(m["camid"]))

    problems = fetch_problems(args.input, manifest, methods)
    if problems:
        print(
            "error: the fetch is incomplete, so nothing is written or removed; "
            "run scripts/fetch_camera.py again",
            file=sys.stderr,
        )
        for problem in problems:
            print(f"  {problem}", file=sys.stderr)
        return 1

    args.output.mkdir(parents=True, exist_ok=True)
    generated, curated = read_nams(args.output)

    # An entry a curated record names gets no record, and neither do the
    # other entries of its defined approach rule.
    named = curated_camids(curated)
    key_of = {m["camid"]: group_key(m) for m in methods}
    curated_groups = {}
    for camid, stem in named.items():
        if camid in key_of:
            curated_groups.setdefault(key_of[camid], stem)
    groups, unnamed = {}, {}
    for method in methods:
        key = key_of[method["camid"]]
        if key not in curated_groups:
            groups.setdefault(key, []).append(method)
        elif method["camid"] not in named:
            unnamed.setdefault(curated_groups[key], []).append(method["camid"])

    report = {
        "taxa_not_in_cache": set(),
        "components_from_the_name_only": [],
        "components_differ_from_camera_list": {},
    }
    names = taxon_names(ROOT)
    catalogue = Catalogue(methods)
    records = [
        build_record(g, accessed_on, names, catalogue, report) for g in groups.values()
    ]

    # A record already written keeps its id: it is found by its CAMERA ids.
    # A new record's id comes from its name; if that id is taken, "camera"
    # and the record's first CAMERA id are appended.
    existing = {}
    for path, record in generated.items():
        for camid in record["source_resources"][0].get("source_ids", []):
            existing.setdefault(str(camid), path.stem)
    taken = {path.stem for path in curated}
    new_records = []
    for record in records:
        camids = record["source_resources"][0]["source_ids"]
        kept = next((existing[c] for c in camids if c in existing), None)
        if kept and kept not in taken:
            taken.add(kept)
            record["model"]["id"] = kept
        else:
            new_records.append(record)
    for record in new_records:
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
        "entries_to_add_to_a_curated_record": unnamed,
        "records": len(records),
        "new": len([p for p in written if p not in generated]),
        "removed": len(removed),
        "dry_run": args.dry_run,
        "entries_merged_into_one_record": merged,
        "without_type": [r["model"]["id"] for r in records if "type" not in r["model"]],
        "without_description": [
            r["model"]["id"] for r in records if "description" not in r["model"]
        ],
        "taxa_not_in_cache": sorted(report["taxa_not_in_cache"]),
        "components_from_the_name_only": report["components_from_the_name_only"],
        "components_differ_from_camera_list": report[
            "components_differ_from_camera_list"
        ],
        "possible_overlaps": possible_overlaps(records, curated),
    }
    print(json.dumps(summary, indent=1), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
