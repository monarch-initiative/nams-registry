---
title: BimmoH Papers
status: IN_PROGRESS
description: >-
  Mine papers that BimmoH, the JRC's Biomedical Models Hub, tags with a
  specific kind of human-biology model for NAM records, one paper at a time
  through the registry's NAM mining. The review log records every paper
  screened, including those set aside.
tags: [BIMMOH, LITERATURE]
---

# BimmoH papers

Discussion: [#172](https://github.com/monarch-initiative/nams-registry/issues/172).

## Scope

[BimmoH](../resources/bimmoh.yaml) indexes 821,955 PubMed articles (dataset
v1.0.4) by the kinds of human-biology model they use. It has no record per
model: each article carries separate lists of model-kind, cell-line, anatomy
and disease tags, text-mined from its title and abstract, and nothing joins
them into a system. So BimmoH supplies papers, and every NAM record from it
is mined from a paper.

Most of its model tags ("cell line", "culture", "tissue") are too broad to
point at a system a record could describe. This project covers the papers
with at least one tag that names a specific kind of system, such as
organ-on-a-chip, microphysiological system, assembloid or PBPK: the list in
`SPECIFIC_TAGS` in
[scripts/bimmoh_candidates.py](../scripts/bimmoh_candidates.py). In dataset
v1.0.4 that is 9,327 papers, once retracted papers and those a record
already cites are left out.

The tags point to a paper; they are not evidence. A paper tagged
organ-on-a-chip may only mention one. Every fact in a NAM record comes from
the paper itself.

Papers the registry already cites are not mined again. They get a `bimmoh`
source from [scripts/write_bimmoh.py](../scripts/write_bimmoh.py).

## How a paper is processed

1. **List** the candidates: `uv run scripts/fetch_bimmoh.py`, then
   `uv run scripts/bimmoh_candidates.py`, which writes
   `tmp/bimmoh/candidates.tsv` (not committed; it is regenerated from the
   pinned dataset).
2. **Pick** papers from the top of the list into the review log, a few at a
   time. The list is ordered open-access papers first (their full text can
   be cached as evidence), research articles before reviews, papers with a
   tag other than organoid before organoid-only ones (the registry already
   holds many organoid records), then newest first. The order is for
   picking, not a screen: a paper low in the list is not ruled out.
3. **Screen** each one from its abstract, by the rules of the
   [Complement-ARIE project](COMPLEMENT_ARIE_DISEASE_PAPERS.md#screening):
   every kind of method or model is kept, and a paper is set aside only when
   there is nothing to extract. Record whether the decision rested on the
   abstract alone.
4. **Mine** each paper kept with the `nam-mining-registry` skill and
   `just nam-mining-registry`, which decides whether the paper earns a
   deep-research run or a record written straight from the paper.
5. **Add** the NAM records to `namo_records/`, and record the outcome in the review
   log.

A record from a BimmoH paper names two resources, as the project
instructions in [CLAUDE.md](../CLAUDE.md) set out: `scientific-literature`
with the paper's DOI link, and `bimmoh` with the paper's BimmoH page
(`https://bimmoh.eu/detail/<PMID>`) and `accessed_on`. Because its URL is a
BimmoH page, `write_bimmoh.py` treats that entry as its own and keeps it up
to date.

## The review log

This project's [review log](BIMMOH_PAPERS/review-log.tsv) has one row per
paper picked. A paper not in it has not been looked at.

| Column | Contents |
|---|---|
| `pmid`, `doi`, `title` | From the BimmoH dataset |
| `bimmoh_tags` | The paper's tags from `SPECIFIC_TAGS`, separated by `;` |
| `screen` | Empty until screened; then `kept` or `set-aside` |
| `screen_reason` | For `set-aside`, which reason applies, and whether it rested on the abstract alone |
| `method_kinds` | The kinds of method or model the abstract shows, as in the Complement-ARIE log: `in-vitro`, `in-silico`, `in-chemico`, `bioanalytical`, `clinical`, `epidemiological`, `animal`, `ecotox` |
| `research_report` | The deep-research report in `research/`, if the paper had a run |
| `registry_outcome` | Empty until processed; then `added`, `duplicate` or `deferred`, as in the Complement-ARIE log |
| `nam_ids` | The ids of the records in `namo_records/` the paper led to, separated by `;` |
| `note` | Anything a later reader needs |
| `updated_on` | The date of the last change to the row, as `YYYY-MM-DD` |

## Progress

No papers picked yet (2026-12-17). The first batch, five papers, is
[#174](https://github.com/monarch-initiative/nams-registry/issues/174).
