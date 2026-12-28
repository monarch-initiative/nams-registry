#!/usr/bin/env python3
# /// script
# requires-python = ">=3.13"
# dependencies = ["ijson", "pyyaml"]
# ///
"""Add a BimmoH source to each NAM record whose papers BimmoH indexes.

BimmoH (resources/bimmoh.yaml) indexes PubMed articles, each tagged with
the kinds of model it uses, not models: it has no record per NAM, so it
cannot supply NAM records of its own. What it can say is that a paper a
NAM record was taken from is in BimmoH, and how BimmoH tagged it. This
script reads the dataset that scripts/fetch_bimmoh.py downloads and, for
each record in namo_records/ whose papers BimmoH holds, writes a ``bimmoh`` entry
in the record's source_resources:

- source_urls: the BimmoH page of each paper, https://bimmoh.eu/detail/<PMID>;
- source_ids: the papers' PMIDs, BimmoH's ids for its articles;
- method_type: BimmoH's model categories for the papers (In vitro, In
  silico, In chemico), when it gives any;
- cell_lines: the cell lines BimmoH tagged the papers with, as it names
  them. They are text-mined and not checked against the papers.

A record's papers are those in its model's references and in its
scientific-literature source_urls. A paper cited only for an application or
a limitation is not one of them.

The script owns only the bimmoh entries it writes, those whose source_urls
are all BimmoH article pages. It rewrites them on each run, and removes them
from records whose papers BimmoH no longer holds. Any other bimmoh entry,
such as one naming BimmoH as where a mined paper was found, is left alone,
and the record gets no second entry. Only the source_resources block of a
record is rewritten; the rest of the file is untouched, apart from
last_modified_date, which is set to the access date when the record has one.

    uv run scripts/fetch_bimmoh.py
    uv run scripts/write_bimmoh.py
    uv run scripts/write_bimmoh.py --dry-run
"""

import argparse
import json
import re
import sys
import zipfile
from pathlib import Path

import ijson
import yaml

ROOT = Path(__file__).resolve().parent.parent
RESOURCE = "bimmoh"
PAGE = "https://bimmoh.eu/detail/{}"
PAGE_PREFIX = "https://bimmoh.eu/detail/"
DOI = re.compile(r"^(?:doi:|https?://(?:dx\.)?doi\.org/)(10\..+)$", re.IGNORECASE)
PMID = re.compile(
    r"^(?:pmid:|https?://pubmed\.ncbi\.nlm\.nih\.gov/)(\d+)/?$", re.IGNORECASE
)
# A top-level key; a list item at column 0 (``- resource: ...``) is not one.
TOP_LEVEL = re.compile(r"^[A-Za-z_][\w-]*:")


def paper_key(value):
    """('doi', ...) or ('pmid', ...) for a reference id or URL, else None."""
    value = str(value).strip()
    if match := DOI.match(value):
        return ("doi", match.group(1).lower().rstrip("."))
    if match := PMID.match(value):
        return ("pmid", match.group(1))
    return None


def record_papers(record):
    """The papers a NAM record was taken from."""
    papers = set()
    for reference in (record.get("model") or {}).get("references") or []:
        key = paper_key(
            reference.get("id", "") if isinstance(reference, dict) else reference
        )
        if key:
            papers.add(key)
    for source in record.get("source_resources") or []:
        if source.get("resource") == "scientific-literature":
            for url in source.get("source_urls") or []:
                if key := paper_key(url):
                    papers.add(key)
    return papers


def owned(entry):
    urls = entry.get("source_urls") or []
    return (
        entry.get("resource") == RESOURCE
        and urls
        and all(u.startswith(PAGE_PREFIX) for u in urls)
    )


def scan_dataset(path, wanted):
    """BimmoH's articles whose DOI or PMID is in wanted, keyed the same way."""
    found = {}
    with zipfile.ZipFile(path) as archive:
        names = [n for n in archive.namelist() if n.endswith(".json")]
        if len(names) != 1:
            sys.exit(f"{path}: expected one JSON file, found {names}")
        with archive.open(names[0]) as f:
            for pmid, article in ijson.kvitems(f, "", use_float=True):
                doi = (article.get("doi") or "").strip().lower()
                for key in (("pmid", str(pmid)), ("doi", doi)):
                    if key in wanted:
                        found[key] = article
    return found


def bimmoh_entry(articles, accessed_on):
    articles = sorted(articles, key=lambda a: int(a["pmid"]))
    entry = {
        "resource": RESOURCE,
        "source_urls": [PAGE.format(a["pmid"]) for a in articles],
        "accessed_on": accessed_on,
        "source_ids": [a["pmid"] for a in articles],
    }
    categories = sorted({c for a in articles for c in a.get("model_cats") or []})
    if categories:
        entry["method_type"] = "; ".join(categories)
    cell_lines = sorted(
        {c for a in articles for c in a.get("cell_line_type") or []}, key=str.lower
    )
    if cell_lines:
        entry["cell_lines"] = cell_lines
    return entry


def split_entries(block):
    """Split the lines of a source_resources list into one chunk per entry."""
    entries = []
    for line in block:
        if line.startswith("- ") or not entries:
            entries.append([])
        entries[-1].append(line)
    return entries


def rewrite(path, text, entry, accessed_on):
    """The record's text with its owned bimmoh entry replaced by entry (or removed when None)."""
    lines = text.splitlines(keepends=True)
    start = next(
        i for i, line in enumerate(lines) if line.startswith("source_resources:")
    )
    end = next(
        (i for i in range(start + 1, len(lines)) if TOP_LEVEL.match(lines[i])),
        len(lines),
    )
    kept = []
    for chunk in split_entries(lines[start + 1 : end]):
        parsed = yaml.safe_load("".join(chunk))
        if not (isinstance(parsed, list) and parsed and owned(parsed[0])):
            kept.extend(chunk)
    if entry:
        dumped = yaml.safe_dump(
            [entry], sort_keys=False, allow_unicode=True, width=1000
        )
        kept.append(dumped)
    new = "".join(lines[: start + 1] + kept + lines[end:])
    if new != text:
        new = re.sub(
            r"^last_modified_date: .*$",
            f"last_modified_date: '{accessed_on}'",
            new,
            flags=re.MULTILINE,
        )
    return new


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--fetch", type=Path, default=ROOT / "tmp" / "bimmoh")
    parser.add_argument(
        "--accessed-on", help="default: the fetch date in manifest.json"
    )
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    manifest_path = args.fetch / "manifest.json"
    if not manifest_path.exists():
        sys.exit(f"No {manifest_path}; run scripts/fetch_bimmoh.py first")
    manifest = json.loads(manifest_path.read_text())
    dataset = manifest["records"].get("dataset")
    if not dataset or len(dataset["files"]) != 1:
        sys.exit(
            "The fetch has no dataset file; run scripts/fetch_bimmoh.py without --only"
        )
    dataset_path = args.fetch / dataset["files"][0]["path"]
    accessed_on = args.accessed_on or manifest["fetched_on"]

    records = {}
    for path in sorted((ROOT / "namo_records").glob("*.yaml")):
        text = path.read_text()
        record = yaml.safe_load(text)
        records[path] = (text, record, record_papers(record))
    wanted = set().union(*(papers for _, _, papers in records.values()))
    found = scan_dataset(dataset_path, wanted)

    written, removed, left_alone = [], [], []
    for path, (text, record, papers) in records.items():
        articles = {found[key]["pmid"]: found[key] for key in papers if key in found}
        entries = [
            s
            for s in record.get("source_resources") or []
            if s.get("resource") == RESOURCE
        ]
        if any(not owned(s) for s in entries):
            if articles:
                left_alone.append(path.name)
            continue
        entry = bimmoh_entry(articles.values(), accessed_on) if articles else None
        if not entry and not entries:
            continue
        new = rewrite(path, text, entry, accessed_on)
        if new != text:
            (written if entry else removed).append(path.name)
            if not args.dry_run:
                path.write_text(new)

    print(
        f"{len(found)} of {len(wanted)} papers cited by {len(records)} records are in BimmoH "
        f"(dataset {dataset['version']}, {dataset['files'][0]['path']})"
    )
    verb = "would be" if args.dry_run else "were"
    print(f"{len(written)} records {verb} given or updated a bimmoh source")
    if removed:
        print(
            f"{len(removed)} records {verb} cleared of a bimmoh source: "
            + ", ".join(removed)
        )
    if left_alone:
        print(
            f"{len(left_alone)} records have a curated bimmoh source, left alone: "
            + ", ".join(left_alone)
        )


if __name__ == "__main__":
    main()
