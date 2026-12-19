"""Selecting DisMech models by what they model, and finding their papers.

`--mechanism` and `--classification` select models by the mechanism nodes they
are linked to and the classification of the entry they are curated in, so that
a set such as "models of endocrine mechanisms" can be reproduced from a
command rather than rebuilt by hand. A model that names no `publication` often
cites its paper only in its evidence; the inventory reports those references
instead of saying no paper is known. The cases run offline.
"""

from nams_registry.dismech_models import (
    CROSSWALK as CROSSWALK_FILE,
)
from nams_registry.dismech_models import (
    cited_references,
    classification_values,
    group,
    questions_for,
    select,
    yaml,
)

CROSSWALK = yaml.safe_load(CROSSWALK_FILE.read_text())


def instance(name, targets=(), classes=(), cited=(), publication=None, entry="Entry"):
    """One DisMech model instance, as harvest() builds it."""
    return {
        "entry": entry,
        "entry_name": entry,
        "slot": "experimental_models",
        "index": 0,
        "name": name,
        "named": True,
        "type_value": "CELL_LINE",
        "namo_type": None,
        "publication": publication,
        "has_evidence": bool(cited),
        "has_mechanism_link": bool(targets),
        "mechanism_targets": list(targets),
        "classifications": list(classes),
        "cited_references": list(cited),
        "description": "",
    }


BETA = instance("EndoC-betaH1 knockdown", targets=["Beta-Cell Apoptosis"])
ADIPOSE = instance("Adipose chip", classes=["ENDOCRINOLOGY_METABOLISM"])
HEART = instance("Heart organoid", targets=["Cardiomyocyte Hypertrophy"])
CANDIDATES = group([BETA, ADIPOSE, HEART])


def names(candidates):
    return [c["name"] for c in candidates]


def test_mechanism_matches_a_linked_node_ignoring_case():
    kept = select(CANDIDATES, mechanism="beta[- ]cell")
    assert names(kept) == ["EndoC-betaH1 knockdown"]


def test_classification_matches_the_entry_classification():
    kept = select(CANDIDATES, classification="ENDOCRIN")
    assert names(kept) == ["Adipose chip"]


def test_either_pattern_keeps_a_model():
    """With both patterns, a model matching either is kept: a disorder with no
    classification block, such as Type 2 Diabetes Mellitus, is still reached
    through its mechanism links."""
    kept = select(CANDIDATES, mechanism="beta[- ]cell", classification="ENDOCRIN")
    assert names(kept) == ["Adipose chip", "EndoC-betaH1 knockdown"]


def test_no_pattern_keeps_everything():
    assert select(CANDIDATES) == CANDIDATES


def test_a_selected_model_keeps_the_instances_that_did_not_match():
    """Grouping comes before selection. A model curated in an endocrine entry
    and in one with no classification block, as the beta-cell genome-scale
    model is in Diabetes_Mellitus and Type_2_Diabetes_Mellitus, is selected
    with both instances, so its record is written knowing both entries."""
    model = "Pancreatic Beta Cell Genome-Scale Metabolic Model"
    matched = instance(
        model, classes=["ENDOCRINOLOGY_METABOLISM"], entry="Diabetes_Mellitus"
    )
    unmatched = instance(model, entry="Type_2_Diabetes_Mellitus")
    [kept] = select(group([matched, unmatched, HEART]), classification="ENDOCRIN")
    assert sorted(i["entry"] for i in kept["instances"]) == [
        "Diabetes_Mellitus",
        "Type_2_Diabetes_Mellitus",
    ]


def test_classification_values_ignore_notes_and_evidence():
    """A word in a curator's note is not a classification."""
    entry = {
        "classifications": {
            "harrisons_chapter": [
                {"classification_value": "GENETICS_ENVIRONMENT_DISEASE"},
                {
                    "classification_value": "NEUROLOGIC",
                    "notes": "Endocrine features are secondary.",
                },
            ],
            "icdo_morphology": {"classification_value": "Neuroendocrine Neoplasm"},
        }
    }
    assert classification_values(entry) == [
        "GENETICS_ENVIRONMENT_DISEASE",
        "NEUROLOGIC",
        "Neuroendocrine Neoplasm",
    ]
    assert classification_values({}) == []


def test_classification_values_skip_a_block_that_is_not_a_mapping():
    """A malformed entry is passed over, not allowed to stop the inventory."""
    malformed = {"classifications": [{"classification_value": "NEUROLOGIC"}]}
    assert classification_values(malformed) == []


def test_cited_references_are_found_on_links_and_readouts():
    model = {
        "evidence": [{"reference": "PMID:1"}],
        "modeled_mechanisms": [
            {
                "target": "Beta-Cell Apoptosis",
                "evidence": [{"reference": "PMID:2"}],
                "readouts": [{"evidence": [{"reference": "PMID:3"}]}],
            }
        ],
    }
    assert cited_references(model) == ["PMID:1", "PMID:2", "PMID:3"]


def test_a_model_without_a_publication_reports_what_its_evidence_cites():
    [candidate] = group([instance("YIPF5-silenced cells", cited=["PMID:33164986"])])
    _, _, questions = questions_for(candidate, CROSSWALK)
    assert any("its evidence cites PMID:33164986" in q for q in questions)


def test_a_named_publication_is_not_second_guessed():
    [candidate] = group(
        [instance("Adipose chip", cited=["PMID:9"], publication="PMID:34761526")]
    )
    _, _, questions = questions_for(candidate, CROSSWALK)
    assert not any("its evidence cites" in q for q in questions)
