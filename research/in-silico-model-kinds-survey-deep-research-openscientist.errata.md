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

## Three provenance files removed: full texts not licensed for redistribution

OpenScientist saved copies of the papers it read as `provenance_ont_*.html`, and
they were committed with the report's other artifacts. Three are full texts that no
open licence covers. Each is free to read in PMC, but PMC allows copying and
redistribution only for articles in its open-access subset, and none of these is in
it. They were removed from the tree on 2026-12-17; the report still lists and links
them, because a report's content and frontmatter are not edited (see the
[research README](README.md#rules)). Read each paper at its PMC link instead.

| Removed file | Paper | Status in Europe PMC | sha256 of the removed file |
| --- | --- | --- | --- |
| `provenance_ont_PMC6134852.html` | Conolly et al. 2017, Environ Sci Technol, doi:[10.1021/acs.est.6b06230](https://doi.org/10.1021/acs.est.6b06230), [PMC6134852](https://pmc.ncbi.nlm.nih.gov/articles/PMC6134852/) | NIH author manuscript (NIHMS1504135), not open access | `19282c90e009a05e6871b150c8798165d539726f6101e7ecf6e532d8792c2073` |
| `provenance_ont_chylek.html` | Chylek et al. 2014, WIREs Syst Biol Med, doi:[10.1002/wsbm.1245](https://doi.org/10.1002/wsbm.1245), [PMC3947470](https://pmc.ncbi.nlm.nih.gov/articles/PMC3947470/) | NIH author manuscript (NIHMS531515), not open access | `189792f9734f86c6501331947c61510b64af117c185f0f64685f5db75a376838` |
| `provenance_ont_PMC5079481.html` | Harris et al. 2016, Bioinformatics, doi:[10.1093/bioinformatics/btw469](https://doi.org/10.1093/bioinformatics/btw469), [PMC5079481](https://pmc.ncbi.nlm.nih.gov/articles/PMC5079481/) | Publisher's version, "© The Author 2016 … All rights reserved", not open access | `ebb41adf9d69c736c80ff351283bc42bb95be3ad6fc8f2c35ff8b2b7bbd45adf` |

The files remain in the repository's history, at commit 3ec65fa.

## The Machado provenance files are not the paper

`provenance_ont_machado.html` is a "Client Challenge" page and
`provenance_ont_machado_pmc.html` a reCAPTCHA page: the sites refused the
provider's download. They hold none of Machado et al. 2011
([PMC3285092](https://pmc.ncbi.nlm.nih.gov/articles/PMC3285092/), CC BY 2.0), so
they are no evidence for the quote the report takes from it. They are kept, because
they are the provider's output and hold no third-party text.
