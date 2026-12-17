# Deep research

Reports written by [deep-research-client](https://pypi.org/project/deep-research-client/),
kept here as provenance for the resource records they informed.

```
research/<stem>-deep-research-<provider>.md              the report
research/<stem>-deep-research-<provider>_artifacts/      the provider's own output files
research/<stem>-deep-research-<provider>.errata.md       corrections found after the run
```

The `<stem>` is `<first author><year>-<short topic>`. A report is filed under the name
of whoever wrote the thing it is about, because that is what someone looking for it
will know. Do not use an article id from the tail of a DOI: `kfae159` identifies this
paper perfectly and means nothing to a reader.

A report names its own `_artifacts/` directory in its frontmatter and body, so renaming
one means renaming the directory and updating those paths together. That is the single
mechanical edit a report may receive — see the rules below.

## What a report is for

A report is a lead, never a source. It is one model's reading of a paper, and it is
wrong often enough that nothing in it may be copied into a resource record on its
authority alone.

To use a report:

1. Read it, including the `reference_validation` block in its frontmatter. A
   `confabulation_rate` of 0 means the citations it gave resolve — it does not mean
   the claims around them are right.
2. For each fact worth keeping, read the primary source. For a report about a single
   paper, that means the paper itself and its supplementary material.
3. Write the fact into the resource record from the source, not from the report.
4. Say in the pull request which report informed the record, and name the provider and
   model (both are in the report's frontmatter).

## Where a report lives

A report lives in the repository that holds the records it informs. Most of the
registry's papers are processed through
[DisMech](https://github.com/monarch-initiative/dismech), so most reports are not
here:

- **Run on a DisMech entity** — a disease entry, a module, a comorbidity, a drug or
  model within a disease. DisMech's `just research-*` recipes write the report into
  DisMech's own `research/` and it is committed there. A registry record informed by
  one names it by URL; it is not copied here.
- **Run on a paper** — no DisMech entity, so no DisMech recipe applies. The report
  belongs here, with the records it informs.

Nothing moves a report between the two repositories. DisMech's recipes write only to
DisMech's `research/`, and none of them mentions this registry.

Two consequences worth knowing before sending a paper to DisMech:

- **Every DisMech recipe is keyed on a DisMech entity, and none takes a PMID or DOI.**
  `just research-disorder` requires `kb/disorders/<name>.yaml` to exist and stops if it
  does not. A paper with no DisMech anchor cannot be run through them. Run it from
  here instead, with `just nam-mining-registry` (below).
- **A report from a bare `just deep-research` call carries no `template_file`** in its
  frontmatter, because no template file produced it. Record the prompt in the pull
  request instead. A `just nam-mining-registry` report names its template and every
  variable.

## Mining a paper for NAM records

`just nam-mining-registry` asks a provider to describe each method or system in one
paper well enough to write one NAM record per system, and to report the mechanisms
the paper establishes in the paper's own terms. It does not map them onto DisMech,
AOP-Wiki or any other knowledge base unless the paper's spec asks for it.

```bash
just nam-mining-registry-prompt <slug>            # print the prompt; costs nothing
just nam-mining-registry openscientist <slug>     # run it; spends credit
```

- [templates/nam_mining_registry.md](../templates/nam_mining_registry.md) is the
  template, and `templates/nam_mining_registry/<slug>.yaml` is the spec for one paper:
  its systems, the claims worth checking, and what the systems do not model.
- The record field definitions in the prompt are generated from
  `src/nams_registry/schema/nam_records.yaml` and NAMO at run time, by
  [scripts/nam_mining_registry_vars.py](../scripts/nam_mining_registry_vars.py), so the
  prompt and the schema cannot disagree.
- The recipe refuses to run while the template, the spec or that script has
  uncommitted changes, so a report can be traced to the revision that produced it. It
  refuses to overwrite a report.
- The `nam-mining-registry` skill
  ([.claude/skills/nam-mining-registry/SKILL.md](../.claude/skills/nam-mining-registry/SKILL.md))
  says when a paper earns a run and how to write its spec.

The DisMech counterpart is dismech's `nam-mining-dismech` skill, which starts from
named DisMech nodes and tests a paper's systems against them.

## Surveying a method

`just nam-method-survey` asks a provider for a broad overview of one method across
its literature, where `just nam-mining-registry` reads one paper closely. Run the
survey first when a method has many papers and it is not yet clear which of them to
mine.

```bash
just nam-method-survey-prompt <slug>            # print the prompt; costs nothing
just nam-method-survey openscientist <slug>     # run it; spends credit
```

It asks for the method's variants, how the method changed over time and what each
step improved, who develops and uses it, its contexts of use, what it has
established, its limits, its public data and software, and a table of the papers
worth mining one at a time. Findings are reported in the papers' own terms.
Mechanistic chains are built from the evidence first, and only then compared with
AOP-Wiki, so that a chain with no counterpart there is reported as a candidate for
a new pathway.

- [templates/nam_method_survey.md](../templates/nam_method_survey.md) is the
  template, and `templates/nam_method_surveys/<slug>.yaml` is the spec for one
  method: a working definition, the scope, seed papers with their identifiers, a
  starting list of variants, and the specific questions. The spec also holds what
  is particular to the method's kind, so that the template fits an assay, an in
  silico model or an organ-on-chip alike: what a variant can change, the measures
  an improvement is reported in, the contexts of use to look for, and the kinds of
  data and software.
- Every variable is hand-written; nothing is generated from the schema, because a
  survey fills no record.
- The run uses the same recipe as `just nam-mining-registry`, so it also refuses to
  start from uncommitted files or to overwrite a report.
- Both kinds share their spec loading and command line, in
  `src/nams_registry/templated_research.py`. A spec field must be text: a list is
  written as a `|-` block, and a native YAML list is refused.
- A survey report is a lead like any other. Its table of papers is a list of
  candidates for per-paper specs, not a set of facts for records.

## Surveying the definitions of NAMO's model kinds

`just model-kind-survey` asks a provider, for each kind of model under one NAMO
class, for the primary sources that define it in a sentence that can be quoted
exactly, the paper that founded it, its boundaries with the neighbouring kinds, and
the kinds NAMO does not have. It was set up for
[monarch-initiative/namo#87](https://github.com/monarch-initiative/namo/issues/87),
which surveys the subclasses of `InSilicoModel`, so that each NAMO class can cite
where its definition comes from.

```bash
just model-kind-survey-prompt <slug>            # print the prompt; costs nothing
just model-kind-survey openscientist <slug>     # run it; spends credit
```

- [templates/model_kind_survey.md](../templates/model_kind_survey.md) is the
  template. It holds the rules for choosing a defining source, which are the same
  for every kind: an explicit, quotable definition; current usage in biomedicine or
  toxicology; open access. `templates/model_kind_surveys/<slug>.yaml` is the spec:
  the NAMO `parent_class`, the scope, notes on particular kinds (including what
  earlier reading already found), the boundaries to examine, candidate adjacent
  kinds, and the specific questions.
- The kinds are not listed in the spec. They are generated, with NAMO's current
  wording and links, from the NAMO that `pyproject.toml` pins, as every concrete
  descendant of `parent_class`. Check the pin before a run: a kind NAMO added after
  it is not surveyed.
- The run uses the same recipe as `just nam-mining-registry`, so it also refuses to
  start from uncommitted files or to overwrite a report.
- The report is a list of leads. Every quote it proposes is checked word for word
  against the paper's full text before it is recorded in NAMO, as `source` or
  `alt_descriptions` on the class, following NAMO's CONTRIBUTING.md.

## Rules

- **Reports are committed.** They are provenance, and a provider run costs real money
  and real time.
- **Never edit a report's content or its provider frontmatter.** They record what was
  produced and what produced it, and an edited report no longer does. Corrections go in
  a sibling `.errata.md`, however obviously wrong the report is.
- **The one permitted edit is a report's own `_artifacts/` paths**, when the report is
  renamed and those paths would otherwise dangle. It changes no claim and no provenance
  fact. Record it in the `.errata.md` with the before and after checksums, so the file
  can still be shown to be the provider's output.
- **Commit an artifact only if its licence allows redistribution.** A provider may
  save copies of the papers it read (`provenance_ont_*.html`). Keep one only when the
  paper is open access (Europe PMC's `isOpenAccess`); a PMC author manuscript or an
  "all rights reserved" article is free to read but not to republish. Remove the
  file, leave the report as it is, and list the removal in the `.errata.md` with the
  file's sha256 and the paper's PMC link.
- A report informs a resource record; it is never cited by one. Resource `publications`
  cite the paper, not the report.

## Checking a report

A report is a lead, so some of its claims get checked against the primary source, and
a check worth doing twice is worth committing. When checking one meant running
something, that goes in a directory named for the report's stem and what it derives --
`cable2025-ipp-panel/` beside `cable2025-nam-...-openscientist.md` -- holding the
scripts, their committed output, and a README saying what the numbers are and what
they do not settle.

- **The errata states the finding; the directory shows the work.** A reader who only
  wants the correction reads the errata. A reader who doubts it re-runs the scripts.
- **Commit the output, not the inputs.** A publisher's supplementary file is
  re-downloadable; pin its checksum and gitignore the file. Output that is committed
  turns a later re-run into a diff, which is the point.
- **A derivation directory is not a report** and is not subject to the no-editing
  rule. It is ordinary repository content: fix it, improve it, delete it when the
  claim it supports is gone.
- **It records what it could not settle.** A disagreement between a paper and its own
  supplement is not resolvable by reading the supplement harder, and a directory that
  quietly picks one number is worse than no directory.

## Reports

| Report | Subject | Informs |
|---|---|---|
| `cable2025-nam-systemic-toxicity-toolbox-deep-research-openscientist.md` | Cable et al. 2025, *Advancing systemic toxicity risk assessment: evaluation of a NAM-based toolbox approach*, Toxicol Sci 204(1):79-95 ([10.1093/toxsci/kfae159](https://doi.org/10.1093/toxsci/kfae159), PMID:39693112) | four NAM records and four resources, in [#101](https://github.com/monarch-initiative/nams-registry/pull/101). Checked by [`cable2025-ipp-panel/`](cable2025-ipp-panel/README.md) |
| `cell-painting-method-survey-deep-research-openscientist.md` | Cell Painting and its variants, surveyed as a method from the spec `templates/nam_method_surveys/cell_painting.yaml`. About 290 abstracts screened and nine papers read in full; one reference and three quotes did not validate, listed at the end of the report | the choice of which Cell Painting variants get their own NAM record, and which papers are mined one at a time (its Table 4). Records are written from the papers, not from this report |
| `in-silico-model-kinds-survey-deep-research-openscientist.md` | The ten subclasses of NAMO's `InSilicoModel` and adjacent kinds, surveyed for defining sources from the spec `templates/model_kind_surveys/in_silico_models.yaml` ([monarch-initiative/namo#87](https://github.com/monarch-initiative/namo/issues/87)). 133 references, all resolved; no quotes machine-checked, see the errata | the `source` or `alt_descriptions` of NAMO's in silico classes, after each quote is checked against its source |
