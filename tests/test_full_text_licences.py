"""Full text in references_cache/ is committed only under an open licence.

A reference's full text is redistributed by committing it, so the cache entry
has to say what licence allows that. The `epmc` provider records the licence
Europe PMC gives (see .linkml-reference-validator.yaml); an entry with none
fails here. A PMC author manuscript is free to read but carries no open
licence, and is cached as its abstract only.

An entry that fails is either refetched under the configured providers, which
keeps a non-open article abstract_only, or given the `license` Europe PMC
shows for it. A full text kept under any other terms -- a licence that limits
reuse, such as a noncommercial one, or none at all -- is listed in
KEPT_WITHOUT_AN_OPEN_LICENCE with the reason it is kept. The repository is MIT
licensed and may be reused commercially, so such an entry is a decision, not a
default.
"""

from pathlib import Path

import pytest
import yaml

CACHE = Path(__file__).parent.parent / "references_cache"

#: Licences that allow the text to be redistributed for any purpose.
OPEN_LICENCE_PREFIXES = ("cc by", "cc-by", "cc0", "public domain")

#: Licence terms that limit reuse: noncommercial or no-derivatives.
RESTRICTED_TERMS = ("nc", "nd")  # codespell:ignore nd

#: Full-text entries kept without an open licence, each with the reason.
KEPT_WITHOUT_AN_OPEN_LICENCE = {
    "PMID_40634302": (
        "CC BY-NC-ND: verbatim copies for noncommercial use only. Kept as the "
        "evidence base for the neuropainting-ipsc-derived-neural-cells record"
    ),
    "url_https___commonfund.nih.gov_sites_commonfund_files_"
    "Complement-ARIE-Landscape-Analysis-29-Feb-2024-508.pdf": (
        "NIH Common Fund report, published by NIH and prepared under NIH contract "
        "HHSN273201500010C; it states no licence"
    ),
}


def frontmatter(path):
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return {}
    return yaml.safe_load(text[4:].split("\n---\n", 1)[0]) or {}


def full_text_entries():
    for path in sorted(CACHE.glob("*.md")):
        meta = frontmatter(path)
        if str(meta.get("content_type", "")).startswith("full_text"):
            yield pytest.param(path, meta, id=path.stem)


@pytest.mark.parametrize("path,meta", full_text_entries())
def test_full_text_has_an_open_licence(path, meta):
    """Each cached full text carries an open licence, or a reason it is kept."""
    if path.stem in KEPT_WITHOUT_AN_OPEN_LICENCE:
        return
    licence = str(meta.get("license") or "").strip().lower()
    terms = set(licence.replace("-", " ").split())
    assert licence.startswith(OPEN_LICENCE_PREFIXES) and not terms & set(
        RESTRICTED_TERMS
    ), (
        f"{path.name} caches full text with licence {licence or 'none'!r}; "
        "refetch it as abstract_only, record its open licence, or list it in "
        "KEPT_WITHOUT_AN_OPEN_LICENCE with the reason it is kept"
    )


def test_kept_entries_still_exist():
    """An exemption whose entry is gone is removed, so the list stays true."""
    stems = {path.stem for path in CACHE.glob("*.md")}
    assert set(KEPT_WITHOUT_AN_OPEN_LICENCE) <= stems


def test_read_not_cached_references_are_abstracts():
    """A reference exempted from the strict quote check is cached as an abstract.

    READ_NOT_CACHED excuses a quote for lacking cached full text. Once a
    reference's full text is cached it is checked like any other, and its entry
    in the list is removed.
    """
    from nams_registry.check_snippets import READ_NOT_CACHED

    for reference in READ_NOT_CACHED:
        prefix, number = reference.split(":", 1)
        path = CACHE / f"{prefix.upper()}_{number}.md"
        assert path.exists(), f"{reference} is not cached"
        assert frontmatter(path).get("content_type") == "abstract_only", (
            f"{reference} has cached full text; remove it from READ_NOT_CACHED"
        )
