"""Grouping DisMech model instances into candidate NAMs.

A candidate is what a curator is asked about, so a wrong grouping is not a
cosmetic fault. Merging two models into one candidate loses the second: it is
reported once, under the other's name, and if the registry holds the first it
is reported as already held and never imported. The cases below are the ones a
review of #151 found, each kept so that it stays fixed. They run offline.
"""

import pytest

from nams_registry.dismech_models import (
    existing,
    group,
    informative_bracket,
    keys_for,
    name_keys,
    registry_index,
)


def instance(name, slot="experimental_models", entry="Entry", index=0, named=None):
    """One DisMech model instance, as harvest() builds it."""
    return {
        "entry": entry,
        "entry_name": entry,
        "slot": slot,
        "index": index,
        "name": name,
        "named": bool(name) if named is None else named,
        "type_value": "CELL_LINE",
        "namo_type": None,
        "publication": None,
        "has_evidence": False,
        "has_mechanism_link": False,
        "description": "",
    }


def test_a_species_in_brackets_is_not_a_name():
    """ "Primary keratinocytes (human)" and "Primary hepatocytes (human)".

    Keying on "(human)" made these one candidate, and the one reported was
    whichever sorted last.
    """
    assert informative_bracket("human") is False
    candidates = group(
        [
            instance("Primary keratinocytes (human)"),
            instance("Primary hepatocytes (human)", entry="Other"),
        ]
    )
    assert len(candidates) == 2


def test_a_test_guideline_in_brackets_is_not_a_name():
    """Two methods under one OECD guideline are not one method.

    h-CLAT and U-SENS are both run under OECD TG 442E. Keying on the guideline
    merged them, and the merged candidate matched the registry's h-CLAT record
    on the name, so U-SENS was reported as already held and dropped off the
    list of NAMs to import.
    """
    assert informative_bracket("OECD TG 442E") is False
    candidates = group(
        [
            instance("h-CLAT (OECD TG 442E)"),
            instance("U-SENS (OECD TG 442E)", entry="Other"),
        ]
    )
    assert len(candidates) == 2


def test_an_acronym_in_brackets_is_still_a_name():
    """The fix must not throw away the keys that work."""
    assert informative_bracket("h-CLAT") is True
    assert informative_bracket("U-SENS") is True
    assert "hclat" in keys_for("Human Cell Line Activation Test (h-CLAT)")


def test_a_bare_guideline_number_is_not_a_name():
    assert informative_bracket("442E") is False
    assert informative_bracket("3") is False


def test_a_nameless_model_is_its_own_candidate():
    """DisMech leaves `name` unset on some models.

    The placeholder "(unnamed)" made one key, so every nameless model in the
    knowledge base grouped into a single candidate spanning slots and entries,
    which could then be matched against the registry as if it were one NAM.
    """
    candidates = group(
        [
            instance("(unnamed)", slot="animal_models", entry="A", named=False),
            instance("(unnamed)", slot="experimental_models", entry="B", named=False),
        ]
    )
    assert len(candidates) == 2
    assert [sorted(c["slots"]) for c in candidates] == [
        ["animal_models"],
        ["experimental_models"],
    ]


def test_a_match_on_the_acronym_alone_is_reported_as_a_check(tmp_path):
    """Right most of the time, and a wrong firm match hides a NAM."""
    (tmp_path / "h-clat.yaml").write_text(
        "model:\n  id: h-clat\n  name: Human Cell Line Activation Test\n"
    )
    keys, token_sets, references = registry_index(tmp_path)
    candidate = {
        "name": "Something else (Human Cell Line Activation Test)",
        **dict(
            zip(
                ("names", "acronyms"),
                name_keys("Something else (Human Cell Line Activation Test)"),
                strict=True,
            )
        ),
        "keys": keys_for("Something else (Human Cell Line Activation Test)"),
        "tokens": set(),
        "publications": set(),
        "instances": [],
        "slots": set(),
    }
    filename, how = existing(candidate, keys, token_sets, references)
    assert filename == "h-clat.yaml"
    assert how == "acronym, check"


@pytest.mark.parametrize("bad", ["a string", None, 42])
def test_a_record_the_schema_would_reject_does_not_abort_the_inventory(tmp_path, bad):
    """The index is built before the schema has validated anything."""
    (tmp_path / "broken.yaml").write_text(
        f"model:\n  id: broken\n  name: Broken\napplications:\n- {bad}\n"
    )
    keys, _, _ = registry_index(tmp_path)
    assert "broken" in keys
