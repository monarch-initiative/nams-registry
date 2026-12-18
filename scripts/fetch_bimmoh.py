#!/usr/bin/env python3
"""Download BimmoH's published dataset and vocabulary workbook.

BimmoH (Biomedical Models Hub, https://bimmoh.eu/) is the European
Commission JRC's database of PubMed articles that use human-biology-based
models. It has no public API: its FAQ points to the full dataset, which the
JRC Data Catalogue (dataset ba511666-1c31-4ac0-a4a4-97567e480aba) links to
two records on the EC research data repository, an InvenioRDM instance:

- the dataset, a zip of JSON;
- the "vocabularies", EURL ECVAM's workbook of manually reviewed articles in
  ten biomedical areas, with the legend of the fields BimmoH tags.

The record of each is pinned under ``[tool.nams-registry.bimmoh]`` in
pyproject.toml. The script reads each pinned record from the repository's
API, says when a newer version has been published, and downloads its files
into ``<out>/files/``, checking each against the checksum the repository
gives. A file already there with the right checksum is not downloaded
again, and a partial one is resumed. ``record_<id>.json`` keeps each
record's metadata, and ``manifest.json`` what was fetched and when.

The website's own backend (https://bimmoh.eu/prod/api/) is undocumented and
is not used.

    uv run python scripts/fetch_bimmoh.py
    uv run python scripts/fetch_bimmoh.py --out tmp/bimmoh --only vocabularies
"""

import argparse
import datetime
import hashlib
import json
import sys
import time
import tomllib
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://research-data.ec.europa.eu/api/records/"
USER_AGENT = "nams-registry (https://github.com/monarch-initiative/nams-registry)"
RECORDS = ("dataset", "vocabularies")
CHUNK = 1 << 20


def pinned_records():
    with open(ROOT / "pyproject.toml", "rb") as f:
        config = tomllib.load(f)
    section = config.get("tool", {}).get("nams-registry", {}).get("bimmoh", {})
    pins = {name: section.get(f"{name}_record") for name in RECORDS}
    missing = [name for name, pin in pins.items() if not pin]
    if missing:
        sys.exit(
            "Set "
            + ", ".join(f"{name}_record" for name in missing)
            + " under [tool.nams-registry.bimmoh] in pyproject.toml"
        )
    return pins


def get_json(url, retries=3, pause=2.0):
    for attempt in range(retries):
        try:
            request = urllib.request.Request(
                url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"}
            )
            with urllib.request.urlopen(request, timeout=60) as response:
                return json.load(response)
        except (urllib.error.URLError, TimeoutError) as error:
            if attempt == retries - 1:
                raise
            print(f"  retrying {url}: {error}", file=sys.stderr)
            time.sleep(pause * (attempt + 1))


def checksum_matches(path, checksum):
    """Compare a file with an InvenioRDM checksum such as ``md5:<hex>``."""
    algorithm, _, expected = checksum.partition(":")
    digest = hashlib.new(algorithm)
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(CHUNK), b""):
            digest.update(block)
    return digest.hexdigest() == expected


def download(url, path, size, retries=5):
    """Download url to path, resuming from whatever part of it is there."""
    for attempt in range(retries):
        have = path.stat().st_size if path.exists() else 0
        if have == size:
            return
        if have > size:
            path.unlink()
            have = 0
        headers = {"User-Agent": USER_AGENT}
        if have:
            headers["Range"] = f"bytes={have}-"
        try:
            request = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(request, timeout=120) as response:
                # A server that ignores Range sends the whole file again.
                mode = "ab" if have and response.status == 206 else "wb"
                with open(path, mode) as f:
                    for block in iter(lambda: response.read(CHUNK), b""):
                        f.write(block)
        except (urllib.error.URLError, TimeoutError, ConnectionError) as error:
            if attempt == retries - 1:
                raise
            print(f"  resuming {path.name} after: {error}", file=sys.stderr)
            time.sleep(5 * (attempt + 1))


def fetch_record(name, record_id, out):
    record = get_json(API + record_id)
    (out / f"record_{record_id}.json").write_text(json.dumps(record, indent=2) + "\n")
    metadata = record.get("metadata", {})
    entry = {
        "record": record_id,
        "url": record.get("links", {}).get("self_html"),
        "title": metadata.get("title"),
        "version": metadata.get("version"),
        "publication_date": metadata.get("publication_date"),
        "rights": [
            r.get("id") or r.get("title", {}).get("en")
            for r in metadata.get("rights", [])
        ],
        "files": [],
    }
    print(f"{name}: {entry['title']} {entry['version']} ({record_id})")

    if not record.get("versions", {}).get("is_latest", True):
        latest = get_json(API + record_id + "/versions/latest")
        entry["latest_record"] = latest.get("id")
        entry["latest_version"] = latest.get("metadata", {}).get("version")
        print(
            f"  a newer version is published: {entry['latest_version']} "
            f"({entry['latest_record']}); the pin in pyproject.toml is unchanged"
        )

    files_dir = out / "files"
    files_dir.mkdir(parents=True, exist_ok=True)
    for key, info in sorted(record.get("files", {}).get("entries", {}).items()):
        path = files_dir / key
        size, checksum = info["size"], info["checksum"]
        if (
            path.exists()
            and path.stat().st_size == size
            and checksum_matches(path, checksum)
        ):
            print(f"  {key}: already downloaded")
        else:
            print(f"  {key}: downloading {size / 1e6:.0f} MB")
            download(info["links"]["content"], path, size)
            if not checksum_matches(path, checksum):
                path.unlink()
                sys.exit(
                    f"{key}: checksum does not match {checksum}; the file was removed"
                )
        entry["files"].append(
            {
                "key": key,
                "size": size,
                "checksum": checksum,
                "path": str(path.relative_to(out)),
            }
        )
    return entry


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--out", type=Path, default=ROOT / "tmp" / "bimmoh")
    parser.add_argument("--only", choices=RECORDS, action="append")
    args = parser.parse_args()

    args.out.mkdir(parents=True, exist_ok=True)
    pins = pinned_records()
    manifest = {"fetched_on": datetime.date.today().isoformat(), "records": {}}
    for name in args.only or RECORDS:
        manifest["records"][name] = fetch_record(name, pins[name], args.out)
    (args.out / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")


if __name__ == "__main__":
    main()
