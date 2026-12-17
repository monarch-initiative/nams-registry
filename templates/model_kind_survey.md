# Model-kind survey template

## What this survey is for

NAMO, the New Approach Methodologies Ontology, classifies models used in
biomedical research and chemical safety assessment. Its `{parent_class}` class has
the subclasses listed below. Each subclass's description was written for NAMO, not
drawn from the literature. Where a class links a paper as "see also", the paper is
related work, not the source of the wording.

This survey looks for the primary sources that define each kind of model, so that
each NAMO class can cite one. The definitions you find will be checked word for word
against each paper's full text before any of them is recorded, so a quote that is
not an exact substring of its source is worse than no quote.

## The kinds under study

{namo_kinds}

These descriptions are NAMO's working wording, given so you know which kind each
class name means. **Do not search for sources whose wording matches them.** Find how
each modelling community defines its own kind, then say where NAMO's wording agrees
with that, where it is narrower or broader, and where it is wrong.

## Scope

{scope}

## Notes on particular kinds

{kind_notes}

## How to choose a defining source

For each kind, prefer a source that meets all three rules, and say which rules each
source you give meets:

1. **It defines the term explicitly**, in a sentence that can be quoted exactly: "A
   ... model is ...", "We define ... as ...", or an equivalent statement of what the
   term means. A sentence that uses the term without defining it does not count,
   however authoritative the paper. Standards and reporting guidelines often use a
   term without defining it; say so when that is what you find.
2. **It reflects current usage in biomedicine or toxicology**: a recent review, a
   consensus or position paper, a community standard, or a regulatory guidance
   document from the modelling community that uses the term. Prefer sources from
   the last ten years. Where an older definition is still the one the field cites,
   give it and say that it is still cited.
3. **It is open access**, so the quote can be checked against the full text. Say
   how you know it is open: a PMC id, a publisher open-access licence, or an open
   repository copy. Give a source that is not open access only when no open one
   defines the term, and say so.

Give up to three defining sources per kind, best first. More than one is useful when
communities define the kind differently: a regulatory definition beside an
academic one, or a pharmacology definition beside a systems-biology one. Where they
differ, quote each and say what the difference is.

Separately, name the **founding paper** for each kind: the paper usually credited
with introducing it, or the earliest you can find that uses the term in its current
sense. This is history, not a definition. Give it even when it defines nothing, and
say whether it does.

## Boundaries between kinds

For each pair below, say where one kind ends and the other begins, as the
literature draws it, with quotes. Where the literature disagrees, quote both sides.
Where a model is commonly described as belonging to both, give an example with its
reference, and say what that implies for a classification that puts each model
under one class.

{boundaries}

Report any other boundary you find disputed or unclear, in the same way.

## Kinds NAMO does not have

Report every kind of model you come across that is close to the kinds
above but is not one of them. A kind NAMO lacks is a finding, not something to leave
out because it was not asked for. Some candidates, which are incomplete and may be
wrong; confirm, correct or reject each, and add others:

{adjacent_kinds}

For each adjacent kind, give the same evidence as for a listed kind (defining
quotes, founding paper, boundaries), and say where it would sit in NAMO: as a new
subclass of `{parent_class}`, as a subclass of one of the kinds above, as a synonym
of one of them, or outside `{parent_class}` altogether. Give the reason. Say when
something is better described as a method applied to models, a workflow combining
several models, or a use of a model, than as a kind of model in its own right.

## Specific questions

{questions}

## Output

A structured report with:

1. **One section per kind**, listed kinds first and then adjacent ones, each with:
   - the defining quote or quotes, each with the DOI (or PMID where there is no
     DOI), the section or page it sits in (abstract, introduction, a numbered
     section, a glossary, a box, a table), whether the full text is open access and
     how you know, and which of the three rules it meets;
   - the founding paper, its DOI or PMID, its year, and whether it defines the term;
   - other names the kind goes by, each with a source that uses it, and whether
     the name means exactly the same thing, something narrower, something broader,
     or something related;
   - terms for the kind in published vocabularies or ontologies (for example MAMO,
     EDAM, NCIT, SIO, OBI or STATO), with their identifiers, only where you found
     the term itself; never construct an identifier;
   - how NAMO's description compares with the sources: agrees, narrower, broader,
     or wrong, and why;
   - its boundaries with the neighbouring kinds.
2. **A table of kinds**: NAMO class (or proposed name, for an adjacent kind),
   defining source, DOI, open access (yes or no), year, rules met (1, 2, 3),
   founding paper, founding year, and NAMO's wording compared (agrees, narrower,
   broader, wrong).
3. **A table of boundaries**: the two kinds, where the line falls, whether the
   literature agrees, and the key quote on each side.
4. **A table of adjacent kinds**: proposed name, defining source, where it would
   sit in NAMO, and why.
5. **The answers to the specific questions**, each with its evidence.
6. **How the search was done**: the databases and queries used, how many papers
   you read in full and how many from the abstract only, and for which kinds you
   could not find a source meeting all three rules.

Every factual claim carries a DOI or PMID. Every quote is an exact substring of its
source, copied without paraphrase, ellipsis or correction, and says whether it is
from the abstract or the full text. Never invent an identifier or a quote; where you
could not find a source, say so. "No open-access source defines this term" is a
useful finding.
