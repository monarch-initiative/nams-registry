---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-02T21:56:59.839958'
end_time: '2026-12-02T22:50:35.116024'
duration_seconds: 3215.28
template_file: templates/nam_method_survey.md
template_variables:
  method: Cell Painting
  definition: Cell Painting is a widely used, openly published high-content imaging
    (HCI) assay that stains six cellular components (the nucleus, endoplasmic reticulum,
    nucleoli and cytoplasmic RNA, actin/Golgi/plasma membrane, mitochondria, and cytoplasm)
    with multiplexed fluorescent dyes and extracts roughly 1,500 morphological features
    per cell using automated image-analysis software such as CellProfiler. Because
    the assay is unbiased and does not require a predefined mechanistic hypothesis,
    Cell Painting can classify compounds by mechanism of action, flag off-target and
    cytotoxic effects, and support read-across between structurally related chemicals;
    the JUMP Cell Painting Consortium has generated one of the largest public image-based
    profiling datasets built on the method. HCI is a primary readout for many NAMs
    because it is non-perturbative to the system, sensitive to subtle phenotypes,
    and scales to thousands of conditions.
  scope: 'In scope: the Cell Painting assay and its direct descendants, meaning any

    assay that stains several cellular compartments with a fixed dye panel and

    turns the images into a morphological profile, in any cell system and with

    any analysis method.


    Out of scope: high-content imaging assays built around one or two targeted

    markers; image-based profiling methods that do not derive from Cell Painting,

    except where a paper compares them with it; and uses of the phrase "cell

    painting" for other techniques, such as coating cells with targeting

    molecules.


    The method''s claims in the working definition above are to be tested, not

    assumed: that it classifies compounds by mechanism of action, that it flags

    off-target and cytotoxic effects, that it supports read-across, and that it is

    non-perturbative.'
  literature: 'OpenAlex, on 2026-12-02, held about 585 works with "cell painting"
    in the title or abstract and about 1,200 that cite the 2016 protocol paper. The
    literature is growing fast: 75 title-or-abstract works were published in 2023,
    80 in 2024, 136 in 2025 and 202 in 2026. Weight the recent work accordingly, and
    say what changed in 2023 to 2026 that the earlier reviews do not cover.'
  seed_papers: "- Gustafsdottir SM, ... Shamji AF. Multiplex cytological profiling\
    \ assay to\n  measure diverse cellular states. PLoS ONE 2013. PMID:24312513,\n\
    \  doi:10.1371/journal.pone.0080999. The assay before it was named.\n- Bray MA,\
    \ ... Carpenter AE. Cell Painting, a high-content image-based assay\n  for morphological\
    \ profiling using multiplexed fluorescent dyes. Nature\n  Protocols 2016. PMID:27560178,\
    \ doi:10.1038/nprot.2016.105. The protocol.\n- Bray MA, ... Carpenter AE. A dataset\
    \ of images and morphological profiles of\n  30 000 small-molecule treatments\
    \ using the Cell Painting assay. GigaScience\n  2017. PMID:28327978, doi:10.1093/gigascience/giw014.\n\
    - Rohban MH, ... Carpenter AE. Systematic morphological profiling of human gene\n\
    \  and allele function via Cell Painting. eLife 2017. PMID:28315521,\n  doi:10.7554/elife.24060.\n\
    - Nyffeler J, ... Harrill J. Bioactivity screening of environmental chemicals\n\
    \  using imaging-based high-throughput phenotypic profiling. Toxicology and\n\
    \  Applied Pharmacology 2019. PMID:31899216, doi:10.1016/j.taap.2019.114876.\n\
    - Way GP, ... Carpenter AE. Morphology and gene expression profiling provide\n\
    \  complementary information for mapping cell state. Cell Systems 2022.\n  PMID:36395727,\
    \ doi:10.1016/j.cels.2022.10.001.\n- Cross-Zamirski J, ... Wang Y. Label-free\
    \ prediction of cell painting from\n  brightfield images. Scientific Reports 2022.\
    \ PMID:35705591,\n  doi:10.1038/s41598-022-12914-x.\n- Cimini BA, ... Carpenter\
    \ AE. Optimizing the Cell Painting assay for\n  image-based profiling. Nature\
    \ Protocols 2023. PMID:37344608,\n  doi:10.1038/s41596-023-00840-9. The updated\
    \ protocol.\n- Chandrasekaran SN, et al. JUMP Cell Painting chemical dataset:\
    \ morphological\n  map of 115,796 compounds in human cells. bioRxiv 2023.\n  doi:10.1101/2023.03.23.534023.\
    \ A preprint.\n- Nyffeler J, ... Harrill J. Application of Cell Painting for chemical\
    \ hazard\n  evaluation in support of screening-level chemical assessments. Toxicology\n\
    \  and Applied Pharmacology 2023. PMID:37044265,\n  doi:10.1016/j.taap.2023.116513.\n\
    - Seal S, ... Carpenter AE. Cell Painting: a decade of discovery and innovation\n\
    \  in cellular imaging. Nature Methods 2024. PMID:39639168,\n  doi:10.1038/s41592-024-02528-8.\
    \ A review; use it to find papers.\n- Ramezani M, ... Neal JT. A genome-wide atlas\
    \ of human cell morphology. Nature\n  Methods 2025. PMID:39870862, doi:10.1038/s41592-024-02537-7.\n\
    - Ringers C, ... Spjuth O. High-content morphological profiling by Cell\n  Painting\
    \ in 3D spheroids. Nature Communications 2026. PMID:42907469,\n  doi:10.1038/s41467-026-78596-5."
  known_variants: "- The 2013 multiplex cytological profiling assay, and the 2016\
    \ protocol that\n  named it Cell Painting.\n- The 2023 updated protocol.\n- The\
    \ JUMP Cell Painting Consortium's protocol and datasets.\n- Cell Painting as used\
    \ for chemical hazard screening, under the name\n  high-throughput phenotypic\
    \ profiling.\n- Cell Painting in 3D spheroids.\n- Cell Painting combined with\
    \ pooled genetic perturbation.\n- Cell Painting paired with gene expression profiling\
    \ of the same\n  perturbations.\n- Prediction of Cell Painting images or profiles\
    \ from label-free (brightfield)\n  images.\nLook in particular for variants not\
    \ on this list: live-cell versions, panels\nwith more or different dyes, and use\
    \ in primary cells, iPSC-derived cells,\nco-cultures and organoids."
  questions: "- Which uses of Cell Painting in toxicology and chemical safety have\
    \ produced\n  a point of departure or a hazard call that an agency used or evaluated,\
    \ and\n  which are still demonstrations?\n- What is the evidence that a Cell Painting\
    \ profile identifies a mechanism of\n  action, as opposed to grouping compounds\
    \ that look alike? Give the cases\n  where the mechanism was confirmed by another\
    \ method, and the cases where\n  profile similarity misled.\n- How well do profiles\
    \ reproduce between laboratories, microscopes and cell\n  lines? Give the numbers\
    \ the inter-laboratory and batch-correction papers\n  report.\n- What does moving\
    \ from 2D monolayers to 3D or more complex cell systems\n  change in what the\
    \ method can show?\n- Has learned (deep-learning) feature extraction replaced\
    \ hand-engineered\n  features in practice, and what was gained or lost in interpretability?\n\
    - Which results obtained with Cell Painting describe a sequence of events from\n\
    \  a chemical or genetic perturbation to a cellular outcome, well enough to be\n\
    \  written as a mechanistic chain?\n- Has Cell Painting been used to follow a\
    \ mechanism across tissues, cell\n  types or time, and not only within one cell\
    \ type at one time point? Look\n  for designs that profile one cell type early\
    \ and a different cell type or\n  tissue later; that expose a second cell type\
    \ to what the first released\n  (conditioned medium, co-culture, linked organ-on-chip\
    \ compartments); or\n  that profile cells exposed to serum, plasma or other circulating\
    \ factors\n  from a patient or a treated animal. For each, say whether the paper\
    \ shows\n  that an event in one tissue leads to an event in another, or only that\n\
    \  both changed, and what carried the signal between them. If no study has\n \
    \ done this, say so, and say what stands in the way."
provider_config:
  timeout: 3600
  max_retries: 3
  parameters:
    allowed_domains: []
    save_artifacts: true
    artifact_max_bytes: 5242880
    artifact_keep_runtime: false
    artifact_extra_extensions: []
    artifact_include_globs: []
    artifact_exclude_globs: []
    max_iterations: 5
    use_hypotheses: false
    investigation_mode: autonomous
    poll_interval: 30
    timeout: 3600
provider_instance_url: https://www.openscientist.io
provider_job_id: 64fbdd76-6ec3-4026-a09b-d044f1038d01
provider_job_url: https://www.openscientist.io/job/64fbdd76-6ec3-4026-a09b-d044f1038d01
run_metadata:
  job_id: 64fbdd76-6ec3-4026-a09b-d044f1038d01
citation_count: 73
reference_validation:
  total_references: 87
  verified: 86
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.011
  quotes_checked: 46
  quotes_valid: 43
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:43060252
  - PMID:35483669
  - PMID:39639168
  relevance_assessed: 86
  on_topic: 69
  unresolved_references:
  - DOI:10.2823/858284
  needs_review: true
  validator_version: 0.8.0
artifact_count: 7
artifact_sources:
  openscientist_artifacts_zip: 7
artifacts:
- filename: final_report.html
  path: cell-painting-method-survey-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: cell-painting-method-survey-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: cell-painting-method-survey-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: cell-painting-method-survey-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: cell-painting-method-survey-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: cell-painting-method-survey-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: cell-painting-method-survey-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
---

## Question

# NAM method survey template

## The method under study

**Cell Painting**

Cell Painting is a widely used, openly published high-content imaging (HCI) assay that stains six cellular components (the nucleus, endoplasmic reticulum, nucleoli and cytoplasmic RNA, actin/Golgi/plasma membrane, mitochondria, and cytoplasm) with multiplexed fluorescent dyes and extracts roughly 1,500 morphological features per cell using automated image-analysis software such as CellProfiler. Because the assay is unbiased and does not require a predefined mechanistic hypothesis, Cell Painting can classify compounds by mechanism of action, flag off-target and cytotoxic effects, and support read-across between structurally related chemicals; the JUMP Cell Painting Consortium has generated one of the largest public image-based profiling datasets built on the method. HCI is a primary readout for many NAMs because it is non-perturbative to the system, sensitive to subtle phenotypes, and scales to thousands of conditions.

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

In scope: the Cell Painting assay and its direct descendants, meaning any
assay that stains several cellular compartments with a fixed dye panel and
turns the images into a morphological profile, in any cell system and with
any analysis method.

Out of scope: high-content imaging assays built around one or two targeted
markers; image-based profiling methods that do not derive from Cell Painting,
except where a paper compares them with it; and uses of the phrase "cell
painting" for other techniques, such as coating cells with targeting
molecules.

The method's claims in the working definition above are to be tested, not
assumed: that it classifies compounds by mechanism of action, that it flags
off-target and cytotoxic effects, that it supports read-across, and that it is
non-perturbative.

## The literature

OpenAlex, on 2026-12-02, held about 585 works with "cell painting" in the title or abstract and about 1,200 that cite the 2016 protocol paper. The literature is growing fast: 75 title-or-abstract works were published in 2023, 80 in 2024, 136 in 2025 and 202 in 2026. Weight the recent work accordingly, and say what changed in 2023 to 2026 that the earlier reviews do not cover.

Start from these papers, and go beyond them:

- Gustafsdottir SM, ... Shamji AF. Multiplex cytological profiling assay to
  measure diverse cellular states. PLoS ONE 2013. PMID:24312513,
  doi:10.1371/journal.pone.0080999. The assay before it was named.
- Bray MA, ... Carpenter AE. Cell Painting, a high-content image-based assay
  for morphological profiling using multiplexed fluorescent dyes. Nature
  Protocols 2016. PMID:27560178, doi:10.1038/nprot.2016.105. The protocol.
- Bray MA, ... Carpenter AE. A dataset of images and morphological profiles of
  30 000 small-molecule treatments using the Cell Painting assay. GigaScience
  2017. PMID:28327978, doi:10.1093/gigascience/giw014.
- Rohban MH, ... Carpenter AE. Systematic morphological profiling of human gene
  and allele function via Cell Painting. eLife 2017. PMID:28315521,
  doi:10.7554/elife.24060.
- Nyffeler J, ... Harrill J. Bioactivity screening of environmental chemicals
  using imaging-based high-throughput phenotypic profiling. Toxicology and
  Applied Pharmacology 2019. PMID:31899216, doi:10.1016/j.taap.2019.114876.
- Way GP, ... Carpenter AE. Morphology and gene expression profiling provide
  complementary information for mapping cell state. Cell Systems 2022.
  PMID:36395727, doi:10.1016/j.cels.2022.10.001.
- Cross-Zamirski J, ... Wang Y. Label-free prediction of cell painting from
  brightfield images. Scientific Reports 2022. PMID:35705591,
  doi:10.1038/s41598-022-12914-x.
- Cimini BA, ... Carpenter AE. Optimizing the Cell Painting assay for
  image-based profiling. Nature Protocols 2023. PMID:37344608,
  doi:10.1038/s41596-023-00840-9. The updated protocol.
- Chandrasekaran SN, et al. JUMP Cell Painting chemical dataset: morphological
  map of 115,796 compounds in human cells. bioRxiv 2023.
  doi:10.1101/2023.03.23.534023. A preprint.
- Nyffeler J, ... Harrill J. Application of Cell Painting for chemical hazard
  evaluation in support of screening-level chemical assessments. Toxicology
  and Applied Pharmacology 2023. PMID:37044265,
  doi:10.1016/j.taap.2023.116513.
- Seal S, ... Carpenter AE. Cell Painting: a decade of discovery and innovation
  in cellular imaging. Nature Methods 2024. PMID:39639168,
  doi:10.1038/s41592-024-02528-8. A review; use it to find papers.
- Ramezani M, ... Neal JT. A genome-wide atlas of human cell morphology. Nature
  Methods 2025. PMID:39870862, doi:10.1038/s41592-024-02537-7.
- Ringers C, ... Spjuth O. High-content morphological profiling by Cell
  Painting in 3D spheroids. Nature Communications 2026. PMID:42907469,
  doi:10.1038/s41467-026-78596-5.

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

- The 2013 multiplex cytological profiling assay, and the 2016 protocol that
  named it Cell Painting.
- The 2023 updated protocol.
- The JUMP Cell Painting Consortium's protocol and datasets.
- Cell Painting as used for chemical hazard screening, under the name
  high-throughput phenotypic profiling.
- Cell Painting in 3D spheroids.
- Cell Painting combined with pooled genetic perturbation.
- Cell Painting paired with gene expression profiling of the same
  perturbations.
- Prediction of Cell Painting images or profiles from label-free (brightfield)
  images.
Look in particular for variants not on this list: live-cell versions, panels
with more or different dyes, and use in primary cells, iPSC-derived cells,
co-cultures and organoids.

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

- Which uses of Cell Painting in toxicology and chemical safety have produced
  a point of departure or a hazard call that an agency used or evaluated, and
  which are still demonstrations?
- What is the evidence that a Cell Painting profile identifies a mechanism of
  action, as opposed to grouping compounds that look alike? Give the cases
  where the mechanism was confirmed by another method, and the cases where
  profile similarity misled.
- How well do profiles reproduce between laboratories, microscopes and cell
  lines? Give the numbers the inter-laboratory and batch-correction papers
  report.
- What does moving from 2D monolayers to 3D or more complex cell systems
  change in what the method can show?
- Has learned (deep-learning) feature extraction replaced hand-engineered
  features in practice, and what was gained or lost in interpretability?
- Which results obtained with Cell Painting describe a sequence of events from
  a chemical or genetic perturbation to a cellular outcome, well enough to be
  written as a mechanistic chain?
- Has Cell Painting been used to follow a mechanism across tissues, cell
  types or time, and not only within one cell type at one time point? Look
  for designs that profile one cell type early and a different cell type or
  tissue later; that expose a second cell type to what the first released
  (conditioned medium, co-culture, linked organ-on-chip compartments); or
  that profile cells exposed to serum, plasma or other circulating factors
  from a patient or a treated animal. For each, say whether the paper shows
  that an event in one tissue leads to an event in another, or only that
  both changed, and what carried the signal between them. If no study has
  done this, say so, and say what stands in the way.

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


## Output

# Cell Painting as a New Approach Methodology: a survey for a NAM registry

Every factual claim below carries a PMID or DOI. Every quote is an exact substring of its source and states whether it came from the abstract or the full text. Where no source was found, the report says so.

---

## Summary

Cell Painting is a terminal, destructive, six-dye assay imaged in five channels that resolves eight cellular components, and the supplied working definition is wrong on three points. The 2016 protocol states that it "multiplexes six fluorescent dyes, imaged in five channels, to reveal eight broadly relevant cellular components or organelles" ([PMID: 27560178](https://pubmed.ncbi.nlm.nih.gov/27560178/), abstract), not six components. The feature count is a property of the segmentation and feature-extraction software rather than of the assay: published counts run from 894 to over 4,000. The assay is not non-perturbative. Its numbered steps dose living cells with MitoTracker, incubate 30 minutes at 37 °C, then fix with paraformaldehyde and permeabilise with Triton X-100.

The method began as a seven-component assay in 2013 ([PMID: 24312513](https://pubmed.ncbi.nlm.nih.gov/24312513/)), was named and standardised in 2016, was re-specified in 2023 ([PMID: 37344608](https://pubmed.ncbi.nlm.nih.gov/37344608/)), and now has a 115,796-compound public reference dataset built across 12 laboratories ([PMID: 43060252](https://pubmed.ncbi.nlm.nih.gov/43060252/)). Since 2023 it has left U-2 OS for liver organoids, 3D spheroids, iPSC neural cells and macrophages, primary hepatocytes, fish gill cells, insect cells, parasites and microalgae, and its feature extraction has begun shifting from CellProfiler to self-supervised vision models.

Of the four claims the brief asked to test, read-across support is the best evidenced, and it works in the opposite direction to the one stated: structural fingerprints gave balanced accuracy 0.82 for close analogues, morphological profiles gave 0.72 for structurally different compounds ([PMID: 39513413](https://pubmed.ncbi.nlm.nih.gov/39513413/)). Mechanism-of-action classification is a triage filter with a measured ceiling. Across 115,796 compounds, nearest neighbours shared an annotated mechanism 21.2% of the time against 1.3% under label permutation, and sister-compound retrieval in the matched benchmark runs at 5-25% ([PMID: 38594452](https://pubmed.ncbi.nlm.nih.gov/38594452/)). Profile similarity can track bulk physicochemistry instead of target: a cluster of annotated drugs with unrelated targets was traced to lysosomotropic accumulation driven by pKa and logP ([PMID: 34214450](https://pubmed.ncbi.nlm.nih.gov/34214450/)). Flagging of cytotoxic and off-target effects holds in a weak form, and the authors who demonstrated it state that general approaches "remain elusive" ([PMID: 36914634](https://pubmed.ncbi.nlm.nih.gov/36914634/)).

The regulatory position is citation without adoption. EFSA names Cell Painting and high-throughput phenotypic profiling in a 2021 Scientific Opinion (doi:10.2903/j.efsa.2021.6970) and in its 2025 read-across guidance (doi:10.2903/j.efsa.2025.9586). Five ECHA reports searched in full mention it nowhere. One designed two-site inter-laboratory study exists, between the US EPA and Corteva Agriscience in HepaRG cells, where 94% of compound-category points of departure agreed within one order of magnitude while the phenotypic profiles reached a mean correlation of only 0.42 ([PMID: 41081626](https://pubmed.ncbi.nlm.nih.gov/41081626/)). There is no OECD Test Guideline, no formal validation under EURL ECVAM rules, and no AOP-Wiki Adverse Outcome Pathway or Key Event that cites the method.

---

## 1. Variants and versions

The classification rule, stated so that no decision is silent: a variant is **its own system** if the cytochemistry changed (different dyes, a different number of dyes, added or removed stains, destaining and restaining, a non-fixed preparation, or sample preparation that alters what the dyes reach, such as clearing). It is **the same method relocated** if only the cell system, imaging settings, segmentation parameters or downstream analysis changed. The rule comes from the method's own literature. Willis et al. 2020, after moving the assay across six human cell lines, state: "We found it necessary to optimize image acquisition settings and cell segmentation parameters for each cell type, but did not adjust the cytochemistry protocol" ([PMID: 32546035](https://pubmed.ncbi.nlm.nih.gov/32546035/), abstract). That sentence draws the line the authors themselves treat as the boundary of the assay.

### Table 1. Variants

| Variant | What it changes | Introducing paper | Cell systems | Main users | Own system or not, and why |
|---|---|---|---|---|---|
| Multiplex cytological profiling (the unnamed precursor) | Six dyes resolving seven components. "The assay detects seven major cellular components." | Gustafsdottir 2013, [PMID: 24312513](https://pubmed.ncbi.nlm.nih.gov/24312513/) | U-2 OS | Broad Institute | Precursor. The 2016 protocol is this assay with one more resolved component and a name. |
| Cell Painting, 2016 protocol | The reference definition: six dyes, five channels, eight components, "∼1,500 morphological features" | Bray 2016, [PMID: 27560178](https://pubmed.ncbi.nlm.nih.gov/27560178/) | U-2 OS, A549 | Broad Institute and everyone downstream | The baseline. |
| Cell Painting, 2023 protocol ("version 3") | Re-specified reagents, imaging and QC; "two vendors' dyes work equivalently well" | Cimini 2023, [PMID: 37344608](https://pubmed.ncbi.nlm.nih.gov/37344608/) | U-2 OS and others | Broad, JUMP partners | Same system, re-specified. Dye identities and channel count unchanged. |
| JUMP Cell Painting Consortium protocol and datasets | Harmonised protocol at 12 sites by 18 partners, matched chemical and genetic arms | Chandrasekaran 2026, [PMID: 43060252](https://pubmed.ncbi.nlm.nih.gov/43060252/); genetic arm [PMID: 40775081](https://pubmed.ncbi.nlm.nih.gov/40775081/) | U-2 OS, A549 | 18 industry and non-profit partners | Same system at scale. The contribution is the reference data and the cross-site design. |
| HTPP (high-throughput phenotypic profiling) | Same cytochemistry; concentration-response design; PAC and BMC potency output; reverse dosimetry to AED | Nyffeler 2019, [PMID: 31899216](https://pubmed.ncbi.nlm.nih.gov/31899216/) | U-2 OS, HepaRG, RTgill-W1, hNP1 | US EPA, Corteva, Bayer | Same system with a toxicological analysis layer. The wet lab is Cell Painting; the output is a point of departure. |
| Cell Painting in 3D spheroids | Tissue clearing, depth-resolved imaging, on-the-fly focusing | Ringers 2026, [PMID: 42907469](https://pubmed.ncbi.nlm.nih.gov/42907469/) | Tumour spheroids | Spjuth group, Uppsala | Own system. Clearing is sample preparation that changes what the dyes reach. |
| PERISCOPE (pooled optical screening) | De-stainable dye panel plus in situ sequencing of perturbation barcodes in the same cells | Ramezani 2025, [PMID: 39870862](https://pubmed.ncbi.nlm.nih.gov/39870862/); preprint [PMID: 37609130](https://pubmed.ncbi.nlm.nih.gov/37609130/) | HeLa, >30 million cells | Broad, Neal group | Own system. Destainable chemistry plus a sequencing readout in the same wells. |
| Cell Painting PLUS | Iterative staining, elution and re-staining: "seven fluorescent dyes enable multiplexed analysis of nine cellular compartments"; 894 features | von Coburg 2025, [PMID: 40274798](https://pubmed.ncbi.nlm.nih.gov/40274798/); protocol [PMID: 42037520](https://pubmed.ncbi.nlm.nih.gov/42037520/) | HepaRG, RPTEC/TERT1 | BfR, RISK-HUNT3R partners | Own system. Different dye count, different compartment count, different staining cycle. |
| NeuroPainting | Panel and pipeline optimised for neural morphology; "over 4000 features" | Combined phenomics and transcriptomics 2025, [PMID: 40634302](https://pubmed.ncbi.nlm.nih.gov/40634302/) | iPSC neurons, neural progenitors, astrocytes | Broad and collaborators | Own system, on the authors' own naming and the stated optimisation of the panel for neural cells. |
| Live Cell Painting / ChromaLIVE | A single non-toxic dye read multiparametrically in living, unwashed cells | Cottet 2023, [PMID: 39492484](https://pubmed.ncbi.nlm.nih.gov/39492484/) | Multiple | Several | Own system. Live-cell chemistry, no fixation, no permeabilisation. |
| Dye-substitution panels | MitoBrilliant for MitoTracker, Phenovue phalloidin 400LS, ChromaLive | Sivagurunathan 2025, [PMID: 40885286](https://pubmed.ncbi.nlm.nih.gov/40885286/) | U2OS, 90 compounds | Broad | Split. Fixed-dye swaps are the same system ("minimal impact on assay performance"); the live dye is its own system. |
| Gasdermin-D-modified panel | Adds a targeted protein marker to the untargeted panel | Lippincott 2025, [PMID: 40202832](https://pubmed.ncbi.nlm.nih.gov/40202832/) | Human PBMCs | Broad | Own system. Panel composition changed, and a targeted marker changes what the profile means. |
| Parasite painting | Panel adapted to Trypanosoma cruzi life stages | 2026, [PMID: 42155335](https://pubmed.ncbi.nlm.nih.gov/42155335/) | T. cruzi amastigotes and trypomastigotes | Drug discovery groups | Own system. Non-human organism with different organelles, requiring panel adaptation. |
| Microalgal cell painting | Chloroplast staining; supervised classifier benchmarked against ISO 8692:2012 | 2026, [PMID: 42860082](https://pubmed.ncbi.nlm.nih.gov/42860082/) | Microalgae, 578 wastewater samples | Chinese wastewater groups | Own system. Photosynthetic organism, different compartments, different panel. |
| RTgill-W1 adaptation | Rainbow trout gill line, run beside a miniaturised OECD TG 249 assay | Nyffeler 2025, [PMID: 39937625](https://pubmed.ncbi.nlm.nih.gov/39937625/) | RTgill-W1 | US EPA | Provisionally the same system relocated. The abstract says the assay "was adapted for use in RTgill-W1 cells" without specifying whether the cytochemistry changed. Unresolved: see limitations. |
| Insect cell painting | Panel adapted to Sf9 cells | 2024, [PMID: 39084786](https://pubmed.ncbi.nlm.nih.gov/39084786/) | Spodoptera frugiperda Sf9 | Bayer Crop Science | Own system. Non-mammalian cells requiring panel adaptation. |
| Patient-derived liver organoids | Organoid format with dosimetry anchoring | 2026, [PMID: 42856423](https://pubmed.ncbi.nlm.nih.gov/42856423/) | Organoids from 6 DILI patients and 1 healthy donor | Pharma and academic | Same system relocated. The cell system changed; no cytochemistry change is reported. |
| Primary human hepatocytes | Metabolically competent primary cells | 2026, [PMID: 42999173](https://pubmed.ncbi.nlm.nih.gov/42999173/); also [PMID: 39896617](https://pubmed.ncbi.nlm.nih.gov/39896617/) | PHH | NIEHS, Broad | Same system relocated. |
| iPSC-derived macrophages and microglia | Immune cell systems | [PMID: 42653284](https://pubmed.ncbi.nlm.nih.gov/42653284/), [PMID: 42491669](https://pubmed.ncbi.nlm.nih.gov/42491669/) | iPSC and blood monocyte-derived | Several | Same system relocated. |
| Human neural progenitors (DNT screening) | Developmental neurotoxicity format | 2022, [PMID: 35295155](https://pubmed.ncbi.nlm.nih.gov/35295155/) | hNP1 | US EPA | Same system relocated. |
| Activated-state Cell Painting | PMA co-treatment to expose "phenotypic dark space" | Zietek 2026, [PMID: 42733011](https://pubmed.ncbi.nlm.nih.gov/42733011/) | A549, 8,387 compounds | Several | Same panel, altered biological state. A screening design, not a new assay. |
| Paired morphology and transcriptomics | Same cells, same compounds, two readouts | Way 2022, [PMID: 36395727](https://pubmed.ncbi.nlm.nih.gov/36395727/) | A549 | Broad | Not a variant. An experimental design pairing two assays. |
| Deep-learning segmentation (U-Net in IKOSA) | Replaces CellProfiler object detection, keeps hand-engineered features: "3664 morphological descriptors" | Zováthi 2026, [PMID: 42042522](https://pubmed.ncbi.nlm.nih.gov/42042522/) | Any | KML Vision and partners | Same system, analysed differently. But the feature space must be recorded. |
| Learned feature extraction (DINO, DINOv2, MICON, OpenPhenom, uniDINO, CytoSummaryNet, SwinV2) | Replaces hand-engineered features or the aggregation step. Wet lab unchanged | [PMID: 42957788](https://pubmed.ncbi.nlm.nih.gov/42957788/), [PMID: 39929956](https://pubmed.ncbi.nlm.nih.gov/39929956/), [PMID: 42525712](https://pubmed.ncbi.nlm.nih.gov/42525712/), [PMID: 39527652](https://pubmed.ncbi.nlm.nih.gov/39527652/), [PMID: 39175778](https://pubmed.ncbi.nlm.nih.gov/39175778/) | Any | Many | Same system, analysed differently. The feature space is part of the method definition: different models recover different mechanisms from identical images ([PMID: 42450000](https://pubmed.ncbi.nlm.nih.gov/42450000/)). |
| Label-free prediction from brightfield | No dyes applied; the five channels are predicted | Cross-Zamirski 2022, [PMID: 35705591](https://pubmed.ncbi.nlm.nih.gov/35705591/) | Multiple | AstraZeneca, Cambridge | Not a variant of the assay. A prediction method trained on Cell Painting data, with feature-level fidelity of r = 0.45. |

Bacterial cytological profiling is a separate lineage and is out of scope. The 2026 review of that field proposes "a framework for 'BCP v1.0'" informed by lessons from the Cell Painting assay ([PMID: 42563577](https://pubmed.ncbi.nlm.nih.gov/42563577/), abstract), which is an acknowledgement of borrowing rather than descent.

---

## 2. How the method has changed over time

{{figure:plot_1.png|caption=Timeline of the Cell Painting protocol lineage and its variants, 2013 to 2026, in four lanes: protocol lineage, wet-lab assay variants, analysis and feature extraction, and toxicology and hazard screening. Each entry carries the quantitative claim the paper reports.}}

### Table 2. Dated sequence of changes

| Year | Paper | What changed | What it improved, in the paper's own words and numbers | Which earlier limitation it removed |
|---|---|---|---|---|
| 2013 | Gustafsdottir, [PMID: 24312513](https://pubmed.ncbi.nlm.nih.gov/24312513/) | First multiplexed cytological profiling panel | "The assay detects seven major cellular components." | Established that one stain set can report many compartments at once |
| 2016 | Bray, [PMID: 27560178](https://pubmed.ncbi.nlm.nih.gov/27560178/) | The named protocol: six dyes, five channels, eight components | "measures ∼1,500 morphological features" | Gave a transferable, published standard operating procedure |
| 2017 | Bray, doi:10.1093/gigascience/giw014 | 30,000-compound public image and profile set | Released raw images together with profiles | Removed the absence of a public benchmark dataset |
| 2017 | Rohban, [PMID: 28315521](https://pubmed.ncbi.nlm.nih.gov/28315521/) | Overexpression of 220 genes and alleles | "50% of the 220 tested genes yielded detectable morphological profiles, which grouped into biologically meaningful gene clusters" | Extended the method from compounds to gene function |
| 2019 | Nyffeler, [PMID: 31899216](https://pubmed.ncbi.nlm.nih.gov/31899216/) | Concentration-response on 462 ToxCast chemicals, with reverse dosimetry | "In many instances (68%), the HTPP-derived AEDs were either more conservative than or comparable to the in vivo effect values." | Turned a clustering tool into a potency-estimating assay |
| 2020 | Willis, [PMID: 32546035](https://pubmed.ncbi.nlm.nih.gov/32546035/) | Six human cell lines | "necessary to optimize image acquisition settings and cell segmentation parameters for each cell type, but did not adjust the cytochemistry protocol" | Removed the restriction to U-2 OS |
| 2021 | Way, doi:10.1091/mbc.E20-12-0784 | Predicting orthogonal cell-health readouts from profiles | Reports that "DNA damage in polynuclear cells and percentage of cells in late mitosis could not be predicted better than random" (full text) | Named specific phenotypes the reagents miss |
| 2022 | Way, [PMID: 36395727](https://pubmed.ncbi.nlm.nih.gov/36395727/) | Paired L1000 and Cell Painting, 1,327 compounds, six doses, A549 | "more reproducible and show more diversity but measure fewer distinct groups of features" | Quantified what morphology captures relative to transcriptomics |
| 2022 | Cross-Zamirski, [PMID: 35705591](https://pubmed.ncbi.nlm.nih.gov/35705591/) | Predicting all five channels from brightfield | "mean Pearson correlation coefficient of the predicted images across all channels is 0.84"; at feature level "0.45" | Opened label-free profiling, and measured its own limit |
| 2023 | Cimini, [PMID: 37344608](https://pubmed.ncbi.nlm.nih.gov/37344608/) | Updated protocol (version 3) | "The assay gives very robust outputs despite various changes to the protocol, and two vendors' dyes work equivalently well." | Removed reagent-source dependence |
| 2023 | Dahlin, [PMID: 36914634](https://pubmed.ncbi.nlm.nih.gov/36914634/) | 218 cytotoxic and nuisance reference compounds in concentration-response | "A diversity of compounds that cause cellular damage produces bioactive cell painting morphologies" | Provided a cytotoxicity and nuisance reference set |
| 2023 | Tromans-Coia, [PMID: 37789738](https://pubmed.ncbi.nlm.nih.gov/37789738/) | Same JUMP-MOA plates on five microscope vendors' systems | Title: *Assessing the performance of the Cell Painting assay across different imaging systems* | Begins to separate instrument variation from laboratory variation |
| 2023 | Nyffeler, [PMID: 37044265](https://pubmed.ncbi.nlm.nih.gov/37044265/) | 1,201 ToxCast chemicals, a PAC per chemical | PACs "tended to be higher than lower bound potency values estimated from a broad collection of targeted high-throughput assays, but lower than the threshold for cytotoxicity"; "AEDs for 18/412 chemicals overlapped with predicted human exposures." | Scaled hazard screening to a regulatory inventory |
| 2024 | Arevalo, [PMID: 39095341](https://pubmed.ncbi.nlm.nih.gov/39095341/) | Benchmark of ten scRNA-seq batch-correction methods on JUMP data | "Harmony and Seurat RPCA are noteworthy, consistently ranking among the top three methods for all tested scenarios while maintaining computational efficiency" | Answered the 2016 statement that cross-experiment protocols "have not yet been developed" |
| 2024 | Chandrasekaran (CPJUMP1), [PMID: 38594452](https://pubmed.ncbi.nlm.nih.gov/38594452/) | Matched chemical and genetic perturbation resource | "identifying matches between chemical and genetic perturbations is a challenging task" | Created the benchmark that measures the mechanism ceiling |
| 2024 | Camilleri, [PMID: 39513413](https://pubmed.ncbi.nlm.nih.gov/39513413/) | Read-across against rat acute oral LD50 | Structure 0.82 for close analogues; morphology 0.72 "when the compounds to be classified were structurally different from those in the training set" | Defined where morphological read-across adds value |
| 2024 | Bundy, [PMID: 39159848](https://pubmed.ncbi.nlm.nih.gov/39159848/) | HTTr on the same 1,201 chemicals in the same cell line | "modest agreement (R2 = 0.55) with existing phenotype altering concentrations" | Calibrated two NAMs against each other |
| 2025 | Ramezani, [PMID: 39870862](https://pubmed.ncbi.nlm.nih.gov/39870862/) | Genome-wide pooled optical screen | Identified TMEM251/LYSET as "a Golgi-resident transmembrane protein essential for mannose-6-phosphate-dependent trafficking of lysosomal enzymes" | Removed the arrayed-format limit on genetic screens |
| 2025 | Sherer, [PMID: 41081626](https://pubmed.ncbi.nlm.nih.gov/41081626/) | Designed two-site study, US EPA and Corteva, HepaRG, 20-23 reference chemicals | "The percentage of compound-category combination PACs within ±1 log10 was 94% (331 of 354)" (full text); profiles reached "a mean correlation of 0.42" | Removed the absence of inter-laboratory evidence |
| 2025 | Sivagurunathan, [PMID: 40885286](https://pubmed.ncbi.nlm.nih.gov/40885286/) | Dye substitutions tested head to head | "individual dye substitutions within the standard Cell Painting panel had minimal impact on assay performance, the live cell dye exhibited distinct performance profiles across different compound classes" | Separated safe swaps from consequential ones |
| 2025 | Chandrasekaran (genetic arm), [PMID: 40775081](https://pubmed.ncbi.nlm.nih.gov/40775081/) | 15,243 human genes | "overexpressing 12,609 genes ... and knocking out 7,975 genes" | Made a genome-scale morphological reference public |
| 2026 | Chandrasekaran (chemical arm), [PMID: 43060252](https://pubmed.ncbi.nlm.nih.gov/43060252/) | 115,796 compounds across 12 laboratories | "more than 15% of compounds show statistically significant phenotypic activity, reproducibility drops only 34% versus single-laboratory data" | Produced the only multi-laboratory reproducibility figure |
| 2026 | Ringers, [PMID: 42907469](https://pubmed.ncbi.nlm.nih.gov/42907469/) | Cleared 3D spheroids imaged at single-cell depth | 5-fluorouracil and olaparib, "nearly indistinguishable in 2D monolayers, diverged in spheroids" | Removed the 2D-only restriction |
| 2026 | Abdelmoula, [PMID: 42957788](https://pubmed.ncbi.nlm.nih.gov/42957788/) | Self-supervised foundation models pretrained on JUMP | "31-37% gains in site-averaged mean average precision for mechanism-of-action retrieval on EU-OPENSCREEN Bioactives (2,464 compounds)" | Displaced CellProfiler as the default best feature space on retrieval benchmarks |
| 2026 | Lavrinenko, [PMID: 43091947](https://pubmed.ncbi.nlm.nih.gov/43091947/) | Combined 48 h and 8 day exposure windows | Silhouette score of the modal partition 0.360 against 0.227 and 0.292 for single windows, p = 0.002 | Partly addresses the single-endpoint limitation, at the cost of extra plates |

### Limitations still stated as unsolved

Two of the four limitations stated in the 2016 protocol remain open in 2026. The first is that "certain biological processes may simply not yield any relevant discernible morphological phenotypes, given the experimental conditions used (stains, cell type, time point, etc)" (full text), which Cimini 2023 restates with a number: Cell Painting "will not be able to detect every phenotype-previous work found phenotypes for 50% of overexpressed genes" (full text). The second is cross-experiment analysis, where the 2016 text says "Protocols for such cases have not yet been developed" (full text). Batch-correction methods now exist, yet Arevalo 2024 opens by stating that "batch effects severely limit community-wide efforts to integrate and interpret image-based profiling data collected across different laboratories and equipment".

Three further limitations are stated in 2025 and 2026 work. Phenotypic distinctiveness, telling one active compound from another rather than from DMSO, "proved challenging for all dye sets" tested ([PMID: 40885286](https://pubmed.ncbi.nlm.nih.gov/40885286/)). The single fixed endpoint gives unstable clustering for slowly developing responses ([PMID: 43091947](https://pubmed.ncbi.nlm.nih.gov/43091947/)). Mechanistic resolution is thin: in a 313-chemical renal study, "CPP often showed high sensitivity primarily at the organelle level providing limited mechanistic insight for chemical grouping" ([PMID: 42965598](https://pubmed.ncbi.nlm.nih.gov/42965598/)).

---

## 3. Who develops and uses it

<i class="fa-solid fa-book-open"></i> **Broad Institute (Carpenter, Singh, Cimini, Way, Chandrasekaran, Caicedo, Weisbart).** A sustained series on one variant, and the strongest candidate for reading one group's papers in order. It produced the 2013 precursor, the 2016 protocol, the 2017 public dataset, the 2017 gene-function screen, the 2023 updated protocol, the 2023 cytotoxicity reference set, the dye-substitution benchmark, the batch-correction benchmark, the JUMP datasets, and the whole software stack: CellProfiler, Pycytominer, CytoTable and the Cell Painting Gallery.

**JUMP Cell Painting Consortium.** 18 industry and non-profit partners, 12 data-generating laboratories, 1.53 billion single-cell profiles for 115,796 compounds plus a 15,243-gene companion arm ([PMID: 43060252](https://pubmed.ncbi.nlm.nih.gov/43060252/), [PMID: 40775081](https://pubmed.ncbi.nlm.nih.gov/40775081/)).

<i class="fa-solid fa-book-open"></i> **US EPA Center for Computational Toxicology and Exposure (Harrill, Nyffeler, Villeneuve, Patlewicz, Bundy).** A second sustained series, on the HTPP variant, running 2019 to 2025: bioactivity screening of 462 ToxCast chemicals, seeding-density harmonisation with HTTr, the 1,201-chemical screen, retinoic acid mechanism anchoring, the RTgill-W1 fish adaptation benchmarked against OECD TG 249, the 6PPD-quinone assessment, and the two-site HepaRG study with Corteva. This is the group that converts profiles into points of departure a regulator could use.

**Corteva Agriscience.** Site 2 of the only designed two-site study ([PMID: 41081626](https://pubmed.ncbi.nlm.nih.gov/41081626/)).

**German Federal Institute for Risk Assessment (BfR) and RISK-HUNT3R partners.** Developed Cell Painting PLUS and applied it inside the Alternative Safety Profiling Algorithm read-across workflow ([PMID: 40274798](https://pubmed.ncbi.nlm.nih.gov/40274798/), [PMID: 42814138](https://pubmed.ncbi.nlm.nih.gov/42814138/), [PMID: 41479047](https://pubmed.ncbi.nlm.nih.gov/41479047/)).

**Bayer Crop Science.** Read-across for rat acute oral toxicity ([PMID: 39513413](https://pubmed.ncbi.nlm.nih.gov/39513413/)) and the Sf9 insect-cell adaptation ([PMID: 39084786](https://pubmed.ncbi.nlm.nih.gov/39084786/)).

**AstraZeneca and the University of Cambridge.** Label-free prediction of Cell Painting channels from brightfield ([PMID: 35705591](https://pubmed.ncbi.nlm.nih.gov/35705591/)).

**Max Planck Dortmund (Waldmann, Ziegler, Schneidewind).** Morphological profiling for mode-of-action discovery and pseudo-natural product libraries, including the two papers that document where profile similarity misleads ([PMID: 32618075](https://pubmed.ncbi.nlm.nih.gov/32618075/), [PMID: 34214450](https://pubmed.ncbi.nlm.nih.gov/34214450/)).

**Uppsala University (Spjuth).** 3D spheroid Cell Painting with tissue clearing ([PMID: 42907469](https://pubmed.ncbi.nlm.nih.gov/42907469/)).

**OASIS Consortium.** Combines transcriptomics, proteomics and Cell Painting with internal exposure estimates for next-generation risk assessment, with the liver as the first use case ([PMID: 40971841](https://pubmed.ncbi.nlm.nih.gov/40971841/)).

**EFSA** cites the method in two documents, described in section 4. **ECHA** does not, across five reports searched in full.

---

## 4. What it is used for

### Table 3. Contexts of use

| Use | Variant | Cell systems and perturbations | Evidence | Regulatory, guideline or validation contact |
|---|---|---|---|---|
| Chemical hazard screening and potency estimation | HTPP | U-2 OS, HepaRG, RTgill-W1; 462 then 1,201 ToxCast chemicals in concentration-response | "In many instances (68%), the HTPP-derived AEDs were either more conservative than or comparable to the in vivo effect values." ([PMID: 31899216](https://pubmed.ncbi.nlm.nih.gov/31899216/), abstract) | EFSA Scientific Opinion doi:10.2903/j.efsa.2021.6970 names "imaging-based (cell painting) phenotypic profiling". No OECD TG. |
| Read-across | Cell Painting, Cell Painting PLUS | U2OS, HepaRG, primary human hepatocytes; agrochemicals and conazoles | "when the compounds to be classified were structurally different from those in the training set, the morphological profiles were more predictive (balanced accuracy of 0.72)" ([PMID: 39513413](https://pubmed.ncbi.nlm.nih.gov/39513413/), abstract) | EFSA read-across guidance doi:10.2903/j.efsa.2025.9586 names HTPP as a generalisable data stream |
| Compound mechanism-of-action triage | Cell Painting v1 and v3, JUMP | U-2 OS, A549, OVCAR-3; up to 115,796 compounds | "nearest-neighbor compounds had the same MOA at a 16-fold higher rate than expected by chance (Figure 2B, 21.2% observed versus 1.3% under label permutation)" ([PMID: 43060252](https://pubmed.ncbi.nlm.nih.gov/43060252/), full text) | None |
| Functional genomics | PERISCOPE, ORF and CRISPR arms | HeLa, U-2 OS; >20,000 gene knockouts, 12,609 overexpressions | "we identify the poorly characterized disease-associated TMEM251/LYSET as a Golgi-resident transmembrane protein essential for mannose-6-phosphate-dependent trafficking of lysosomal enzymes" ([PMID: 39870862](https://pubmed.ncbi.nlm.nih.gov/39870862/), abstract) | None |
| Cytotoxicity and nuisance-compound flagging | Cell Painting v3 | U-2 OS; 218 reference compounds | "A diversity of compounds that cause cellular damage produces bioactive cell painting morphologies, including cytoskeletal poisons, genotoxins, nonspecific electrophiles, and redox-active compounds." ([PMID: 36914634](https://pubmed.ncbi.nlm.nih.gov/36914634/), abstract) | None |
| Hepatotoxicity hazard identification | Organoid Cell Painting | Patient-derived liver organoids; 54 hepatotoxicants, 20 controls | Compound-level "AUROCs of 0.88 (95% CI 0.86-0.90) to 0.91"; points of departure "within 100-fold of clinical Cmax for 60 of 66" ([PMID: 42856423](https://pubmed.ncbi.nlm.nih.gov/42856423/), abstract) | None |
| Disease modelling | NeuroPainting | iPSC neurons, progenitors, astrocytes; 22q11.2 deletion | "mitochondrial disruption, altered endoplasmic reticulum organization, and cytoskeletal changes" ([PMID: 40634302](https://pubmed.ncbi.nlm.nih.gov/40634302/), abstract) | None |
| Ecotoxicology | RTgill-W1 adaptation | Rainbow trout gill cells; 6PPD and 6PPD-quinone among others | "The CP assay was more sensitive than either cell viability assay ... and phenotype altering concentrations (PACs) were lower than concentrations that decreased cell viability." ([PMID: 39937625](https://pubmed.ncbi.nlm.nih.gov/39937625/), abstract) | OECD TG 249 run as the comparator assay in the same study |
| Whole-effluent toxicity | Microalgal cell painting | Microalgae; 578 wastewater samples | Increases "testing throughput by ∼21.7-fold" and reduces "testing time by ∼67.5%" ([PMID: 42860082](https://pubmed.ncbi.nlm.nih.gov/42860082/), abstract) | Benchmarked against ISO 8692:2012 |
| Antiviral drug repurposing | Cell Painting v3 | Infected host cells; 5,275 compounds | "After deprioritization of confounding phospholipidosis, we present 74 hit candidates" ([PMID: 42472122](https://pubmed.ncbi.nlm.nih.gov/42472122/), abstract) | None |

### Regulatory and guideline documents that name the method

EFSA PPR Panel Scientific Opinion on comparative in vitro metabolism studies (doi:10.2903/j.efsa.2021.6970, adopted 23 December 2021) lists "imaging-based (cell painting) phenotypic profiling (Hussain et al., 2020; Nyffeler et al., 2020)" among example NAM panels. EFSA Guidance on the use of read-across for chemical safety assessment in food and feed (doi:10.2903/j.efsa.2025.9586, adopted 2 July 2025) states that "The approach is generalisable to consider other types of high-throughput data such as high-throughput transcriptomics data (HTTr) or high-throughput phenotypic profiling (HTPP) (Tate et al., 2021)". The EFSA NAM Roadmap EN-7341 (doi:10.2903/sp.efsa.2022.EN-7341) lists Bray et al. 2017 in its references.

ECHA: zero hits for "Cell Painting", HTPP, phenotypic, morphological or high-content across five text-searched reports, namely the 2023 NAM Workshop report (ECHA-23-R-09-EN), Key Areas of Regulatory Challenge June 2024 (doi:10.2823/858284) and May 2025 (ECHA-25-R-04-EN), and the Article 117(3) reports on alternatives to animal testing under REACH (ECHA-23-R-07-EN and ECHA-26-R-05-EN). The nearest ECHA-linked mention is a journal report of the EPAA NAMs User Forum held at ECHA Helsinki on 30-31 October 2024, co-authored by ECHA staff (doi:10.1016/j.yrtph.2025.105980): "Tier 1 assessment used a variety of high-throughput in vitro assays including CALUX, cell painting, etc."

### Has been proposed for, against has been shown to

<i class="fa-solid fa-circle-check"></i> **Shown to:** produce concentration-response points of departure in several cell systems; detect bioactivity below cytotoxicity; separate selective from non-selective compounds within a studied chemotype; group compounds by mechanism at 16-fold above chance; assign function to uncharacterised genes at genome scale; add predictive value to read-across for structurally novel chemicals; separate drug responses in 3D that 2D cannot.

<i class="fa-solid fa-circle-question"></i> **Proposed for, not yet shown:** replacing a guideline animal test; serving as a stand-alone mechanism identifier; supporting a published regulatory decision; following a mechanism across tissues or time.

---

## 5. What it has established

### Finding 1: gene function discovered and confirmed transcriptionally in the same paper

Rohban 2017 profiled 220 cDNA constructs in U-2 OS: "50% of the 220 tested genes yielded detectable morphological profiles, which grouped into biologically meaningful gene clusters consistent with known functional annotation (e.g., the RAS-RAF-MEK-ERK cascade)". The new claim was that "This unbiased morphologic map of gene function revealed TRAF2/c-REL negative regulation of YAP1/WWTR1-responsive pathways. We confirmed this discovery of functional connectivity between the NF-κB pathway and Hippo pathway effectors at the transcriptional level" ([PMID: 28315521](https://pubmed.ncbi.nlm.nih.gov/28315521/), abstract). <i class="fa-solid fa-circle-check"></i> Orthogonal confirmation, in the same paper.

### Finding 2: TMEM251/LYSET assigned a trafficking function

PERISCOPE, with over 20,000 single-gene CRISPR-Cas9 knockouts across more than 30 million cells, identified "the poorly characterized disease-associated TMEM251/LYSET as a Golgi-resident transmembrane protein essential for mannose-6-phosphate-dependent trafficking of lysosomal enzymes" ([PMID: 39870862](https://pubmed.ncbi.nlm.nih.gov/39870862/), abstract). The morphological phenotype flagged the gene; the functional assignment rests on the trafficking work reported with it. <i class="fa-solid fa-circle-check"></i>

### Finding 3: two drugs diverge in 3D that are indistinguishable in 2D

Ringers 2026 profiled 52 drugs in cleared spheroids: "the effect of two drugs, 5-fluorouracil and olaparib, nearly indistinguishable in 2D monolayers, diverged in spheroids. This finding was then corroborated by DNA-damage, cell-cycle, and gene-expression assays" ([PMID: 42907469](https://pubmed.ncbi.nlm.nih.gov/42907469/), abstract). <i class="fa-solid fa-circle-check"></i> Three orthogonal assays, in the same paper.

### Finding 4: the retinoic acid pathway has a characteristic phenotype, confirmed by antagonist rescue

All-trans retinoic acid produced phenotypic changes "highly similar to other retinoic acid receptor activators (AM580, arotinoid acid) and some retinoid X receptor activators (bexarotene, methoprene acid)", concurrent with RARB autoregulation, and "Both effects were prevented by pre-treatment of U-2 OS cells with pharmacological antagonists of their respective receptors" ([PMID: 35483669](https://pubmed.ncbi.nlm.nih.gov/35483669/), abstract). <i class="fa-solid fa-circle-check"></i>

### Finding 5: morphology and transcription are partly separate measurement spaces

With 1,327 compounds at six doses in A549 profiled by both L1000 and Cell Painting, "Cell Painting profiles from compound perturbations are more reproducible and show more diversity but measure fewer distinct groups of features" and the two assays "provide a partially shared but also a complementary view of drug mechanisms" ([PMID: 36395727](https://pubmed.ncbi.nlm.nih.gov/36395727/), abstract). Independent calibration: transcriptomic and phenotypic points of departure in the same cell line agree at R2 = 0.55 ([PMID: 39159848](https://pubmed.ncbi.nlm.nih.gov/39159848/)).

### Mechanistic chains, with evidence for each step

Each chain is written from the evidence alone. AOP-Wiki coverage is assessed afterwards, as a separate list, and no chain has been revised to fit an existing pathway.

**Chain A. TRAF2/c-REL to Hippo effector activity**

```dot
digraph chainA {
  rankdir=TB;
  node [shape=box, fontsize=10];
  a [label="TRAF2 or c-REL\noverexpression"];
  b [label="Morphological profile\nanti-correlated with the\nYAP1/WWTR1 profile"];
  c [label="Negative regulation of\nYAP1/WWTR1-responsive\npathways"];
  d [label="Confirmed at the\ntranscriptional level"];
  a -> b -> c -> d;
}
```

Step evidence, all from [PMID: 28315521](https://pubmed.ncbi.nlm.nih.gov/28315521/): 220 constructs overexpressed in U-2 OS, 50% giving detectable profiles; profile anti-correlation between the two gene sets; transcriptional confirmation of the connectivity.

**Chain B. TMEM251/LYSET to lysosomal enzyme delivery**

```dot
digraph chainB {
  rankdir=TB;
  node [shape=box, fontsize=10];
  a [label="TMEM251 CRISPR\nknockout"];
  b [label="Loss of a Golgi-resident\ntransmembrane function"];
  c [label="Failure of mannose-6-phosphate\ndependent trafficking"];
  d [label="Altered delivery of\nlysosomal enzymes"];
  e [label="Morphological phenotype\nthat flagged the gene"];
  a -> b -> c -> d -> e;
}
```

Step evidence from [PMID: 39870862](https://pubmed.ncbi.nlm.nih.gov/39870862/): a genome-wide pooled optical screen over >30 million cells; the Golgi localisation and the M6P-dependence are stated in the abstract as the paper's identification.

**Chain C. Lysosomotropic physicochemistry to a false mechanism cluster**

```dot
digraph chainC {
  rankdir=LR;
  node [shape=box, fontsize=10];
  a [label="Weak base,\nhigh logP"];
  b [label="Protonation and\naccumulation in lysosomes"];
  c [label="Increase in\nlysosomal pH"];
  d [label="Disturbed cholesterol\nhomeostasis and localization"];
  e [label="Tight morphological cluster\nof drugs with unrelated targets"];
  f [label="Mechanism misassignment\nif read as a shared target"];
  a -> b -> c -> d -> e;
  e -> f [style=dashed];
}
```

Step evidence: cluster members "alter cholesterol homeostasis and localization due to their physicochemical properties that lead to protonation and accumulation in lysosomes, an increase in lysosomal pH, and a disturbed cholesterol homeostasis", and the study "links regulation of genes or proteins involved in cholesterol synthesis or trafficking to physicochemical properties rather than to nominal targets" ([PMID: 34214450](https://pubmed.ncbi.nlm.nih.gov/34214450/), abstract). The earlier paper states the generalisation: "This cluster is based on a shared mode of action and not on a shared target" ([PMID: 32618075](https://pubmed.ncbi.nlm.nih.gov/32618075/), abstract). The dashed step is the inferential risk, corroborated by a 2026 screen that had to remove the confounder before reporting hits ([PMID: 42472122](https://pubmed.ncbi.nlm.nih.gov/42472122/)).

**Chain D. Chemical exposure to an administered equivalent dose**

```dot
digraph chainD {
  rankdir=TB;
  node [shape=box, fontsize=10];
  a [label="Chemical exposure in\nconcentration-response"];
  b [label="Phenotype altering\nconcentration (PAC)"];
  c [label="Reverse dosimetry\n(IVIVE)"];
  d [label="Administered equivalent\ndose (AED)"];
  e [label="Comparison with predicted\nhuman exposure"];
  a -> b -> c -> d -> e;
}
```

Step evidence: PAC derivation and its placement relative to targeted assays and cytotoxicity ([PMID: 37044265](https://pubmed.ncbi.nlm.nih.gov/37044265/)); the AED comparison, with 68% conservative or comparable to in vivo effect values ([PMID: 31899216](https://pubmed.ncbi.nlm.nih.gov/31899216/)); "AEDs for 18/412 chemicals overlapped with predicted human exposures" ([PMID: 37044265](https://pubmed.ncbi.nlm.nih.gov/37044265/)); two-site transfer of the PACs themselves ([PMID: 41081626](https://pubmed.ncbi.nlm.nih.gov/41081626/)).

### AOP-Wiki coverage of these chains, as a separate list

<i class="fa-solid fa-circle-xmark"></i> AOP-Wiki contains no reference to Cell Painting. A Key Event search for "HTPP" returns "No Key Events matched your filter criteria". An AOP search for "painting" returns zero results in title and full text. A Key Event search for "painting" returns zero title matches and exactly two full-text matches, KE:1554 and KE:1636, both referring to chromosome painting by FISH. A site-restricted web search for "Cell Painting" on aopwiki.org returns no pages.

- **Chain A (TRAF2/c-REL to YAP1/WWTR1):** no counterpart of any kind. Candidate for a new Key Event.
- **Chain B (TMEM251/LYSET to M6P trafficking):** no counterpart. KE:898 "Disruption, Lysosome" and KE:831 "Disturbance, Lysosomal function" exist but describe neither the gene nor the trafficking step, and KE:831's measurement section is empty. Candidate for a new Key Event.
- **Chain C (lysosomotropism to cholesterol homeostasis):** a Key Event search for "phospholipidosis" returns zero results. No lysosomotropism Key Event exists. Candidate for a new Key Event.
- **Chain D (PAC to AED):** a dosimetry workflow rather than a biological pathway, with no AOP-Wiki counterpart by construction.

Key Events do exist for most of the organelle-level phenotypes the assay measures, described with other methods: KE:177 "Increase, Mitochondrial dysfunction" appears in 42 AOPs and lists "high-content microscopy for spatially resolved analysis"; KE:1770, KE:720, KE:1581, KE:1815, KE:2017, KE:1194 and KE:1554 cover mitochondrial membrane potential, microtubule dynamics, endoplasmic reticulum stress, DNA damage and chromosomal aberrations. Coverage of the actin cytoskeleton, the assay's most distinctive channel, is thin: no generic actin-disruption Key Event was found.

---

## 6. Limits, reproducibility and validation

### The authors' own stated limitations, first

Bray 2016 ([PMID: 27560178](https://pubmed.ncbi.nlm.nih.gov/27560178/), full text, Limitations section) states four:

- "certain biological processes may simply not yield any relevant discernible morphological phenotypes, given the experimental conditions used (stains, cell type, time point, etc)"
- "For RNAi experiments, the magnitude and prevalence of off-target effects... make the morphological profiles of RNAi reagents targeting the same gene rarely look any more similar than those targeting different genes"
- "issues such as the 'curse of dimensionality', model overfitting, spurious correlations, and multiple testing complicate the data analysis of this assay"
- "data analysis across separately-performed experiments is likely to be complicated, requiring proper control over the potentially substantial effects of differences in cell seeding, growth, and other batch-related or other systematic artifacts. Protocols for such cases have not yet been developed."

Cimini 2023 ([PMID: 37344608](https://pubmed.ncbi.nlm.nih.gov/37344608/), full text) restates the first with a number, "Cell Painting will not be able to detect every phenotype-previous work found phenotypes for 50% of overexpressed genes", and closes one suspected confounder: "We saw little effect of profile sensitivity to plating density changes of +/−20%".

CPJUMP1 ([PMID: 38594452](https://pubmed.ncbi.nlm.nih.gov/38594452/), full text) lists its own causes of low retrieval, including "lack of information content in the assay", that "~21% of compounds in this dataset are annotated as targeting proteins in more than one gene family", and that "we used a single concentration (5 μM) for all compounds, which is not ideal".

Way 2021 (doi:10.1091/mbc.E20-12-0784, full text) names phenotypes the reagents miss: "Other readouts such as DNA damage in polynuclear cells and percentage of cells in late mitosis could not be predicted better than random", attributed in part to "the inability of Cell Painting reagents to capture certain phenotypes".

Seal 2024 states that "the applicability of Cell Painting data for each MoA must be established separately" ([PMID: 39639168](https://pubmed.ncbi.nlm.nih.gov/39639168/)). Dahlin 2023 opens by stating that "Robust, generalizable approaches to identify compounds efficiently with undesirable mechanisms of action in complex cellular assays remain elusive" ([PMID: 36914634](https://pubmed.ncbi.nlm.nih.gov/36914634/)).

### Batch and site variation

Arevalo 2024 benchmarked ten single-cell RNA-seq batch-correction methods on JUMP data across "five scenarios with varying complexity, ranging from batches prepared in a single lab over time to batches imaged using different microscopes in multiple labs", finding that "Harmony and Seurat RPCA are noteworthy, consistently ranking among the top three methods for all tested scenarios while maintaining computational efficiency" ([PMID: 39095341](https://pubmed.ncbi.nlm.nih.gov/39095341/)). Correction is borrowed wholesale from transcriptomics and was not built for imaging. Against that, reagent and protocol choices are the stable part: "The assay gives very robust outputs despite various changes to the protocol, and two vendors' dyes work equivalently well" ([PMID: 37344608](https://pubmed.ncbi.nlm.nih.gov/37344608/)).

### Cross-laboratory comparison

| Study | Design | Numbers | What transferred | What did not |
|---|---|---|---|---|
| Sherer 2025, [PMID: 41081626](https://pubmed.ncbi.nlm.nih.gov/41081626/) | Two sites, US EPA and Corteva, HepaRG, 20-23 reference chemicals, different imagers and Harmony versions | 14/23 (60%) active at both sites; all 14 PACs within ±1 log10; 9/14 (64%) within ±½ log10; 94% (331/354) of compound-category PACs within ±1 log10; 59% (209/354) within ±½ | Potency estimates, described as "highly concordant" | The fingerprints themselves, at "a mean correlation of 0.42, indicating moderate agreement" |
| Chandrasekaran 2026, [PMID: 43060252](https://pubmed.ncbi.nlm.nih.gov/43060252/) | 12 data-generating laboratories, shared protocol, different compound subsets | 115,796 compounds, 1.53 billion single-cell profiles | "reproducibility drops only 34% versus single-laboratory data" | Not a ring trial: sites did not measure the same compounds |
| Tromans-Coia 2023, [PMID: 37789738](https://pubmed.ncbi.nlm.nih.gov/37789738/) | Same JUMP-MOA plates on five microscope vendors' systems | 5 imaging systems | Separates instrument variation from laboratory variation | Single-site design |
| Cho 2025, [PMID: 40874998](https://pubmed.ncbi.nlm.nih.gov/40874998/) | 96-well downscaling in a medium-throughput laboratory | Intra-laboratory repeats | "Most BMCs differed by less than one order of magnitude across experiments" (full text) | Not inter-laboratory |

<i class="fa-solid fa-triangle-exclamation"></i> The asymmetry in the Sherer result is the single most decision-relevant fact in this report. A point of departure derived at one site reproduces at another. The phenotypic fingerprint that mechanism grouping depends on only partly does.

### Reference compound sets and benchmarks

| Set | Purpose | Source |
|---|---|---|
| JUMP-Target-1, -2, -3 | Annotated compound plates for retrieval benchmarking; JUMP-Target2 has 302 annotated compounds | JUMP Consortium |
| JUMP-MOA | Mechanism-of-action reference plate | Used in [PMID: 37789738](https://pubmed.ncbi.nlm.nih.gov/37789738/), [PMID: 42450000](https://pubmed.ncbi.nlm.nih.gov/42450000/) |
| EU-OPENSCREEN Bioactives | 2,464 compounds, four imaging sites, Hep G2 and U2 OS | [PMID: 40384930](https://pubmed.ncbi.nlm.nih.gov/40384930/) |
| Dahlin cytotoxicity and nuisance set | 218 prototypical cytotoxic and nuisance compounds | [PMID: 36914634](https://pubmed.ncbi.nlm.nih.gov/36914634/) |
| BBBC021 | 38 drugs, 12 MoAs: the historical MoA benchmark | Broad Bioimage Benchmark Collection |
| PrecisionTox chemical library | 200 chemicals chosen for diversity of toxicity mechanism | [PMID: 41191910](https://pubmed.ncbi.nlm.nih.gov/41191910/) |
| EPA phenotypic reference chemicals | Etoposide, all-trans retinoic acid, dexamethasone as in-plate performance controls | [PMID: 35483669](https://pubmed.ncbi.nlm.nih.gov/35483669/) |

### Ring trials and formal validation

<i class="fa-solid fa-circle-xmark"></i> None found. No OECD, EURL ECVAM, ICCVAM or ECHA validation study exists. The Sherer two-site study is a designed reproducibility assessment between an agency and an industry laboratory, which is weaker than a multi-laboratory ring trial under those bodies' rules. The closest contact with a guideline is the US EPA running a miniaturised OECD TG 249 assay beside Cell Painting in the same RTgill-W1 cells ([PMID: 39937625](https://pubmed.ncbi.nlm.nih.gov/39937625/)), which is benchmarking against a guideline, not adoption into one.

---

## 7. Data and software

### Public datasets

| Dataset | Size | Where held | Paper |
|---|---|---|---|
| JUMP chemical | 115,796 compounds, 1.53 billion single-cell profiles, 12 laboratories | Cell Painting Gallery | [PMID: 43060252](https://pubmed.ncbi.nlm.nih.gov/43060252/) |
| JUMP genetic | 15,243 genes: 12,609 ORF overexpression, 7,975 CRISPR knockout | Cell Painting Gallery | [PMID: 40775081](https://pubmed.ncbi.nlm.nih.gov/40775081/) |
| CPJUMP1 | ~3 million images, matched chemical and genetic perturbations | Cell Painting Gallery | [PMID: 38594452](https://pubmed.ncbi.nlm.nih.gov/38594452/) |
| Bray 2017 | 30,000 small-molecule treatments, images and profiles | GigaDB | doi:10.1093/gigascience/giw014 |
| PERISCOPE atlas | >20,000 gene knockouts, >30 million cells | Public | [PMID: 39870862](https://pubmed.ncbi.nlm.nih.gov/39870862/) |
| EU-OPENSCREEN Bioactives | 2,464 compounds, Hep G2 and U2 OS, four sites | Public | [PMID: 40384930](https://pubmed.ncbi.nlm.nih.gov/40384930/) |
| SSL pretraining set | 119,876 compounds, ~1.77 million images, 7 laboratories | Derived from JUMP | [PMID: 42957788](https://pubmed.ncbi.nlm.nih.gov/42957788/) |
| Cell Painting Gallery | Umbrella repository for the above | AWS Open Data | [PMID: 39223397](https://pubmed.ncbi.nlm.nih.gov/39223397/), [PMID: 38351939](https://pubmed.ncbi.nlm.nih.gov/38351939/), both indexed as "No abstract available" |

### Software

| Layer | Tool | Paper |
|---|---|---|
| Segmentation and feature extraction | CellProfiler | Used in [PMID: 27560178](https://pubmed.ncbi.nlm.nih.gov/27560178/), [PMID: 37344608](https://pubmed.ncbi.nlm.nih.gov/37344608/) |
| Segmentation, alternative | U-Net in IKOSA: "3664 morphological descriptors that showed high correlation with CellProfiler-derived measurements (normalized MAE: 0.0298)" | [PMID: 42042522](https://pubmed.ncbi.nlm.nih.gov/42042522/) |
| Single-cell readout handling | CytoTable, which "enables modular, portable, and cross-language data integration ... preparing for feature integration with software in the Cytomining ecosystem such as Pycytominer" | [PMID: 42130941](https://pubmed.ncbi.nlm.nih.gov/42130941/) |
| Profile processing | Pycytominer, "a user-friendly, open-source Python package that implements the bioinformatics steps key to image-based profiling" | [PMID: 40032995](https://pubmed.ncbi.nlm.nih.gov/40032995/) |
| Data hosting | Cell Painting Gallery | [PMID: 39223397](https://pubmed.ncbi.nlm.nih.gov/39223397/) |
| Batch correction | Harmony and Seurat RPCA, benchmarked for imaging | [PMID: 39095341](https://pubmed.ncbi.nlm.nih.gov/39095341/) |
| Learned feature extractors | DINO, DINOv2, MAE, iTPN, MICON, CellPaintSSL, OpenPhenom, uniDINO | [PMID: 42957788](https://pubmed.ncbi.nlm.nih.gov/42957788/), [PMID: 39929956](https://pubmed.ncbi.nlm.nih.gov/39929956/), [PMID: 42525712](https://pubmed.ncbi.nlm.nih.gov/42525712/), [PMID: 42450000](https://pubmed.ncbi.nlm.nih.gov/42450000/) |
| Learned aggregation | CytoSummaryNet, which "improves mechanism of action prediction by 30-68% in mean average precision compared to average profiling" | [PMID: 39527652](https://pubmed.ncbi.nlm.nih.gov/39527652/), preprint [PMID: 39131344](https://pubmed.ncbi.nlm.nih.gov/39131344/) |
| Cell Painting PLUS analysis | Harmony pipeline plus KNIME workflows | [PMID: 41479047](https://pubmed.ncbi.nlm.nih.gov/41479047/) |
| Single-cell hit calling | Buscar | [PMID: 42039510](https://pubmed.ncbi.nlm.nih.gov/42039510/) |

<i class="fa-solid fa-triangle-exclamation"></i> The stack is vertically integrated and single-source. Every layer except the segmentation alternatives comes from the Carpenter-Singh group and its collaborators. No second, independently built Cell Painting feature-extraction and profiling stack appeared in the searches. For a registry this is both an interoperability strength and a dependency risk: there is no independent implementation against which to check a profile.

---

## 8. The eight questions

### 8.1 Which toxicology uses produced a point of departure an agency used or evaluated?

<i class="fa-solid fa-circle-check"></i> **Evaluated by an agency's own laboratory:** the US EPA HTPP series. Nyffeler 2019 converted bioactivity thresholds to administered equivalent doses for 462 ToxCast chemicals and found "In many instances (68%), the HTPP-derived AEDs were either more conservative than or comparable to the in vivo effect values" ([PMID: 31899216](https://pubmed.ncbi.nlm.nih.gov/31899216/)). Nyffeler 2023 extended this to 1,201 chemicals, reporting that "AEDs for 18/412 chemicals overlapped with predicted human exposures" ([PMID: 37044265](https://pubmed.ncbi.nlm.nih.gov/37044265/)). The 6PPD and 6PPD-quinone work produced a hazard-relevant number, a PAC of 0.024 μM for 6PPD-quinone against 0.96 μM for 6PPD in RTgill-W1 cells ([PMID: 39842856](https://pubmed.ncbi.nlm.nih.gov/39842856/)).

<i class="fa-solid fa-circle-question"></i> **Still demonstrations:** everything else. No published regulatory assessment has used a Cell Painting point of departure as the basis for a decision. EFSA's two citations name the method as an example and as a generalisable data stream, which is awareness in writing, not adoption. The conazole read-across in the RISK-HUNT3R ASPA workflow used "A broad screening panel of NAMs, including nuclear receptor reporter assays, ToxProfiler, Cell Painting PLUS, transcriptomics in primary human hepatocytes and H295R steroidogenesis assays" and predicted a LOAEL of 6.57 mg/kg/day against an in vivo value of 4.88 mg/kg/day ([PMID: 42814138](https://pubmed.ncbi.nlm.nih.gov/42814138/)), but Cell Painting PLUS is one of five assay types there and the agreement cannot be attributed to it alone.

### 8.2 Does a profile identify a mechanism, or group compounds that look alike?

{{figure:plot_2.png|caption=Published mechanism-retrieval rates for Cell Painting profiles, with chance baselines shown as black ticks. Open-world retrieval across 115,796 compounds sits at 21.2% against 1.3% by label permutation, and sister-compound retrieval in CPJUMP1 at 5-25%. The high accuracies in the literature come from small curated benchmarks such as BBBC021, with 38 drugs in 12 classes.}}

<i class="fa-solid fa-scale-balanced"></i> Both, and the ratio is measurable.

**Where mechanism was confirmed by another method.** Wang 2024 used morphological profiling to nominate a chemotype and then showed that "the phenotype identified by the cell painting assay corresponds to the inhibition of Aurora kinase B" ([PMID: 38569218](https://pubmed.ncbi.nlm.nih.gov/38569218/)). Zietek 2026 found that "2-methoxycinnamaldehyde clusters with glucocorticoid receptor modulators and induces nuclear translocation" ([PMID: 42733011](https://pubmed.ncbi.nlm.nih.gov/42733011/)). Johansson 2026 paired Cell Painting with thermal proteome profiling and reported that "the combined approach could accurately identify known MoAs for four out of five validation compounds and known targets for 29 out of 49 compounds" ([PMID: 42141265](https://pubmed.ncbi.nlm.nih.gov/42141265/)), where the proteomics supplied the target. Tubulin binders are reliably detected: small-molecule tubulin binders "share similar CPA fingerprints, which enables prediction and experimental validation of microtubule-binding activity" ([PMID: 34968420](https://pubmed.ncbi.nlm.nih.gov/34968420/)).

**Where profile similarity actively misled.** Schneidewind 2020 reported that "Structurally different compounds with different annotated cellular targets provoked a shared physiological response, thereby defining a cluster based on their morphological fingerprints. This cluster is based on a shared mode of action and not on a shared target" ([PMID: 32618075](https://pubmed.ncbi.nlm.nih.gov/32618075/)). The 2021 follow-up traced the cause to protonation and lysosomal accumulation, linking the response "to physicochemical properties rather than to nominal targets" ([PMID: 34214450](https://pubmed.ncbi.nlm.nih.gov/34214450/)). Phospholipidosis is now treated as routine screen hygiene: "After deprioritization of confounding phospholipidosis, we present 74 hit candidates" ([PMID: 42472122](https://pubmed.ncbi.nlm.nih.gov/42472122/)).

**The retrieval rates set the ceiling.** CPJUMP1 reports that "only ~5–25% of them correctly match their sister compounds targeting the same protein", "only 7-17% of the CRISPR reagents correctly match to their sister guides targeting the same gene", and "Gene-compound retrieval is only slightly better than expected by chance" (full text). The JUMP chemical paper reports 21.2% nearest-neighbour MoA agreement against 1.3% under label permutation (full text). A 16-fold enrichment over chance is a strong screening signal and a weak identification: roughly four nearest neighbours in five carry a different annotated mechanism.

**Where it fails systematically.** "Of 58 known nuclear receptor modulators, only glucocorticoids and retinoids produced characteristic profiles" ([PMID: 37044265](https://pubmed.ncbi.nlm.nih.gov/37044265/)). In OVCAR-3, "Compounds with related mechanisms showed greater morphological similarity than expected by chance, although substantial within-class heterogeneity remained" ([PMID: 42884036](https://pubmed.ncbi.nlm.nih.gov/42884036/)).

### 8.3 How well do profiles reproduce between laboratories, microscopes and cell lines?

Between laboratories: 94% of compound-category PACs within ±1 log10 and 59% within ±½ log10, with profile correlation at 0.42 ([PMID: 41081626](https://pubmed.ncbi.nlm.nih.gov/41081626/)); pooling 12 laboratories costs 34% of reproducibility against single-laboratory data ([PMID: 43060252](https://pubmed.ncbi.nlm.nih.gov/43060252/)). Within a laboratory: "Most BMCs differed by less than one order of magnitude across experiments" ([PMID: 40874998](https://pubmed.ncbi.nlm.nih.gov/40874998/)). Between microscopes: five vendor systems compared on JUMP-MOA plates ([PMID: 37789738](https://pubmed.ncbi.nlm.nih.gov/37789738/)). Between cell lines: imaging and segmentation need retuning per cell type, cytochemistry does not ([PMID: 32546035](https://pubmed.ncbi.nlm.nih.gov/32546035/)). After batch correction, Harmony and Seurat RPCA rank in the top three across all five scenarios tested, including "batches imaged using different microscopes in multiple labs" ([PMID: 39095341](https://pubmed.ncbi.nlm.nih.gov/39095341/)).

### 8.4 What does moving to 3D or more complex cell systems change?

Drug responses identical in 2D can separate in 3D: 5-fluorouracil and olaparib were "nearly indistinguishable in 2D monolayers" and "diverged in spheroids", corroborated by DNA-damage, cell-cycle and gene-expression assays ([PMID: 42907469](https://pubmed.ncbi.nlm.nih.gov/42907469/)). Patient-derived liver organoids separate 54 hepatotoxicants from 20 non-hepatotoxic controls at compound-level "AUROCs of 0.88 (95% CI 0.86-0.90) to 0.91", with points of departure "within 100-fold of clinical Cmax for 60 of 66" compounds ([PMID: 42856423](https://pubmed.ncbi.nlm.nih.gov/42856423/)). In metabolically competent primary human hepatocytes, "Cell Painting detected bioactivity in 11/13 botanical extracts and 46/85 constituents, compared with 9/13 extracts and 40/85 constituents in the cell-health assays, and generally detected activity at lower concentrations" ([PMID: 42999173](https://pubmed.ncbi.nlm.nih.gov/42999173/)). The cost is tissue clearing, depth-resolved imaging and lower throughput.

### 8.5 Has deep learning replaced hand-engineered features, and at what interpretability cost?

<i class="fa-solid fa-scale-balanced"></i> Learned features now beat CellProfiler on the field's own retrieval benchmarks and have not replaced it in practice. Deep learning has entered at three separable points.

| Entry point | Method | Reported gain | Interpretability cost |
|---|---|---|---|
| Segmentation | U-Net / IKOSA | 3,664 descriptors, normalized MAE 0.0298 against CellProfiler | None. Hand-engineered features are retained |
| Aggregation | CytoSummaryNet | "improves mechanism of action prediction by 30-68% in mean average precision" | Partly recovered: "the model achieves this improvement by downweighting small mitotic cells or those with debris and prioritizing large uncrowded cells" |
| Representation | DINO, DINOv2, MICON, SwinV2 | "31-37% gains in site-averaged mean average precision" on EU-OPENSCREEN Bioactives; SwinV2 "69.79% accuracy and 70.56% F1 score, 4.20% and 5.49% higher" than the best image-based profiling method; MICON "small, but consistent improvements" | Full. The features are not nameable organelle measurements |

<i class="fa-solid fa-triangle-exclamation"></i> The feature extractor is part of the method definition. Comparing CellPaintSSL, OpenPhenom and uniDINO zero-shot on the JUMP-MOA plate, "MOA annotation recovery was partial and model-dependent. Although the overall number of recovered MOA annotations was similar across feature spaces, the specific MOA annotations recovered by each model differed", and "prerequisite profile quality does not guarantee recovery of the biological relationship being tested" ([PMID: 42450000](https://pubmed.ncbi.nlm.nih.gov/42450000/)). A registry record saying "Cell Painting" without naming the feature space does not specify a reproducible measurement.

### 8.6 Which results form mechanistic chains?

Chains A to D in section 5. Chains A and B are discoveries made by the method and confirmed orthogonally. Chain C is a mechanism the method established about its own failure mode. Chain D is a dosimetry workflow rather than a biological chain. Chains A, B and C end at cellular events with no organism-level adverse outcome, which makes them candidates for Key Event descriptions rather than complete pathways.

### 8.7 Has Cell Painting followed a mechanism across tissues, cell types or time?

<i class="fa-solid fa-circle-xmark"></i> No. Targeted searches for conditioned-medium, co-culture, organ-on-chip and patient-serum designs returned nothing on topic. The queries "cell painting conditioned medium co-culture", "cell painting patient serum plasma", "cell painting organ-on-chip microphysiological", "morphological profiling whole blood PBMC painting" and "cell painting time course kinetic live" returned either no papers or unrelated ones.

The nearest published design measures intracellular morphology and released mediators in the same wells. Lippincott 2025 treated human PBMCs with 36 stimulus combinations and "applied both secretome profiling (nELISA) and high-content fluorescence microscopy (Cell Painting)", producing "ML models to reveal intricate morphology signatures of pyroptosis that implicate changes across many different organelles and predict levels of many proinflammatory markers" ([PMID: 40202832](https://pubmed.ncbi.nlm.nih.gov/40202832/)). That shows both changed and that one predicts the other. It does not show that an event in one cell type caused an event in another.

Two structural obstructions stand in the way. Fixation gives one time point per well, so an upstream and a downstream event cannot be observed in the same culture. Every feature the assay measures is intracellular, so there is no channel for a soluble mediator. The field has built the missing half: the companion nELISA platform "profiled cytokine responses in 7,392 peripheral blood mononuclear cell samples, generating ∼1.4 million protein measurements and revealing over 440 robust cytokine responses" ([PMID: 41203862](https://pubmed.ncbi.nlm.nih.gov/41203862/)).

### 8.8 What changed in 2023 to 2026 that the earlier reviews do not cover?

Five things. The method left immortalised 2D monolayers for primary hepatocytes, iPSC-derived neurons and macrophages, patient-derived organoids, 3D spheroids, fish gill cells, insect cells, parasites and microalgae. Learned feature extraction overtook CellProfiler on retrieval benchmarks by 31-37% mean average precision, and the feature space became part of the method rather than a downstream choice. The first designed two-site inter-laboratory study was published, with its asymmetric result. The open-world mechanism ceiling was measured on 115,796 compounds. EFSA put the method in writing in a guidance document.

---

## 9. Papers worth reading one at a time

### Table 4. Candidates for per-paper mining

| Reference | Variant | Why a close reading | Open access |
|---|---|---|---|
| Bray 2016, [PMID: 27560178](https://pubmed.ncbi.nlm.nih.gov/27560178/) | Cell Painting v1 | The protocol itself, with the numbered steps and the four-item Limitations section | Yes, PMC5223290 |
| Cimini 2023, [PMID: 37344608](https://pubmed.ncbi.nlm.nih.gov/37344608/) | Cell Painting v3 | The current reference protocol, the 50%-of-genes figure, the plating-density test | Yes, PMC10536784 |
| Gustafsdottir 2013, [PMID: 24312513](https://pubmed.ncbi.nlm.nih.gov/24312513/) | Precursor | The seven-component panel that preceded the name | Yes |
| Chandrasekaran 2024 (CPJUMP1), [PMID: 38594452](https://pubmed.ncbi.nlm.nih.gov/38594452/) | JUMP benchmark | The retrieval rates and the authors' own list of why they are low | Yes, PMC11166567 |
| Chandrasekaran 2026, [PMID: 43060252](https://pubmed.ncbi.nlm.nih.gov/43060252/) | JUMP chemical | The only multi-laboratory reproducibility number and the 21.2% vs 1.3% figure | Unverified |
| Sherer 2025, [PMID: 41081626](https://pubmed.ncbi.nlm.nih.gov/41081626/) | HTPP in HepaRG | The only designed two-site inter-laboratory study | Unverified |
| Nyffeler 2023, [PMID: 37044265](https://pubmed.ncbi.nlm.nih.gov/37044265/) | HTPP | The largest regulatory-facing screen, 1,201 chemicals, the PAC definition | Unverified |
| Nyffeler 2019, [PMID: 31899216](https://pubmed.ncbi.nlm.nih.gov/31899216/) | HTPP | The AED comparison that set up the whole EPA series | Yes, PMC8409064 |
| Schneidewind 2021, [PMID: 34214450](https://pubmed.ncbi.nlm.nih.gov/34214450/) | Cell Painting assay (CPA) | The clearest published case of a cluster driven by physicochemistry rather than target | Unverified |
| Rohban 2017, [PMID: 28315521](https://pubmed.ncbi.nlm.nih.gov/28315521/) | Overexpression | A discovery made and orthogonally confirmed in one paper | Yes, eLife |
| Ramezani 2025, [PMID: 39870862](https://pubmed.ncbi.nlm.nih.gov/39870862/) | PERISCOPE | Introduces destainable chemistry plus in situ sequencing | Preprint open, [PMID: 37609130](https://pubmed.ncbi.nlm.nih.gov/37609130/) |
| Ringers 2026, [PMID: 42907469](https://pubmed.ncbi.nlm.nih.gov/42907469/) | 3D spheroids | Introduces clearing and depth-resolved imaging; the 2D/3D divergence result | Yes, Nat Commun |
| von Coburg 2025, [PMID: 40274798](https://pubmed.ncbi.nlm.nih.gov/40274798/) | Cell Painting PLUS | Introduces the stain-elute-restain panel, nine compartments | Yes, Nat Commun |
| Way 2022, [PMID: 36395727](https://pubmed.ncbi.nlm.nih.gov/36395727/) | Morphology and L1000 paired | The controlled head-to-head against transcriptomics | Unverified |
| Willis 2020, [PMID: 32546035](https://pubmed.ncbi.nlm.nih.gov/32546035/) | Cell-system porting | Supplies the criterion separating a relocated assay from a redesigned one | Yes, PMC9710725 |
| Camilleri 2024, [PMID: 39513413](https://pubmed.ncbi.nlm.nih.gov/39513413/) | Read-across | The clearest quantification of when morphology beats structure | Unverified |
| Dahlin 2023, [PMID: 36914634](https://pubmed.ncbi.nlm.nih.gov/36914634/) | Cytotoxicity reference set | The 218-compound set and the limits of off-target flagging | Yes, Nat Commun |
| Arevalo 2024, [PMID: 39095341](https://pubmed.ncbi.nlm.nih.gov/39095341/) | Batch correction | The five-scenario benchmark and the method recommendations | Yes, Nat Commun |
| Nyffeler 2025, [PMID: 39937625](https://pubmed.ncbi.nlm.nih.gov/39937625/) | RTgill-W1 | The nearest contact with an OECD Test Guideline, and the unresolved cytochemistry question | Unverified |
| Lippincott 2025, [PMID: 40202832](https://pubmed.ncbi.nlm.nih.gov/40202832/) | Morphology plus secretome | The nearest approach to a cross-compartment design | Unverified |
| Abdelmoula 2026, [PMID: 42957788](https://pubmed.ncbi.nlm.nih.gov/42957788/) | SSL feature extraction | The 31-37% margin over CellProfiler and the benchmarks used | Unverified |
| Kuznetsova 2026, [PMID: 42450000](https://pubmed.ncbi.nlm.nih.gov/42450000/) | Feature-space comparison | Shows different models recover different mechanisms from the same images | Unverified |
| Cross-Zamirski 2022, [PMID: 35705591](https://pubmed.ncbi.nlm.nih.gov/35705591/) | Label-free prediction | The 0.84 against 0.45 gap, and 62.5% sensitivity for toxicity calls | Yes, Sci Rep |
| Sivagurunathan 2025, [PMID: 40885286](https://pubmed.ncbi.nlm.nih.gov/40885286/) | Dye substitution | Separates safe swaps from consequential ones; the distinctiveness limitation | Unverified |
| Seal 2024, [PMID: 39639168](https://pubmed.ncbi.nlm.nih.gov/39639168/) | Review | For finding papers and checking coverage, not for claims about what the method showed | Unverified |

---

## 10. Corrections to the working definition

| Claim in the working definition | Status | Correction and evidence |
|---|---|---|
| "stains six cellular components" | <i class="fa-solid fa-circle-xmark"></i> Wrong | Six dyes, five channels, eight components: "multiplexes six fluorescent dyes, imaged in five channels, to reveal eight broadly relevant cellular components or organelles" ([PMID: 27560178](https://pubmed.ncbi.nlm.nih.gov/27560178/)). The eight are DNA, cytoplasmic RNA, nucleoli, actin, Golgi, plasma membrane, endoplasmic reticulum and mitochondria ([PMID: 37344608](https://pubmed.ncbi.nlm.nih.gov/37344608/)). The 2013 precursor resolved seven. Cell Painting PLUS has seven dyes and nine compartments ([PMID: 42037520](https://pubmed.ncbi.nlm.nih.gov/42037520/)). |
| "roughly 1,500 morphological features per cell" | <i class="fa-solid fa-triangle-exclamation"></i> Version-specific | Correct for Bray 2016. Elsewhere: 894 (Cell Painting PLUS), over 4,000 (NeuroPainting), 3,664 (U-Net pipeline), and curated subsets in toxicology workflows. Store dyes, channels, compartments and feature-extraction software plus version as separate registry fields. |
| "non-perturbative to the system" | <i class="fa-solid fa-circle-xmark"></i> Wrong | The protocol states cells are "perturbed with the treatments to be tested, stained, fixed, and imaged". Its numbered steps read: step 11, "Add 30 μL of MitoTracker staining solution"; step 13, "Incubate the plates for 30 min in the dark at 37 °C"; step 15, "To fix the cells, add 10 μL of 16% (wt/vol) methanol-free paraformaldehyde"; step 19, "add 30 μL of 0.1% (vol/vol) Triton X-100 solution to the wells" (full text). The mitochondrial channel requires dosing living cells with a membrane-potential-dependent dye, and the assay then kills and permeabilises them. What is true is that it is untargeted and needs no genetic modification or reporter construct. |
| "can classify compounds by mechanism of action" | <i class="fa-solid fa-scale-balanced"></i> Selective, with a measured ceiling | 21.2% nearest-neighbour MoA agreement against 1.3% by chance across 115,796 compounds ([PMID: 43060252](https://pubmed.ncbi.nlm.nih.gov/43060252/)); 5-25% sister-compound retrieval ([PMID: 38594452](https://pubmed.ncbi.nlm.nih.gov/38594452/)); 2 of 58 nuclear receptor modulator classes giving characteristic profiles ([PMID: 37044265](https://pubmed.ncbi.nlm.nih.gov/37044265/)); documented misassignment driven by physicochemistry ([PMID: 34214450](https://pubmed.ncbi.nlm.nih.gov/34214450/)). Reliable for mechanisms with a visible cytological consequence, such as microtubule binders. |
| "flag off-target and cytotoxic effects" | <i class="fa-solid fa-scale-balanced"></i> Weak form only | The cytotoxic half is supported: four damage classes give bioactive morphologies. The off-target half is partial: quality grades separate within one inhibitor class. The authors state "Robust, generalizable approaches to identify compounds efficiently with undesirable mechanisms of action in complex cellular assays remain elusive" ([PMID: 36914634](https://pubmed.ncbi.nlm.nih.gov/36914634/)). |
| "support read-across between structurally related chemicals" | <i class="fa-solid fa-circle-check"></i> Supported, with the direction inverted | The best-evidenced of the four claims, and the direction is the opposite of the one stated. Structure wins for close analogues (0.82); morphology wins for structurally different compounds (0.72) ([PMID: 39513413](https://pubmed.ncbi.nlm.nih.gov/39513413/)). Aim it at structurally unrelated chemicals. |
| "the JUMP Consortium has generated one of the largest public image-based profiling datasets" | <i class="fa-solid fa-circle-check"></i> Correct | 115,796 compounds, 1.53 billion single-cell profiles, plus a 15,243-gene arm. Add that only "more than 15%" of those compounds are phenotypically active. |
| "sensitive to subtle phenotypes" | <i class="fa-solid fa-circle-check"></i> Correct, with a caveat | PACs are "lower than concentrations that decreased cell viability" ([PMID: 39937625](https://pubmed.ncbi.nlm.nih.gov/39937625/)). The caveat is phenotypic distinctiveness: telling one active from another "proved challenging for all dye sets" ([PMID: 40885286](https://pubmed.ncbi.nlm.nih.gov/40885286/)). |
| "scales to thousands of conditions" | <i class="fa-solid fa-circle-check"></i> Correct | Demonstrated to 115,796 compounds. |

---

## Mechanistic model: what the method measures, and where the signal degrades

```dot
digraph model {
  rankdir=LR;
  node [shape=box, fontsize=10];
  p [label="Perturbation\n(chemical or genetic)"];
  t [label="Target\nengagement"];
  x [label="Bulk physicochemistry\n(pKa, logP)"];
  l [label="Lysosomal\naccumulation"];
  m [label="Organelle-level\nmorphological change"];
  f [label="Profile\n(features x cells)"];
  pod [label="Potency estimate\n(PAC, BMC)"];
  sim [label="Similarity ranking\n(MoA triage)"];
  ok [label="Transfers between sites:\n94% within 1 log10"];
  bad [label="Transfers poorly:\nr = 0.42; 21.2% vs 1.3%"];
  orth [label="Needs orthogonal\nconfirmation (TPP, L1000,\nbiochemistry)"];
  p -> t -> m;
  p -> x -> l -> m;
  m -> f;
  f -> pod -> ok;
  f -> sim;
  sim -> bad [style=dashed];
  sim -> orth;
}
```

The model explains the central asymmetry in the data. A Cell Painting profile reports what a cell does, which is a function of both target engagement and bulk physicochemistry. The magnitude of the whole response, collapsed into a single potency number, is a stable quantity that survives transfer between laboratories, imagers and analysis software. The shape of the response, on which mechanism assignment depends, is sensitive to all three and is additionally confounded by a physicochemical route that produces reproducible clusters with no shared target. That is why potency transfers at 94% within one order of magnitude while profile correlation between the same two sites is 0.42, and why both of the strongest confirmed mechanism cases in the literature paired Cell Painting with biochemistry or proteomics.

For a registry, the consequence is that a Cell Painting record supports a potency claim on its own and supports a mechanism claim only with a named orthogonal assay attached.

---

## Evidence base

The claims above rest on primary papers; reviews were used to locate papers and to check coverage. The protocol lineage comes from [PMID: 24312513](https://pubmed.ncbi.nlm.nih.gov/24312513/), [PMID: 27560178](https://pubmed.ncbi.nlm.nih.gov/27560178/) and [PMID: 37344608](https://pubmed.ncbi.nlm.nih.gov/37344608/), read in full for the component counts, the Limitations section and the numbered procedure. The toxicology line comes from the US EPA series ([PMID: 31899216](https://pubmed.ncbi.nlm.nih.gov/31899216/), [PMID: 35483669](https://pubmed.ncbi.nlm.nih.gov/35483669/), [PMID: 37044265](https://pubmed.ncbi.nlm.nih.gov/37044265/), [PMID: 39937625](https://pubmed.ncbi.nlm.nih.gov/39937625/), [PMID: 39842856](https://pubmed.ncbi.nlm.nih.gov/39842856/), [PMID: 41081626](https://pubmed.ncbi.nlm.nih.gov/41081626/)), cross-calibrated against transcriptomics by [PMID: 39159848](https://pubmed.ncbi.nlm.nih.gov/39159848/) and downscaled by [PMID: 40874998](https://pubmed.ncbi.nlm.nih.gov/40874998/).

The mechanism ceiling rests on two papers read in full, [PMID: 38594452](https://pubmed.ncbi.nlm.nih.gov/38594452/) and [PMID: 43060252](https://pubmed.ncbi.nlm.nih.gov/43060252/), corroborated from the opposite direction by [PMID: 37044265](https://pubmed.ncbi.nlm.nih.gov/37044265/) and [PMID: 42884036](https://pubmed.ncbi.nlm.nih.gov/42884036/). The failure mode rests on [PMID: 32618075](https://pubmed.ncbi.nlm.nih.gov/32618075/) and [PMID: 34214450](https://pubmed.ncbi.nlm.nih.gov/34214450/), with independent corroboration that screens now routinely remove the confounder ([PMID: 42472122](https://pubmed.ncbi.nlm.nih.gov/42472122/)). The counterweight cases, where mechanism was confirmed, come from [PMID: 38569218](https://pubmed.ncbi.nlm.nih.gov/38569218/), [PMID: 42733011](https://pubmed.ncbi.nlm.nih.gov/42733011/), [PMID: 42141265](https://pubmed.ncbi.nlm.nih.gov/42141265/) and [PMID: 34968420](https://pubmed.ncbi.nlm.nih.gov/34968420/). Two papers challenge the method's reach in its own authors' words: [PMID: 35705591](https://pubmed.ncbi.nlm.nih.gov/35705591/), where pixel-level prediction at r = 0.84 falls to r = 0.45 at feature level, and doi:10.1091/mbc.E20-12-0784, where two cell-health readouts "could not be predicted better than random".

Each of the four working-definition claims is tested against a primary source rather than a review: read-across by [PMID: 39513413](https://pubmed.ncbi.nlm.nih.gov/39513413/) and [PMID: 42814138](https://pubmed.ncbi.nlm.nih.gov/42814138/), cytotoxic and off-target flagging by [PMID: 36914634](https://pubmed.ncbi.nlm.nih.gov/36914634/), mechanism by the retrieval papers above, and non-perturbativeness by the protocol's own numbered steps. Seal 2024 ([PMID: 39639168](https://pubmed.ncbi.nlm.nih.gov/39639168/)) and two 2024-2025 systematic reviews ([PMID: 38745696](https://pubmed.ncbi.nlm.nih.gov/38745696/), [PMID: 40799808](https://pubmed.ncbi.nlm.nih.gov/40799808/)) were used only to find papers and to check that no major variant class was missed.

Three items were deliberately left uncited because their sources could not be verified: a frequently cited phospholipidosis paper attributed to Hughes that could not be located, specific performance numbers for the Phenom-1 masked autoencoder, and a metabolic-competence limitation quote. Where a number could not be traced to an abstract or a full text that was actually read, it is absent from this report rather than approximated.

---

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> This is a survey, not a systematic review. About 290 abstracts were screened and roughly 95 read closely. Full text was obtained for nine papers: Bray 2016 (PMC5223290), Cimini 2023 (PMC10536784), Nyffeler 2019 (PMC8409064), Willis 2020 (PMC9710725), Cho 2025 (PMC12477089), Chandrasekaran 2024 CPJUMP1 (PMC11166567), Way 2021 (PMC8108524), Sherer 2025 and Chandrasekaran 2026. Every other quote is from an abstract and is marked as such.

<i class="fa-solid fa-triangle-exclamation"></i> Open-access status is unverified for about half of Table 4. Entries marked "Unverified" were not checked against the publisher.

<i class="fa-solid fa-triangle-exclamation"></i> The two Cell Painting Gallery records, [PMID: 39223397](https://pubmed.ncbi.nlm.nih.gov/39223397/) and [PMID: 38351939](https://pubmed.ncbi.nlm.nih.gov/38351939/), are indexed as "No abstract available", so claims about the Gallery are sourced indirectly through the JUMP papers.

<i class="fa-solid fa-triangle-exclamation"></i> The ECHA negative is bounded by the five reports searched. It does not exclude a mention in a registration dossier, a guidance annex or an internal document outside those five PDFs.

<i class="fa-solid fa-triangle-exclamation"></i> The AOP-Wiki negative depends on token-based searching. The decisive tests were single-token searches for "painting", "HTPP" and "phospholipidosis", all returning zero on-topic results. A concept indexed under different wording would be missed.

<i class="fa-solid fa-triangle-exclamation"></i> The RTgill-W1 variant is unresolved. Whether the cytochemistry was changed for the fish line, and therefore whether it needs its own registry record, requires the full text of [PMID: 39937625](https://pubmed.ncbi.nlm.nih.gov/39937625/).

<i class="fa-solid fa-triangle-exclamation"></i> The Sherer profile correlation of 0.42 has no published comparator. No source states what profile correlation would be acceptable for mechanism grouping, so the number is reported without a benchmark.

<i class="fa-solid fa-circle-question"></i> Three gaps in the evidence itself, rather than in this survey: no multi-laboratory ring trial; no study following a mechanism from one cell type to another; and no published regulatory decision resting on a Cell Painting point of departure.

What was left out: the chemical biology literature on pseudo-natural products that uses Cell Painting purely as a screening readout; most single-compound application papers; non-English publications; preprints not indexed in PubMed; and the detailed numerical content of any paper available only as an abstract.

---

## Proposed follow-up actions

<i class="fa-solid fa-arrow-right"></i> **Record the feature space in every registry entry.** Different extractors recover different mechanisms from identical images ([PMID: 42450000](https://pubmed.ncbi.nlm.nih.gov/42450000/)). Store dyes, channels, compartments, segmentation software and version, feature-extraction software and version, aggregation method and batch-correction method as separate fields. A record naming only "Cell Painting" does not specify a reproducible measurement.

<i class="fa-solid fa-arrow-right"></i> **Create separate registry records for the variants that change the cytochemistry:** 3D spheroids with clearing, Cell Painting PLUS, PERISCOPE, live-cell panels including ChromaLIVE, the Gasdermin-D-modified panel, NeuroPainting, parasite painting, and the microalgal and insect adaptations. Do not create separate records for cell-system relocations or analysis substitutions; record those as attributes of the base method.

<i class="fa-solid fa-flask"></i> **Commission a true ring trial.** The single two-site study is the only inter-laboratory evidence that exists. A multi-laboratory trial on a shared reference set, with acceptance criteria specified in advance for both potency and profile correlation, is the missing step before any OECD Test Guideline could be drafted.

<i class="fa-solid fa-flask"></i> **Run the cross-compartment experiment that does not exist.** Cell Painting of cell type A, nELISA of its conditioned medium, then Cell Painting of cell type B exposed to that medium. Both halves of the measurement exist and come from overlapping author groups ([PMID: 40202832](https://pubmed.ncbi.nlm.nih.gov/40202832/), [PMID: 41203862](https://pubmed.ncbi.nlm.nih.gov/41203862/)). This converts "both changed" into "one caused the other" and names the carrier.

<i class="fa-solid fa-arrow-right"></i> **Draft the four mechanistic chains as candidate Key Events.** Chains A, B and C have no AOP-Wiki counterpart. Lysosomotropism and the actin cytoskeleton have no Key Event at all, despite being, respectively, a documented confounder of the assay and its most distinctive channel.

<i class="fa-solid fa-arrow-right"></i> **Flag every mechanism claim with its benchmark.** An accuracy figure from BBBC021 (38 drugs, 12 classes) and one from JUMP (115,796 compounds) differ by 3.9-fold and are not comparable. Registry records should carry the benchmark next to the number.

<i class="fa-solid fa-flask"></i> **Settle whether a phospholipidosis filter is mandatory.** One 2026 screen had to deprioritise phospholipidosis before reporting its 74 hits ([PMID: 42472122](https://pubmed.ncbi.nlm.nih.gov/42472122/)). If a lysosomotropism filter is required for any mechanism claim, it should be a stated condition of the method rather than a step each group reinvents.

<i class="fa-solid fa-arrow-right"></i> **Obtain full text for five unresolved items:** the RTgill-W1 cytochemistry question, the Sherer full-text profile analysis, the Tromans-Coia five-vendor numbers, the Camilleri read-across design, and the open-access status of every Table 4 entry marked "Unverified".

---

## 11. How the search was done, and what was not read

Searching was done through PubMed with short queries of two to five words, because longer queries are ANDed and return nothing. Roughly 60 distinct queries were run along four axes: the protocol lineage and its named variants; cell systems (organoid, iPSC, primary hepatocyte, spheroid, fish, insect, parasite, algal); applications (hazard screening, read-across, mechanism, functional genomics, disease modelling, ecotoxicology); and analysis methods (batch correction, self-supervised learning, segmentation, aggregation, label-free prediction). Targeted negative searches were run for cross-compartment designs. AOP-Wiki was queried directly for "painting", "HTPP" and "phospholipidosis" in both Key Event and AOP scopes, plus a site-restricted web search. Five ECHA reports were downloaded in full from the EU Publications Office and text-searched. Two EFSA documents were located and quoted.

About 290 abstracts were screened, roughly 95 read closely, and nine read in full text, listed in the Limitations section. Every quote states whether it came from an abstract or from full text. No identifier or quote was invented; where a source could not be found, the report says so.

Not read: most single-compound application papers that use Cell Painting as a screening readout without changing the method; the pseudo-natural product chemistry literature beyond the two Schneidewind papers and the tubulin paper; non-English publications; preprints not indexed in PubMed; and the full numerical content of any paper available only as an abstract.


## Artifacts

- [OpenScientist final report](cell-painting-method-survey-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](cell-painting-method-survey-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](cell-painting-method-survey-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](cell-painting-method-survey-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](cell-painting-method-survey-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](cell-painting-method-survey-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](cell-painting-method-survey-deep-research-openscientist_artifacts/provenance_plot_2.png)

## Citations

1. PMID:27560178
2. PMID:24312513
3. PMID:37344608
4. PMID:43060252
5. PMID:39513413
6. PMID:38594452
7. PMID:34214450
8. PMID:36914634
9. PMID:41081626
10. PMID:32546035
11. PMID:40775081
12. PMID:31899216
13. PMID:42907469
14. PMID:39870862
15. PMID:37609130
16. PMID:40274798
17. PMID:42037520
18. PMID:40634302
19. PMID:39492484
20. PMID:40885286
21. PMID:40202832
22. PMID:42155335
23. PMID:42860082
24. PMID:39937625
25. PMID:39084786
26. PMID:42856423
27. PMID:42999173
28. PMID:39896617
29. PMID:42653284
30. PMID:42491669
31. PMID:35295155
32. PMID:42733011
33. PMID:36395727
34. PMID:42042522
35. PMID:42957788
36. PMID:39929956
37. PMID:42525712
38. PMID:39527652
39. PMID:39175778
40. PMID:42450000
41. PMID:35705591
42. PMID:42563577
43. PMID:28315521
44. PMID:37789738
45. PMID:37044265
46. PMID:39095341
47. PMID:39159848
48. PMID:43091947
49. PMID:42965598
50. PMID:42814138
51. PMID:41479047
52. PMID:32618075
53. PMID:40971841
54. PMID:42472122
55. PMID:35483669
56. PMID:39639168
57. PMID:40874998
58. PMID:40384930
59. PMID:41191910
60. PMID:39223397
61. PMID:38351939
62. PMID:42130941
63. PMID:40032995
64. PMID:39131344
65. PMID:42039510
66. PMID:39842856
67. PMID:38569218
68. PMID:42141265
69. PMID:34968420
70. PMID:42884036
71. PMID:41203862
72. PMID:38745696
73. PMID:40799808

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 87 |
| Resolved | 86 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 46 |
| Quoted claims found in source | 43 |
| Quoted claims **not** found in source | 3 |
| References weighed for topical relevance | 86 |
| On topic | 69 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.2823/858284` (1 mention) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:43060252` *(abstract only)*: "nearest-neighbor compounds had the same MOA at a 16-fold higher rate than expected by chance (Figure 2B, 21.2% observed versus 1.3% under label permutation)"
  - closest text in source: "Despite technical variability across 12 data-generating laboratories, more than 15% of compounds show statistically significant phenotypic activity, reproducibility drops only 34% versus single-laboratory data, and compounds sharing biological targets often show similar image-based profiles"
- `PMID:35483669` *(abstract only)*: "Both effects were prevented by pre-treatment of U-2 OS cells with pharmacological antagonists of their respective receptors"
  - closest text in source: "Both effects were prevented by pre-treating U-2 OS cells with pharmacological antagonists of their respective receptors"
- `PMID:39639168` *(abstract only)*: "the applicability of Cell Painting data for each MoA must be established separately"
  - closest text in source: "Cell Painting is a versatile tool that has been used in various applications, alone or with other -omics data, to decipher the mechanism of action of a compound, its toxicity profile, and other biological effects"