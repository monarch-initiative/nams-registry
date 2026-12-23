"""Render each committed OECD Test Guideline index as a cached reference.

    just oecd-tg-rebuild            # every guideline in the manifest
    just oecd-tg-rebuild 442D       # one guideline
    just oecd-tg-list               # what can be quoted

The guideline's DOI resolves but caches with no text: the OECD iLibrary landing page
has no abstract, and the content is in a PDF behind it. So a quote from a guideline has
nothing to be checked against. This writes that text, from the committed paragraph
index, to references_cache/OECDTG_<number>.md, where the reference validator and
`just check-snippets` find it as `OECDTG:<number>`.

Nothing is fetched. The PDF is pinned by sha256 in data/oecd_tg/MANIFEST.yaml and not
committed; the index `scripts/extract_oecd_tg.py` built from it is. So a rebuild works
offline, and changes nothing unless the index or the manifest did.

The file holds the paragraphs the index holds: the General Introduction, and each
appendix's Initial Considerations and Principle of the Test. PROCEDURE, DATA AND
REPORTING and the annexes are out of scope, so a method's licence terms, cell-line
supplier and calculations cannot be quoted. Widening that means re-running the
extractor with a wider section list, not editing this script.

A paragraph is keyed <number>/<division>/<n>, e.g. 442D/IA/8, because the guideline
restarts paragraph numbering in every appendix. Its text is on one line, so any
sentence of it is a substring of the file.

Ported from DisMech's `structured_sources/oecd_tg.py` (monarch-initiative/dismech#21738).
The output matched DisMech's cache of TG 442D byte for byte when ported. It now differs
in four characters: the "≥" that DisMech's index holds as an unreadable symbol.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections.abc import Iterable, Iterator
from dataclasses import dataclass, field
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parent.parent
MANIFEST = REPO / "data/oecd_tg/MANIFEST.yaml"
CACHE_DIR = REPO / "references_cache"

PREFIX = "OECDTG"

# "OECD TG 442D" -> "442D", the number a curator cites and the paragraph keys use.
ID_FROM_MANIFEST = re.compile(r"^OECD\s+TG\s+(?P<number>\S+)$", re.IGNORECASE)


@dataclass
class Paragraph:
    """One in-scope paragraph of a guideline."""

    citation_key: str
    division: str
    text: str
    section: str = ""
    subheading: str = ""
    pdf_pages: tuple[int, ...] = ()

    @property
    def page_range(self) -> str:
        """The PDF page or page span this paragraph was read from."""
        if not self.pdf_pages:
            return ""
        first, last = self.pdf_pages[0], self.pdf_pages[-1]
        return str(first) if first == last else f"{first}-{last}"


@dataclass
class Guideline:
    """One guideline: its manifest metadata and its indexed paragraphs."""

    number: str
    title: str
    citation: str
    doi: str
    adopted: str
    sha256: str
    pages: int | None
    section: str
    paragraphs: list[Paragraph] = field(default_factory=list)
    division_titles: dict[str, str] = field(default_factory=dict)
    methods: list[dict] = field(default_factory=list)

    @property
    def reference_id(self) -> str:
        return f"{PREFIX}:{self.number}"

    @property
    def cache_name(self) -> str:
        return f"{PREFIX}_{self.number}.md"

    @property
    def divisions(self) -> list[str]:
        """Divisions in the order the index lists their paragraphs."""
        return list(dict.fromkeys(p.division for p in self.paragraphs))


def load_guidelines(manifest_path: Path = MANIFEST) -> dict[str, Guideline]:
    """Every guideline in the manifest, by reference id."""
    manifest = yaml.safe_load(manifest_path.read_text(encoding="utf-8")) or {}
    entries = manifest.get("guidelines") or []
    if not entries:
        raise ValueError(f"no `guidelines:` list in {manifest_path}")
    guidelines = [read_guideline(entry, manifest_path.parent) for entry in entries]
    return {g.reference_id: g for g in guidelines}


def read_guideline(entry: dict, data_dir: Path) -> Guideline:
    """One manifest entry, with the paragraphs of the index it names."""
    raw_id = str(entry.get("id", "")).strip()
    match = ID_FROM_MANIFEST.match(raw_id)
    if match is None:
        raise ValueError(
            f'manifest guideline id {raw_id!r} is not of the form "OECD TG <number>"'
        )
    number = match.group("number").upper()

    if not entry.get("index"):
        raise ValueError(f"{raw_id} has no `index:` naming its paragraph index")
    index_path = data_dir / str(entry["index"])
    if not index_path.exists():
        raise FileNotFoundError(
            f"{raw_id}: paragraph index {index_path} is missing. Rebuild it with "
            f"`just extract-oecd-tg {number} <pdf>`, from the PDF the manifest pins."
        )
    index = json.loads(index_path.read_text(encoding="utf-8"))

    # The index records which bytes it was read from. If the manifest pins others,
    # the file would state a checksum its text did not come from.
    sha256 = str(entry.get("sha256", ""))
    indexed = str((index.get("source") or {}).get("sha256", ""))
    if sha256 != indexed:
        raise ValueError(
            f"{raw_id}: the manifest pins sha256 {sha256 or '(none)'}, but "
            f"{index_path.name} was extracted from {indexed or '(none)'}"
        )

    paragraphs: list[Paragraph] = []
    division_titles: dict[str, str] = {}
    for p in index.get("paragraphs", []):
        key = str(p["citation_key"])
        parts = key.split("/")
        if len(parts) != 3 or parts[0] != number:
            raise ValueError(
                f"{raw_id}: citation key {key!r} is not {number}/<division>/<paragraph>"
            )
        if key in {p.citation_key for p in paragraphs}:
            raise ValueError(f"{raw_id}: two paragraphs are both {key}")
        division = parts[1]
        paragraphs.append(
            Paragraph(
                citation_key=key,
                division=division,
                text=str(p["text"]),
                section=title_case_section(str(p.get("section") or "")),
                subheading=str(p.get("subheading") or ""),
                pdf_pages=tuple(p.get("pdf_pages") or ()),
            )
        )
        division_titles.setdefault(
            division,
            division_title(
                division_id=str(p.get("division_id") or ""),
                appendix=p.get("appendix"),
            ),
        )
    if not paragraphs:
        raise ValueError(f"{raw_id}: paragraph index {index_path} holds no paragraphs")

    return Guideline(
        number=number,
        title=collapse(str(entry.get("title", raw_id))),
        citation=collapse(str(entry.get("citation", ""))),
        doi=str(entry.get("doi", "")),
        adopted=str(entry.get("adopted", "")),
        sha256=sha256,
        pages=entry.get("pages"),
        section=str(entry.get("section", "")),
        paragraphs=paragraphs,
        division_titles=division_titles,
        methods=list(entry.get("methods") or []),
    )


def render(rec: Guideline) -> str:
    """The whole cache file, frontmatter and body."""
    frontmatter = {
        "reference_id": rec.reference_id,
        "title": rec.title[:240],
        "database": "OECD Guidelines for the Testing of Chemicals",
        "source_snapshot": rec.adopted,
        "source_sha256": rec.sha256,
        "doi": rec.doi,
        "content_type": "structured_record",
    }
    lines = ["---"]
    # A JSON string is a double-quoted YAML scalar.
    lines += [
        f"{key}: {json.dumps(value, ensure_ascii=False)}"
        for key, value in frontmatter.items()
        if value
    ]
    lines += ["---", "", *render_body(rec)]
    return "\n".join(lines) + "\n"


def render_body(rec: Guideline) -> Iterator[str]:
    yield f"# {rec.reference_id}  {rec.title}"
    yield ""
    yield (
        f"OECD Test Guideline {rec.number}"
        + (f", adopted {rec.adopted}" if rec.adopted else "")
        + ". The paragraphs below are reproduced from the guideline."
    )
    yield ""
    yield (
        "**Scope of this record.** Only the General Introduction and each "
        "appendix's Initial Considerations and Principle of the Test are "
        "included. The PROCEDURE and DATA AND REPORTING sections and the "
        "annexes are not, so a method's procedural detail, its cell-line or "
        "tissue supplier, and its licence terms cannot be quoted from here."
    )
    yield ""

    if rec.methods:
        yield "## Test methods"
        yield ""
        yield from md_table(
            ["Appendix", "Test method"],
            [(m.get("appendix", "-"), m.get("name", "-")) for m in rec.methods],
        )
        yield ""

    yield "## Divisions"
    yield ""
    yield (
        "The guideline restarts paragraph numbering in every appendix, so a "
        "paragraph is keyed by division as well as by number."
    )
    yield ""
    yield from md_table(
        ["Key", "Division", "Paragraphs"],
        [
            (
                f"{rec.number}/{division}",
                rec.division_titles.get(division, division),
                sum(1 for p in rec.paragraphs if p.division == division),
            )
            for division in rec.divisions
        ],
    )
    yield ""

    yield "## Paragraphs"
    yield ""
    for para in rec.paragraphs:
        yield f"### {para.citation_key}"
        yield ""
        # Where the paragraph sits, so a reader can tell an Initial
        # Considerations statement from a Principle of the Test one without
        # going back to the PDF, and can find it there if they want to.
        locators = [rec.division_titles.get(para.division, para.division)]
        if para.section:
            locators.append(para.section)
        if para.subheading:
            locators.append(para.subheading)
        if para.page_range:
            locators.append(f"PDF p. {para.page_range}")
        yield "*" + " · ".join(locators) + "*"
        yield ""
        yield para.text
        yield ""

    yield "## Source"
    yield ""
    if rec.citation:
        yield rec.citation
    yield ""
    details = []
    if rec.doi:
        details.append(f"DOI: https://doi.org/{rec.doi}")
    if rec.section:
        details.append(rec.section)
    if rec.pages:
        details.append(f"{rec.pages} pages")
    if rec.sha256:
        details.append(f"PDF sha256: `{rec.sha256}`")
    for line in details:
        yield f"- {line}"
    yield ""
    yield (
        "The DOI resolves to whichever edition is current, which is not "
        "necessarily the edition quoted here; the sha256 above is the durable "
        "identifier for the pinned PDF. The text was extracted by "
        "`scripts/extract_oecd_tg.py` and is committed under `data/oecd_tg/`, "
        "so this record is reproducible offline and byte-identical on "
        "re-extraction."
    )
    yield ""
    yield (
        "License: OECD Guidelines for the Testing of Chemicals are published "
        "under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). "
        "Quoted guideline text is attributed to the OECD; see NOTICE."
    )


def collapse(text: str) -> str:
    """Collapse the whitespace a folded YAML scalar introduces."""
    return re.sub(r"\s+", " ", text).strip()


def division_title(*, division_id: str, appendix: object) -> str:
    """A readable name for a division.

    The index records an appendix letter (``IA``) and a slug
    (``appendix-ia``, ``general-introduction``). The letter is authoritative
    where present; otherwise the slug title-cases cleanly, since the only
    non-appendix division is the General Introduction.
    """
    if appendix:
        return f"Appendix {appendix}"
    if division_id:
        return division_id.replace("-", " ").title()
    return ""


def title_case_section(section: str) -> str:
    """Render an all-caps section heading as running text.

    The guideline prints section headings in capitals ("INITIAL
    CONSIDERATIONS, APPLICABILITY AND LIMITATIONS"), which reads as shouting in
    a locator line. Only the all-caps case is touched, so a heading that is
    already mixed case is left exactly as the guideline set it.
    """
    if not section or section != section.upper():
        return section
    titled = section.title()
    # `.title()` capitalises after every non-letter, so "AND" -> "And" is
    # wanted but a hyphenated or possessive word would come back wrong. Only
    # the small joining words need lowering back down.
    for word in (" And ", " Or ", " Of ", " The ", " To ", " For "):
        titled = titled.replace(word, word.lower())
    return titled


def normalize_identifier(identifier: str) -> str:
    """Accept the spellings a curator might pass.

    ``OECDTG:442D``, ``oecdtg:442d`` and a bare ``442D`` all name one record.
    The guideline number is upper-cased because the suffix letter is part of it
    (``442D`` is a different guideline from ``442C``), and lower case would make
    two spellings of one identifier.
    """
    raw = identifier.strip()
    if ":" in raw:
        prefix, _, local = raw.partition(":")
        if prefix.upper() != PREFIX:
            raise ValueError(
                f"{identifier!r} is not an {PREFIX}: identifier (prefix {prefix!r})"
            )
        raw = local
    return f"{PREFIX}:{raw.strip().upper()}"


def md_table(headers: list[str], rows: Iterable[tuple]) -> Iterator[str]:
    """Render a markdown table whose rows are stable quotable substrings."""
    yield "| " + " | ".join(headers) + " |"
    yield "| " + " | ".join("---" for _ in headers) + " |"
    for row in rows:
        yield "| " + " | ".join(str(cell) for cell in row) + " |"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "guidelines",
        nargs="*",
        help="guidelines to render, e.g. 442D (default: every one in the manifest)",
    )
    parser.add_argument(
        "--list", action="store_true", help="list what can be quoted; write nothing"
    )
    parser.add_argument("--manifest", type=Path, default=MANIFEST)
    parser.add_argument("--output", type=Path, default=CACHE_DIR)
    args = parser.parse_args(argv)

    try:
        known = load_guidelines(args.manifest)
        wanted = [normalize_identifier(g) for g in args.guidelines] or sorted(known)
        missing = [g for g in wanted if g not in known]
        if missing:
            raise ValueError(
                f"{', '.join(missing)} not in {args.manifest}; have: "
                f"{', '.join(sorted(known))}"
            )
    except (ValueError, FileNotFoundError) as error:
        sys.exit(str(error))

    for reference_id in wanted:
        rec = known[reference_id]
        if args.list:
            print(f"{reference_id}\t{len(rec.paragraphs)} paragraphs\t{rec.title}")
            continue
        path = args.output / rec.cache_name
        path.write_text(render(rec), encoding="utf-8")
        print(f"wrote {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
