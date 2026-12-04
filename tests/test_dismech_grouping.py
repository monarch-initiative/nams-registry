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
    registry_index,
    variant_overlaps,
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


def candidate_for(name):
    """One candidate, as group() builds it from a single instance."""
    return group([instance(name)])[0]


def test_what_is_certainly_not_a_name_is_not_a_key():
    """Species, guideline references and bare guideline numbers."""
    for qualifier in ("human", "mouse", "OECD TG 442E", "442E", "ISO 10993"):
        assert informative_bracket(qualifier) is False, qualifier


def test_a_bracketed_fragment_may_be_a_second_name():
    """Not only single-word acronyms.

    The registry holds "Interleukin-8 Reporter Gene Assay (IL-8 Luc assay)",
    and DisMech writes "IL-8 Luc assay", so that fragment is how the two meet.
    Requiring one capitalised word lost the match and still admitted
    "(iPSC-derived)", which is why judging the text was abandoned in favour of
    never grouping on a fragment at all.
    """
    for name in ("h-CLAT", "U-SENS", "MMA-6MWP", "IL-8 Luc assay"):
        assert informative_bracket(name) is True, name


def test_models_sharing_a_bracketed_qualifier_are_not_grouped():
    """Nine distinct killifish models, one bracketed species name.

    Measured on DisMech f153783: grouping on fragment keys made these one
    candidate, and "(CRISPR/Cas9)" five more. No fragment key in DisMech equals
    any instance's name key, so grouping on them only ever merged.
    """
    candidates = group(
        [
            instance("APRT heterozygous turquoise killifish (Nothobranchius furzeri)"),
            instance(
                "Aged killifish telencephalon stab-wound injury "
                "(Nothobranchius furzeri)",
                entry="Other",
            ),
            instance("Cnga1 knockout mouse (CRISPR/Cas9)", entry="Third"),
            instance("FBN1 C-terminal truncation rabbit (CRISPR/Cas9)", entry="Fourth"),
        ]
    )
    assert len(candidates) == 4


def test_a_shared_bracketed_fragment_becomes_a_question_on_both():
    """What grouping on it used to do silently, asked instead."""
    candidates = group(
        [
            instance("Cnga1 knockout mouse (CRISPR/Cas9)"),
            instance("FBN1 truncation rabbit (CRISPR/Cas9)", entry="Other"),
        ]
    )
    overlaps = variant_overlaps(candidates)
    assert len(overlaps) == 2
    for name, others in overlaps.items():
        assert any("crisprcas9" in other for other in others), name


def test_a_bare_name_and_its_bracketed_form_become_a_question():
    """The pair most likely to be one model named twice.

    A bare name has no bracket-stripped variant of its own, so comparing
    variants with variants alone left "Patient skin fibroblasts" and "Patient
    skin fibroblasts (GEMIN5 ...)" as two candidates with nothing said about
    it. 15 of the 141 overlap questions at DisMech f153783 are this shape.
    """
    candidates = group(
        [
            instance("Patient skin fibroblasts"),
            instance("Patient skin fibroblasts (GEMIN5 p.Arg1016Cys)", entry="Other"),
        ]
    )
    assert len(candidates) == 2
    overlaps = variant_overlaps(candidates)
    assert len(overlaps) == 2
    for name, others in overlaps.items():
        assert any("patientskinfibroblasts" in other for other in others), name


def test_two_candidates_cannot_be_asked_about_a_shared_whole_name():
    """Indexing whole names must not invent a question out of grouping.

    Equal whole names are what grouping acts on, so a key held as a whole name
    on both sides cannot reach two candidates. The guard says so explicitly.
    """
    candidates = group([instance("KeratinoSens"), instance("LuSens", entry="Other")])
    assert variant_overlaps(candidates) == {}


def test_models_differing_only_in_a_bracket_are_not_grouped():
    """The mirror image of the shared-fragment problem.

    Stripping the brackets leaves a name that is the same for models the
    bracket is the only thing between. Measured on DisMech f153783, that key
    alone joined 45 of the 87 multi-instance candidates -- two Alpk3 lines
    differing by strain and laboratory, one Cbg knockout from two papers, a
    Cdh11 null read out in calvaria and in cardiac valves -- every one wrongly.
    """
    candidates = group(
        [
            instance("Cbg knockout mouse (Petersen 2006)"),
            instance("Cbg knockout mouse (Richard 2010)", entry="Other"),
            instance("Primary keratinocytes (human)", entry="Third"),
            instance("Primary keratinocytes (mouse)", entry="Fourth"),
        ]
    )
    assert len(candidates) == 4


def test_instances_of_one_model_in_two_entries_are_still_grouped():
    """What grouping is for: DisMech curates a model once per disease."""
    candidates = group(
        [
            instance("KeratinoSens", entry="Contact_Dermatitis"),
            instance("KeratinoSens", entry="Asthma"),
        ]
    )
    assert len(candidates) == 1
    assert len(candidates[0]["instances"]) == 2


def test_grouping_does_not_depend_on_the_order_instances_arrive():
    """An instance whose key reaches two candidates merges them."""
    names = ["Foo cells", "Foo cells", "Foo cells"]
    instances = [instance(n, entry=f"E{i}") for i, n in enumerate(names)]
    first = group(instances)
    second = group(list(reversed(instances)))
    assert len(first) == len(second) == 1
    assert len(first[0]["instances"]) == 3


def test_a_match_on_the_acronym_alone_is_reported_as_a_check(tmp_path):
    """Right most of the time, and a wrong firm match hides a NAM."""
    (tmp_path / "h-clat.yaml").write_text(
        "model:\n  id: h-clat\n  name: Human Cell Line Activation Test\n"
    )
    index = registry_index(tmp_path)
    candidate = candidate_for("Something else (HCLAT)")
    candidate["variants"] = {"humancelllineactivationtest"}
    filename, how = existing(candidate, index)
    assert filename == "h-clat.yaml"
    assert how == "name variant, check"


def test_a_registry_records_own_bracketed_fragment_is_also_only_a_check(tmp_path):
    """The firm/check split has to hold on the registry's side too.

    The record is named "U937 cell line activation (U-SENS) Test", so DisMech's
    "U-SENS" meets it through a bracketed fragment. Worth reporting, not firm.
    """
    (tmp_path / "u-sens.yaml").write_text(
        "model:\n  id: u937-cell-line-activation-u-sens-test\n"
        "  name: U937 cell line activation (U-SENS) Test\n"
    )
    index = registry_index(tmp_path)
    filename, how = existing(candidate_for("U-SENS"), index)
    assert filename == "u-sens.yaml"
    assert how == "registry name variant, check"


@pytest.mark.parametrize("bad", ["a string", None, 42])
def test_a_record_the_schema_would_reject_does_not_abort_the_inventory(tmp_path, bad):
    """The index is built before the schema has validated anything."""
    (tmp_path / "broken.yaml").write_text(
        f"model:\n  id: broken\n  name: Broken\napplications:\n- {bad}\n"
    )
    assert "broken" in registry_index(tmp_path).keys
