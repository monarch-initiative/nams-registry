"""What is specific to a method-survey spec.

The checks every templated prompt shares, such as that a spec fills every
placeholder, are in tests/test_templated_research_specs.py.
"""

from __future__ import annotations

import re

import pytest
from tests.templated_specs import REPO, SURVEY

IDENTIFIER = re.compile(r"PMID:\d+|doi:10\.\S+")


@pytest.mark.parametrize("path", SURVEY.spec_paths(), ids=lambda p: p.stem)
def test_every_seed_paper_carries_an_identifier(path, monkeypatch) -> None:
    """A seed with no PMID or DOI invites the provider to guess which paper."""
    monkeypatch.chdir(REPO)
    seeds = SURVEY.load().use_case(path.stem)["seed_papers"]
    entries = [e for e in re.split(r"^- ", seeds, flags=re.MULTILINE) if e.strip()]
    assert entries
    for entry in entries:
        assert IDENTIFIER.search(entry), f"no PMID or DOI in: {entry[:60]}"
