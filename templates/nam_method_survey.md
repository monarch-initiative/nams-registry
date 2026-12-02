# NAM method survey template

## The method under study

**{method}**

{definition}

This is a working definition, supplied to open the question. Check it against the
method's own protocol papers and say where it is wrong, incomplete or out of date.

## Goal

Give a broad overview of this method as a New Approach Methodology: what variants
of it exist, how it has changed since it was first published, who develops and
uses it, what it has been used for, what it has established, and what it cannot
do. The overview is for a registry of NAMs. It will be used to decide which
variants need a registry record, and which papers are worth reading one at a time
to write those records.

Report what the literature shows **in the papers' own terms**. Do not fit findings
to any knowledge base, pathway ontology or Adverse Outcome Pathway. A mechanism
the papers establish and no knowledge base holds is a finding, not a gap to fill
by analogy.

## Scope

{scope}

## The literature

{literature}

Start from these papers, and go beyond them:

{seed_papers}

This is a survey, not a systematic review, and it cannot read everything. Say how
you searched, how many papers you read in full and how many from the abstract
only, and what you left out. Prefer primary papers to reviews for any claim about
what the method showed; use reviews to find papers and to check coverage. Where
the literature is large, read for breadth across variants, applications and years
before depth in one of them.

## 1. Variants and versions

List every distinct variant of the method you find. For each: what it changes
relative to the original protocol (stains, channels, cell system, imaging,
segmentation, feature extraction, profile aggregation), the paper that introduced
it, and who uses it.

A starting list, which is incomplete and may be wrong in places. Correct it and
extend it:

{known_variants}

Say for each variant whether it is a different system in its own right, or the
same method run in a different cell system or analysed differently. Give your
reason. Do not decide silently.

## 2. How the method has changed over time

Give a dated sequence from the first publication to the most recent work. For each
step:

1. what changed, and in which paper;
2. what it improved, with the paper's own words and numbers (throughput, cost,
   number of features, reproducibility between sites or batches, cell systems
   supported, agreement with a reference method);
3. which limitation stated in earlier papers it removed.

Then list the limitations that the most recent papers still state as unsolved.

## 3. Who develops and uses it

The research groups, consortia, companies and agencies that develop the method or
use it at scale. For each: what it contributed, its main papers, and any public
dataset or software it released. Mark the groups whose work forms a sustained
series on one variant, since those are candidates for a study of one group's
papers read in order.

## 4. What it is used for

For each context of use you find (for example compound mechanism-of-action
profiling, chemical hazard screening, functional genomics, disease modelling):

- the question the method is asked to answer;
- the cell systems and perturbations used;
- the evidence that it answers the question, with a quote;
- whether any regulatory agency, guideline body or validation organisation has
  used, evaluated or cited the method for that purpose, and in what document.

Keep "has been proposed for" apart from "has been shown to".

## 5. What it has established

The biological findings that rest on this method. For each: the finding in the
paper's own words, the variant and cell system that produced it, and whether an
orthogonal method confirmed it in the same paper or a later one.

Where several papers together support a chain of events from a perturbation to a
cellular or higher-level outcome, set the chain out step by step, each step with
its own evidence. Build each chain from the evidence alone.

Only after the chains are written, and as a separate list, say for each whether
AOP-Wiki already has an Adverse Outcome Pathway or Key Events that cover it. A
chain with no counterpart there is a candidate for a new pathway; say so. Do not
revise a chain to make it fit an existing one.

## 6. Limits, reproducibility and validation

What the method cannot show; known sources of batch and site variation and how
they are handled; how profiles are compared across laboratories; what reference
compound sets or benchmarks exist; and any ring trial, inter-laboratory study or
formal validation. A limitation the authors state themselves is the most citable
kind; list those first.

## 7. Data and software

The public image and profile datasets, their size and where they are held, and the
software used for segmentation, feature extraction and profile analysis, with the
paper for each.

## 8. Specific questions

{questions}

## 9. Papers worth reading one at a time

A table of the papers that introduce or substantially change a variant, or that
give the strongest evidence for a context of use. For each: the reference, which
variant it concerns, why it earns a close reading, and whether its full text is
open access. These are candidates for the registry's per-paper mining.

## Output

A structured report with one section for each numbered heading above, and:

1. a table of variants: name, what it changes, introducing paper, cell systems,
   main users, own system or not;
2. a timeline table: year, paper, change, what it improved, evidence;
3. a table of contexts of use: use, variant, cell system, evidence, regulatory or
   validation document;
4. the table of papers worth reading one at a time;
5. corrections to the working definition at the top;
6. a statement of how the search was done and what was not read.

Every factual claim carries a PMID or DOI. Every quote is an exact substring of
its source, and says whether it is from the abstract or the full text. Never
invent an identifier or a quote; where you could not find a source, say so.
