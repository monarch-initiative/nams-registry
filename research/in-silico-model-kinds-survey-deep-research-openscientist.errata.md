# Errata: in-silico-model-kinds-survey-deep-research-openscientist.md

## Reference validation ran after the run, not during it

The run (OpenScientist job `10abd2ab-cf70-4a60-8cc0-09e29a03af58`, 3 iterations,
`just model-kind-survey openscientist in_silico_models --timeout 7200 --param max_iterations=3`)
finished and wrote the report and its artifacts. The client then failed before
reference validation, because the worktree's virtual environment was rebuilt
(Python 3.14 to 3.13) while the run was in progress, and it could not import
`linkml-reference-validator`. So the report has no `reference_validation` block
in its frontmatter.

The report was not edited (sha256 `caf31a53bc08d2273be833cb004f04afbe51855d6c896626df36fc826f11ae5a`).
Validation was run on it separately on 2026-12-11:

    deep-research-client validate-references research/in-silico-model-kinds-survey-deep-research-openscientist.md --cache-dir references_cache

with `linkml-reference-validator` 0.8.0. Result:

| Outcome | Count |
| --- | --- |
| References checked | 133 |
| Resolved | 133 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |

The validator checked **no quotes**. The report marks its quotes with "EXACT:",
"abstract" or "PDF-extract", not in a form the validator attributes to a
reference, so every quote still needs checking against its source by hand.

The run was submitted from commit b9f31d9. The branch was rebased during the
run; the template, spec and vars script are identical at the rebased commit.

## Corrections

- **Finding 6 and "Proposed follow-up actions"** say NAMO's `PBPKModel` cites
  Teorell and that the citation needs correcting. NAMO cites no Teorell paper
  on `PBPKModel` or anywhere else. The finding about the error in Jones and
  Rowland-Yeo 2013's reference 5 is a claim about that paper, and is unchecked.
