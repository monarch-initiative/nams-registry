# NAM mining (registry) template

## The single paper under study

- **Reference:** {reference}
- **Access:** {access}

{paper_summary}

**Confine the research to THIS paper's own findings.** Use other literature only to
judge validity or divergence, and when you do, cite it separately and say so. Do not
attribute another paper's result to this one.

## Goal

Describe, from this paper, **each method or biological system it develops or uses,
well enough to write one registry record per system**: what the system is, what it
is used for, what it cannot show, what it measures, and what it was compared with.
Every kind of method counts: in vitro, in silico, in chemico, bioanalytical,
clinical, epidemiological, animal and ecotoxicological.

Then report the mechanisms the paper establishes with those systems, **in the
paper's own terms**. Do not map them onto any knowledge base, ontology of pathways,
or Adverse Outcome Pathway unless the section on DisMech below asks for it. A
mechanism the paper shows and no knowledge base holds is a finding, not a gap to
fill by analogy.

A system that supports no mechanism is still a result. It still gets a record.

## The systems, which must be kept separate in your answer

{systems}

Each system gets its own section. Do not merge them, and do not attribute a readout
taken in one system to another. Where one system is built from another (an organoid
grafted into an animal, a monoculture combined into a co-culture), the combination
is its own system.

Assays, stains, reporters, imaging and analysis pipelines run *on* a system are its
readouts, not systems of their own; list them under the system. Where the paper
describes variants of one protocol, say whether each is a variant of one system or a
system in its own right, and why, rather than deciding silently.

If the paper describes a system not listed above, add it with a note that it was not
in the brief. If a listed system is not in the paper, say so.

## What each system's record holds

These are the registry's own field definitions, generated from its schema. Use them
to decide what goes in each field, and report every field the paper supports. Leave
a field out rather than guess; say "not stated" where a reader would expect a value.

{record_field_definitions}

For every `applications` and `limitations` statement, give at least one verbatim
quote with the PMID or DOI it comes from, and say whether it is from the abstract or
the full text. A limitation the authors state themselves is the most citable kind;
list those first. Never invent an identifier or a quote.

## Specific claims from the paper to find, quote and verify

For each, give the exact supporting sentence and where it is (abstract or full text):

{claims_to_verify}

## What the systems do NOT model

State these explicitly and attribute each to the right system:

{does_not_model}

Add any others the paper's discussion or limitations section states.

## Mechanisms the paper establishes

For each mechanism, one row per system that bears on it:

1. **mechanism**, in the paper's own words, with the quote that establishes it;
2. **relationship**: RECAPITULATES, PARTIALLY_RECAPITULATES, FAILS_TO_RECAPITULATE,
   PERTURBS, MEASURES or RESCUES, and in one line why that verb and not its
   neighbours;
3. **fidelity**: HIGH, MODERATE, LOW or UNKNOWN, with the reason;
4. **model_scale**: MOLECULAR, CELLULAR, TISSUE or ORGANISM, the scale the system
   actually observes; flag it when the paper's claim is at a higher scale than that;
5. **readouts**, each with a direction (INCREASED, DECREASED, UNCHANGED, RESTORED,
   ABOLISHED or ALTERED) and the value where the paper gives one.

A FAILS_TO_RECAPITULATE row is as valuable as a positive one.

## DisMech

{dismech_handoff}

## Output

A structured report with:

1. One section per system: its record fields as above, its readouts, and a short
   "does not model" subsection.
2. A table of systems: name, model type, description scope (the method in general,
   or this study's use of it), species, cell types or other material, applications,
   limitations, measured targets, compared with, and references.
3. A table of mechanism rows: paper, system, mechanism, relationship, fidelity,
   model_scale, readout and direction, verbatim quote.
4. The claims above, each with its quote and location, or a statement that the paper
   does not support it.
5. A list of granularity questions: variants that might be separate records, or
   systems that might be one.

Every factual claim carries a PMID or DOI, and every quote is an exact substring of
the source.
