#!/usr/bin/env python3
# /// script
# requires-python = ">=3.13"
# dependencies = ["ijson", "pyyaml"]
# ///
"""List BimmoH papers to mine for NAM records, in the order to pick them.

BimmoH (resources/bimmoh.yaml) tags each of its articles with the kinds of
model it uses. Most tags ("cell line", "culture", "tissue") are too broad to
point at a system a NAM record could describe. This script keeps the
articles with at least one tag that names a kind of system specific enough
to have a record, the tags in SPECIFIC_TAGS, and writes them to a TSV, one
row per paper, for the BimmoH papers project
(projects/BIMMOH_PAPERS.md) to pick from.

Left out: retracted papers, and papers a NAM record in namo_records/ already cites
in its model's references or its scientific-literature source_urls (those
get their BimmoH source from scripts/write_bimmoh.py).

Order: open-access papers first, whose full text can be cached as evidence;
then research articles before reviews; then papers with a tag other than
organoid before organoid-only ones, since the registry already holds many
organoid records; then the newest first. The order is a picking order, not
a screen: a paper low in the list is not ruled out.

The tags are text-mined from the title and abstract, and are not checked:
a paper tagged organ-on-a-chip may only mention one.

    uv run scripts/fetch_bimmoh.py
    uv run scripts/bimmoh_candidates.py
    uv run scripts/bimmoh_candidates.py --tag assembloid --tag blastoid --out tmp/bimmoh/few.tsv
"""

import argparse
import csv
import json
import sys
import zipfile
from pathlib import Path

import ijson
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from write_bimmoh import PAGE, record_papers  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent

# BimmoH model tags that name a kind of system, with the spellings BimmoH
# uses for each. Broad tags such as "spheroid", "3d culture" and "QSAR" are
# left out for now: they are on thousands of papers and mostly describe how
# a study was done rather than a system it built.
SPECIFIC_TAGS = [
    "organ-on-a-chip",
    "organ-on-chip",
    "human-on-a-chip",
    "microphysiological system",
    "microphysiological model",
    "microfluidic chip",
    "assembloid",
    "blastoid",
    "gastruloid",
    "3d bioprint",
    "bioprinted tissue",
    "air-liquid interface culture",
    "air-liquid interface cell culture",
    "physiologically based pharmacokinetic",
    "pbpk",
    "Quantitative systems pharmacology",
    "digital twin",
    "virtual patient",
    "agent-based model",
    "organoid",
]

COLUMNS = [
    "pmid",
    "doi",
    "year",
    "title",
    "journal",
    "open_access",
    "review",
    "specific_tags",
    "model_categories",
    "cell_lines",
    "has_animals",
    "bimmoh_url",
]


def cited_papers():
    papers = set()
    for path in (ROOT / "namo_records").glob("*.yaml"):
        papers |= record_papers(yaml.safe_load(path.read_text()))
    return papers


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--fetch", type=Path, default=ROOT / "tmp" / "bimmoh")
    parser.add_argument("--out", type=Path, help="default: <fetch>/candidates.tsv")
    parser.add_argument(
        "--tag",
        action="append",
        help="keep only papers with these tags (default: SPECIFIC_TAGS)",
    )
    args = parser.parse_args()

    manifest = json.loads((args.fetch / "manifest.json").read_text())
    dataset = manifest["records"]["dataset"]
    tags = set(args.tag or SPECIFIC_TAGS)
    unknown = tags - set(SPECIFIC_TAGS)
    if unknown:
        print(
            f"Not among SPECIFIC_TAGS, used as given: {sorted(unknown)}",
            file=sys.stderr,
        )
    cited = cited_papers()

    rows = []
    with zipfile.ZipFile(args.fetch / dataset["files"][0]["path"]) as archive:
        with archive.open(archive.namelist()[0]) as f:
            for pmid, article in ijson.kvitems(f, ""):
                found = sorted(set(article.get("model") or []) & tags, key=str.lower)
                types = article.get("article_type") or []
                if not found or "Retracted Publication" in types:
                    continue
                doi = (article.get("doi") or "").strip()
                if ("pmid", str(pmid)) in cited or ("doi", doi.lower()) in cited:
                    continue
                rows.append(
                    {
                        "pmid": pmid,
                        "doi": doi,
                        "year": article.get("year") or "",
                        "title": " ".join((article.get("title") or "").split()),
                        "journal": article.get("journal") or "",
                        "open_access": article.get("open_access") or "",
                        "review": "yes" if "Review" in types else "no",
                        "specific_tags": "; ".join(found),
                        "model_categories": "; ".join(article.get("model_cats") or []),
                        "cell_lines": "; ".join(article.get("cell_line_type") or []),
                        "has_animals": article.get("has_animals") or "",
                        "bimmoh_url": PAGE.format(pmid),
                    }
                )

    def order(row):
        organoid_only = row["specific_tags"] == "organoid"
        year = int(row["year"]) if row["year"].isdigit() else 0
        return (
            row["open_access"] != "yes",
            row["review"] == "yes",
            organoid_only,
            -year,
            int(row["pmid"]),
        )

    rows.sort(key=order)
    out = args.out or args.fetch / "candidates.tsv"
    with open(out, "w", newline="") as f:
        writer = csv.DictWriter(
            f, fieldnames=COLUMNS, delimiter="\t", lineterminator="\n"
        )
        writer.writeheader()
        writer.writerows(rows)
    print(
        f"{len(rows)} candidate papers (dataset {dataset['version']}) written to {out}"
    )


if __name__ == "__main__":
    main()
