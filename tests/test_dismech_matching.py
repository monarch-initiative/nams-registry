"""Matching a DisMech model to a NAM record the registry already holds.

The inventory's job is to say which of DisMech's models this registry has
already, and the cost of getting it wrong runs both ways: a missed match
duplicates a record, and a wrong match hides a NAM that should be imported.
The cases below are the ones that were got wrong while writing it, each kept so
that it stays fixed. They run offline.
"""

from nams_registry.dismech_models import keys_for, normalise, token_match, tokens_for


def match(left, right):
    """Return how two model names match, by words."""
    return token_match(tokens_for(left), tokens_for(right))


def test_same_name_matches_exactly():
    assert match("KeratinoSens", "KeratinoSens") == "exact"


def test_kind_of_thing_words_are_not_what_distinguishes_a_method():
    """The registry's "KeratinoSens test method" is DisMech's "KeratinoSens"."""
    assert match("KeratinoSens", "KeratinoSens test method") == "exact"
    assert match("LuSens", "LuSens test method") == "exact"


def test_a_more_specific_name_is_a_partial_match_for_a_curator_to_check():
    """Derek Nexus is used by the decision-tree approach, and is not it."""
    assert (
        match(
            "Derek Nexus",
            "Decision-tree defined approach with Derek Nexus and a "
            "k-nearest-neighbours potency model",
        )
        == "partial"
    )


def test_equal_sized_names_sharing_no_words_do_not_match():
    """Three words each, nothing in common.

    This failed once: picking the smaller set with min(..., key=len) returns the
    first argument when the two sets are the same size, and max returns it too,
    so the containment test compared a set with itself and every same-size pair
    matched.
    """
    assert (
        match("Buehler occluded patch test", "3D in vitro HepG2 spheroid model") is None
    )


def test_unrelated_methods_do_not_match():
    assert match("Epi2SensA", "KeratinoSens test method") is None
    assert match("SENS-IS", "U937 cell line activation Test") is None


def test_a_name_inside_another_is_not_a_match_on_its_own():
    """Character substrings invent duplicates; words do not.

    "SARA" appears inside the text of records that have nothing to do with the
    Skin Allergy Risk Assessment model, and "lymph node" inside an organoid
    record's description.
    """
    assert match("SARA", "Tumor organoid from tumor tissue") is None
    assert (
        match("Mouse local lymph node assay", "Hyaluronan collagen tumor organoid")
        is None
    )


def test_an_empty_or_generic_name_matches_nothing():
    assert match("test method", "KeratinoSens") is None
    assert match("", "KeratinoSens") is None


def test_trademark_marks_do_not_make_a_second_method():
    """Unicode decomposition turns the mark in U-SENS(TM) into the letters "tm".

    The registry record is named "U937 cell line activation (U-SENS™) Test" and
    DisMech writes "U-SENS", so the acronym is how the two meet.
    """
    assert normalise("U-SENS™") == normalise("U-SENS") == "usens"
    assert "usens" in keys_for("U937 cell line activation (U-SENS™) Test")
    assert "usens" in keys_for("U-SENS (Myeloid U937 Skin Sensitization Test)")


def test_an_acronym_in_brackets_is_a_key_of_its_own():
    keys = keys_for("Human Cell Line Activation Test (h-CLAT)")
    assert "hclat" in keys
    assert "humancelllineactivationtest" in keys


def test_greek_letters_are_spelled_out():
    assert normalise("α-Sens®") == "alphasens"
