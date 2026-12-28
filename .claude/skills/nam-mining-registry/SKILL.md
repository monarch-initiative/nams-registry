---
name: nam-mining-registry
description: >
  The registry's NAM mining: take one paper, named by PMID or DOI, to NAM
  records in namo_records/, through a committed spec in
  templates/nam_mining_registry/ and a deep-research run when the paper earns
  one. Use when asked to mine, mill or screen a paper for NAMs; when a paper's
  systems need describing for the registry; when deciding whether a paper earns
  an OpenScientist run or a record written straight from the paper; and when
  authoring a `templates/nam_mining_registry/<slug>.yaml` spec. Its
  DisMech-anchored sibling is dismech's `nam-mining-dismech`, which tests a
  paper's systems against named DisMech nodes.
---

# NAM mining (registry)

One paper in, and one of three things out: NAM records written straight from the
paper, a spec plus a run that the records are then written from, or a recorded
reason for neither. Whatever the route, the work ends as a pull request here,
with a row in the project's review log when the paper belongs to a project.

This is the registry-first half of NAM mining. The question it answers is *what
methods does this paper hold, and what does each record need?* Whether a method
also informs a DisMech mechanism node is the other half, dismech's
`nam-mining-dismech`, and it is asked second, never first. A paper with no
DisMech anchor is a normal registry paper, not a lesser one.

## The triage gate

Read the abstract, and the full text when there is one. Then decide.

| The paper | Outcome |
|---|---|
| One method or system, described plainly enough in the paper to write its record | **Record only.** Write it from the paper. No run. |
| Several separable systems, variants that might or might not be separate records, or a validation story spread through the full text | **Run.** Author the spec and run it; write the records from the paper, using the report as a guide to where things are. |
| No method or model identifiable at all (an editorial, a policy piece) | **Set aside**, with the reason and whether the abstract alone decided it. |

Rules this table must not be read against, all from the registry's
[CLAUDE.md](../../../CLAUDE.md):

- **Every kind of method is a candidate**: in vitro, in silico, in chemico,
  bioanalytical, clinical, epidemiological, animal, ecotoxicological. A paper is
  set aside only when no method can be identified at all.
- **One record per NAM**, however many endpoints it has. Assays, stains, reporters
  and analysis pipelines are readouts on a record, not records. When a variant
  looks like its own system, say so rather than deciding silently.
- **Save rather than lose.** A record the schema cannot hold is still written and
  parked in the project's deferred-records directory, with a schema issue.

**Access bounds the run.** Without full text a run can only quote the abstract.
For an abstract-only paper, prefer a record written straight from the abstract,
with `text_consulted` saying so.

Recurring shapes the DisMech side has already decided (QSAR and read-across, PBPK
and IVIVE bridges, docking without wet confirmation, validation-only findings,
mixed-species co-cultures) are listed in dismech's `nam-mining-dismech` skill,
"Shapes already screened once". For the registry every one of them is a record.
Read that table to know which DisMech issue to cite in `dismech_status`, not to
decide whether the paper is kept.

## Authoring the spec

`templates/nam_mining_registry/<slug>.yaml`. The slug is
`<first_author>_<year>_<short_subject>`, as in `ringers_2026_3d_cell_painting`.
`stem` names the report: `<first author><year>-<short topic>`, the convention in
[research/README.md](../../../research/README.md).

**Cache the paper before drafting anything**, so every quote in the spec and in
the returned report can be checked offline:

```bash
just fetch-reference PMID:<id>      # writes references_cache/PMID_<id>.md
```

The fetcher caches full text only where the licence allows it. An author
manuscript or a paywalled paper is cached as its abstract, and stays that way.

Seven fields are written by hand, and
[`scripts/nam_mining_registry_vars.py`](../../../scripts/nam_mining_registry_vars.py)
refuses a spec that is missing one.

| Field | What goes in it |
|---|---|
| `reference` | Authors, title, journal, year, PMID and DOI, from PubMed or the cached reference |
| `access` | Whether full text is cached, stated plainly, and so where quotes may come from |
| `paper_summary` | What kind of paper this is (a methods paper, a primary study, a validation study) and whether it studies a disease or only uses one as a vehicle |
| `systems` | One numbered entry per separable system, with its readouts named as readouts. Put granularity questions here as questions ("say whether these two cell lines are one system or two") |
| `claims_to_verify` | The findings worth quoting, with the paper's own numbers asked for |
| `does_not_model` | Per system, the authors' own caveats first |
| `dismech_handoff` | Either "None", with an instruction not to map onto any knowledge base, or the named DisMech nodes to test. See below |

The eighth variable, `record_field_definitions`, is generated from
`src/nams_registry/schema/nam_records.yaml` and the NAMO schema it imports, so
the prompt describes each field exactly as the schema that validates the record
does. Never write it into a spec; a test stops that. To read what a run will be
told:

```bash
uv run python scripts/nam_mining_registry_vars.py <slug> --format fields
```

### The DisMech field

The default is "None". The run then reports mechanisms in the paper's own terms,
and a mechanism no knowledge base holds stays a finding rather than being fitted
to the nearest existing pathway. This holds for AOP-Wiki as much as for DisMech:
an existing AOP or node must never shape how the paper's evidence is read. Coverage
is checked afterwards, by a person, and a mechanism with no home is a candidate
for a new one.

Name DisMech nodes in `dismech_handoff` only when the paper was chosen because
of them. If the DisMech question is the main one, use dismech's
`nam-mining-dismech` instead, which searches for the anchors and the
near-misses.

## The procedure

1. **Triage** against the gate. For record-only or set-aside, skip to step 8.
2. **Cache** the paper and **read** it.
3. **Author** the spec.
4. **Preview** the prompt, which costs nothing:
   `just nam-mining-registry-prompt <slug>`
5. **Stop and show the user the spec and the triage decision.** A run spends
   credit and takes up to two hours. Do not start one without their approval.
6. **Commit** the template, the spec and the vars script if any changed. The
   recipe refuses to run while they have uncommitted changes, so that the
   report's frontmatter (the template path and every variable) can be traced to
   a revision.
7. **Run** on approval:
   `just nam-mining-registry openscientist <slug>`.
   It writes `research/<stem>-deep-research-<provider>.md` and its `_artifacts/`,
   and checks every reference against `references_cache/`. It refuses to
   overwrite a report; a second run needs a new `stem`. Extra arguments go to the
   client, e.g. `--param max_iterations=8`.
8. **Write the records**, from the paper. See below.
9. **Record** the outcome, push the branch and **open the pull request**. See
   below.

## Using the report

A report is a lead, never a source. The rules are in
[research/README.md](../../../research/README.md); the ones that matter here:

- **Check each quote yourself** against `references_cache/PMID_<id>.md`. The
  report's `reference_validation` block says its identifiers resolve. It does not
  say a quote is in the paper, or that it supports the claim it is attached to.
- **Write each fact into the record from the paper**, not from the report.
- **Never edit the report.** A correction goes in a sibling `.errata.md`.
- **Commit the report and its `_artifacts/`**, and add a row to the table at the
  end of research/README.md.
- **Report the negatives**: a claim the paper does not support, a system the
  brief listed that the paper lacks, a FAILS_TO_RECAPITULATE row. These are
  results.

## Writing the records

One file per system in `namo_records/`, animal models included (`CLAUDE.md` says
which belong there). The field definitions the run was given are the
ones the record is validated against, so the report's per-system sections map
onto the record directly.

- `model` takes the most specific NAMO type that fits, and describes the
  system. A cellular model is typed by its culture format (a culture at the
  air-liquid interface is an `AirLiquidInterfaceCulture`), and how its cells
  were obtained goes in `cell_source` as `CellSourceEnum` values, with any
  detail in `cell_source_description`. A model whose cells came from more than
  one source or tissue lists `cell_populations`. What was particular to the
  paper's study (its treatments, endpoints and comparators) stays in the
  description, applications and limitations until a record has somewhere to
  hold a NAMO `Study` (#110).
- Each `applications` and `limitations` statement carries `quotes`, each with
  its `snippet` and the one `reference` it is from. `text_consulted` says, per
  paper, whether the full text or only the abstract was read.
- `source_resources` names `scientific-literature`, and also the resource the
  paper was found through when there is one, as CLAUDE.md shows.
- `dismech_status` is left out for a NAM that DisMech has never touched, which
  is the case for a paper mined with no DisMech section. Do not write that the
  NAM has no anchor when nobody has looked. Add it later, when DisMech curates
  or screens the NAM.

Then check, in this order:

```bash
just validate-terms namo_records/<file>.yaml       # network; commit what it adds to cache/
just validate-references namo_records/<file>.yaml  # network; commit references_cache/
just check-snippets --strict               # every quote is in its reference
just test
```

A record the schema cannot hold is still written. Park it in the project's
`deferred-records/` directory and open the schema issue. When the missing
property belongs in NAMO, follow the four steps in CLAUDE.md: add it to
`nam_records.yaml` in its own commit, and propose it to NAMO at the same time.

## Recording the outcome

- **A paper in a project corpus** (Complement-ARIE, the *Toxicology* special
  issue) gets its row in that project's review log updated. The columns are
  defined on the project page, e.g.
  [projects/COMPLEMENT_ARIE_DISEASE_PAPERS.md, "Review log columns"](../../../projects/COMPLEMENT_ARIE_DISEASE_PAPERS.md#review-log-columns);
  read them there. Leave the DisMech columns empty when DisMech was not
  consulted. Update the TSV, not the shared review-log page, which is the
  team's.
- **A paper in no corpus** has no row to update. The records, the spec and the
  report are its trail.
- **A set-aside** is recorded with its reason and whether the abstract alone
  decided it, so it can be revisited.

Follow CLAUDE.md for the branch: never commit to `main`, run `just test` before
pushing, and `just validate-resources` when records changed.

## Opening the pull request

A mining round ends with a pull request, not with a pushed branch. CLAUDE.md's
rule that saving work means a commit on a pushed branch is about work in
progress; a round that has produced records, passed the checks and recorded its
outcome is finished work, and it is reviewed as a pull request without waiting
to be asked. What still waits for the user is the triage decision before a run
(step 5) and the granularity calls, not the pull request.

Open it after the checks pass. The body opens with the 🤖 line CLAUDE.md
prescribes, ends with the generated-with-Claude-Code line, and says:

- **Which paper**, with its DOI and PMID, and **the triage decision**: a run, a
  record written straight from the paper, or a set-aside with its reason. For a
  record-only round say why there was no run — for an abstract-only paper, that
  the fetcher cached the abstract alone.
- **Which report informed the records**, with the provider and model from the
  report's frontmatter, where there was a run.
- **One line per record**, naming its NAMO type, or saying the type is absent
  and why.
- **The negatives**: a claim the paper does not support, a system the brief
  listed that the paper lacks, a readout the abstract names but does not
  describe. These belong in the body, not only in the record's `limitations`.
- **The granularity calls**, including the ones the user settled and the ones
  left open for a reviewer.
- **Every issue filed alongside**, as `monarch-initiative/namo#N` or a schema
  issue here, and what each record does in the meantime.

A set-aside is also a pull request when it leaves a trail to commit — a review
log row, a cached reference. A set-aside that changed no file has nothing to
open one from; report it to the user instead.

## What the run cannot be asked to settle

These stay with a person and are surfaced, not resolved in the spec:

- **Granularity.** The report ends with a list of granularity questions. Bring
  them to the user with the case in hand; do not pick silently.
- **Whether DisMech or AOP-Wiki holds the mechanism.** That is a second step,
  after the records exist.
- **A new schema property.** Write the record, park it, open the issue.

## Related skills

- dismech's `nam-mining-dismech`, for testing a paper's systems against named
  DisMech nodes once its registry records exist.
- `aop-wiki`, for checking afterwards whether AOP-Wiki covers a mechanism the
  paper established.
