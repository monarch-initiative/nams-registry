# Working in nams-registry

Notes for an agent working in this repository. [README.md](README.md) says how
records and the schema are laid out and what `just` recipes exist;
[CONTRIBUTING.md](CONTRIBUTING.md) covers GitHub, LinkML and modeling practice.
This file holds what neither of those records: the judgment calls this registry
has settled, and the habits that keep a session from breaking things.

## Curation conventions

These were settled while curating papers from the Complement-ARIE Landscape
Analysis (see
[projects/COMPLEMENT_ARIE_DISEASE_PAPERS.md](projects/COMPLEMENT_ARIE_DISEASE_PAPERS.md)),
and they apply beyond that round.

**A single NAM can have multiple endpoints; create one record for the NAM.**
For example, a paper describing an organoid, a lesioned mouse and the chimera
made by grafting one into the other yields three records. Only the organoid
is a NAM: the mouse and the chimera are animal models, typed `AnimalModel`. An assay can be a readout or a
record, depending on the case. When a paper uses assays, stains, reporter
lines or behavioural batteries to measure its models, they are readouts on the
model's record, or entries in `applications`. When an assay is itself the NAM,
a named method used across many cell systems and studies, it gets a record of
its own: Cell Painting, or a ToxCast or CAMERA assay. Such a record takes the
NAMO type of the kind of system it runs on, as the CAMERA cell line assays do,
until NAMO separates a method from the system it measures
(monarch-initiative/namo#77). If a variant of a protocol differs enough that it looks like
its own system, say so rather than deciding silently — the granularity rule is
meant to be revisited with a case in hand.

**`namo_records/` holds more than NAMs.** It also takes animal models that are
used as references, such as a test that NAMs are meant to replace. They are
added through use cases, such as skin sensitisation, not by importing
DisMech's animal models in bulk. A mouse is not a NAM, and neither is a human
organoid grafted into one. People disagree on whether zebrafish models are
NAMs, and the registry does not take a side: `model.type` says what a model
is, and nothing in the path says whether it is a NAM.

**Do not rule a model out of a mechanism before reading the evidence.** A
disease can be modelled in more than one way, and several models on one
mechanism node is the point, not a duplication to avoid. A system built from
healthy donor lines can still carry mechanism evidence; a model that only
replaces a cell population can still speak to the causal chain. State what the
evidence supports, and put what it does not into `limitations`, `divergences`
and `fidelity` — not into a decision to leave the model out.

**When screening papers, document what a paper shows, but do not filter out a
paper based on incomplete information.** During this early stage of the NAMs
Landscape Analysis (November 2026), every method kind is a candidate for the
registry: in vitro, in silico, in chemico, bioanalytical, clinical,
epidemiological, animal, ecotoxicological. A paper is set aside only when no
method or model can be identified at all, and the reason is written down along
with whether the decision rested on the abstract alone, so it can be revisited.
Whether a paper has a DisMech anchor decides *where* its NAMs go, never whether
it is kept.

**Save rather than lose.** A record the schema cannot yet hold is still
written, and parked where it will not fail validation (currently
`projects/COMPLEMENT_ARIE_DISEASE_PAPERS/deferred-records/`, pending
[#90](https://github.com/monarch-initiative/nams-registry/issues/90)). Do not
discard curation work because the field for it does not exist yet; open the
schema issue and keep the record.

**A record from a paper may name two resources.** `scientific-literature`, and the
resource the paper was found through — each with the paper's DOI, and the
discovery resource carrying `accessed_on`:

```yaml
source_resources:
- resource: scientific-literature
  source_urls:
  - https://doi.org/10.7150/thno.80271
- resource: complement-arie-landscape-dashboard
  source_urls:
  - https://doi.org/10.7150/thno.80271
  accessed_on: '2026-11-13'
```

**When a record needs a property NAMO lacks, add it here and propose it to
NAMO at the same time.** The goal is for the NAMO schema to cover every
attribute of a NAM, but curation does not wait for NAMO. In order:

1. Add the property to `src/nams_registry/schema/nam_records.yaml`, in its own
   commit ahead of the records that use it (see the README).
2. Open an issue in [monarch-initiative/namo](https://github.com/monarch-initiative/namo/issues)
   proposing the property for the NAMO schema.
3. Cite that issue, as `monarch-initiative/namo#N`, in the property's
   description and in the pull request.
4. Once NAMO has the property and `pyproject.toml` pins a NAMO commit that
   includes it, move the values into each record's `model` and remove the
   property from `nam_records.yaml`.

Only the property moves. The NAM records in `namo_records/` stay in this registry.

## Working habits

- **Never commit to `main`.** Branch, then open a pull request when asked. A
  request to save work means a commit on a pushed branch, not a pull request.
  The exception is a completed `nam-mining-registry` round: once its records
  are written, the checks pass and the outcome is recorded, it is finished
  work and ends with a pull request without waiting to be asked (see the
  skill's "Opening the pull request").
- **Run `just test` before pushing**, not bare `pytest` — CI's `just test`
  checks the examples that pytest skips. `just validate-resources` too when
  records changed.
- **Do not run `pre-commit run --all-files`.** The fixing hooks rewrite files
  across the repository. Survey with read-only runs, or in a throwaway
  worktree.
- **In most cases, use `git rebase --onto origin/main` over a merge commit**
  and force-push with `--force-with-lease`. Do not merge `main` into a branch.

## Writing for GitHub

Every issue, comment and pull request body an agent writes opens with:

```
🤖 *Written by [Claude Code](https://claude.com/claude-code) for Ginnie Hench.*
```

Pull request descriptions also end with the generated-with-Claude-Code line,
and commit messages end with the `Co-Authored-By` trailer.
