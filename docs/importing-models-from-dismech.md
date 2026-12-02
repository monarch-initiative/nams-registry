# Importing models from DisMech

[DisMech](https://monarch-initiative.github.io/dismech/) curates disease
mechanisms, and along the way it curates the models a paper used to establish
something about one. That makes it the largest single supply of candidate NAM
records available to this registry, and a secondary source: a model is in
DisMech because a disease needed it, not because anyone set out to inventory
methods.

`just dismech-model-inventory <entry>` reads what is there and reports it as
candidate NAMs. It is **read-only**: it writes nothing to `nams/`, and the
decisions it surfaces belong to a curator. This page is the logic it follows,
so that a candidate list can be read knowing what was decided mechanically and
what was deliberately left open.

The mapping itself — which DisMech type becomes which NAMO class, which field
feeds which — is `conf/dismech_model_crosswalk.yaml`, and changing it is a
change to that file rather than to a script.

Every count on this page was measured at DisMech `f153783`, the commit
`pyproject.toml` pins, on 2 December 2026. They will drift as DisMech is
curated: re-run the inventory rather than trusting them.

## Where models come from

Models are **not** read from the pathograph. They are read from three
top-level list slots on a DisMech entry:

| Slot | Holds |
|---|---|
| `experimental_models` | non-animal experimental systems: in vitro, ex vivo, cell-free |
| `computational_models` | in silico models and defined approaches |
| `animal_models` | whole-animal models, both regulatory test methods and disease-mechanism models |

The pathograph is a separate structure. The link between the two runs the
other way: a DisMech model may carry `modeled_mechanisms`, a
`ModelMechanismLink` pointing at the mechanism nodes it is held to model, with
fidelity, model scale and typed divergences. This registry has no slot for any
of that yet ([#110](https://github.com/monarch-initiative/nams-registry/issues/110)),
so a candidate carrying one is flagged rather than quietly flattened.

Both disease entries and mechanism modules are read:

| Source | Files | Model instances |
|---|---|---|
| `kb/disorders` | 4,253 | 5,299 — 3,652 animal, 1,521 experimental, 126 computational |
| `kb/modules` | 244 | 89 — 29 experimental, 36 computational, 24 animal |

Modules are 1.7% of the supply but a fifth of the computational models, so they
are worth reading even though the disease entries dominate.

## The three passes

Collection is not disease-at-a-time. Nothing is compared while DisMech is being
read; the comparisons happen afterwards, over everything at once.

```mermaid
flowchart TD
    A[Pass 1: harvest<br/>one file at a time] --> B[5,388 model instances<br/>flat list, nothing grouped]
    B --> C[Pass 2: group<br/>all instances at once]
    C --> D[5,274 candidate NAMs]
    D --> E[Pass 3: compare<br/>one candidate at a time]
    E --> F[44 matched a record<br/>5,230 not in the registry]
```

### Pass 1 — harvest

For each file in `kb/disorders/` and `kb/modules/`, for each of the three slots
the crosswalk marks `in_scope`, for each model in that slot: record the entry,
the slot, the position, the name, the DisMech type, the publication, whether it
carries evidence, whether it carries a `ModelMechanismLink`, and the
description.

A field present on a model and absent from the crosswalk's `fields` is reported
as unmapped rather than dropped silently, so a new DisMech slot surfaces as a
question instead of disappearing.

### Pass 2 — group instances into candidates

DisMech curates a model once per disease that uses it, so the same model appears
in several entries. An instance is therefore not yet a NAM, and grouping comes
before anything else.

```mermaid
flowchart TD
    A[a model instance] --> B{does DisMech<br/>give it a name?}
    B -- no --> C["its own candidate, keyed<br/>entry:slot:index"]
    B -- yes --> D["name keys:<br/>the whole name, and the<br/>name outside any parentheses"]
    D --> E{do those keys reach<br/>an existing candidate?}
    E -- "one" --> F[join it]
    E -- "two" --> G[join the first<br/>and merge the second into it]
    E -- none --> H[start a new candidate]
```

Grouping is decided on **names alone**. The DisMech type, the slot, the
publication and the description play no part in it; where they disagree inside
a candidate, that becomes a question.

Where an instance's keys reach two candidates they are merged, so grouping does
not depend on the order instances arrive in.

### Why a bracketed fragment is never grouped on

A name's parentheses often hold a second name for the same method —
`(h-CLAT)`, or the registry's own "Interleukin-8 Reporter Gene Assay **(IL-8
Luc assay)**". They just as often hold a qualifier that unrelated models share:
a species, a guideline, a mouse strain, a Cre driver, a protocol.

```mermaid
flowchart TD
    A["Human Cell Line Activation Test (h-CLAT)"] --> B["name keys<br/>used for grouping and firm matches"]
    A --> C["acronym keys<br/>never used for grouping"]
    B --> D["humancelllineactivationtesthclat<br/>humancelllineactivationtest"]
    C --> E{"certainly not a name?<br/>a species, a guideline,<br/>a bare number"}
    E -- yes --> F[discarded]
    E -- no --> G["hclat — matches the registry<br/>as a check, and raises a<br/>question where shared"]
```

Nothing in the text separates a second name from a qualifier reliably. "IL-8
Luc assay" is three words with capitals and a digit; so is "2D monolayer
culture". So the filter removes only what is certainly not a name, and the
safety is structural instead: a fragment cannot merge two models, and a
registry match made through one is reported as a check.

That matters because grouping on fragments merged real models. `(Nothobranchius
furzeri)` alone made **nine distinct killifish models** into one candidate —
an aging epigenome, a kidney marrow, a stab-wound injury, an APRT heterozygote
— and `(CRISPR/Cas9)` merged five more. Across DisMech **no acronym key equals
any instance's name key**, so grouping on them never once joined two namings of
the same model. It only ever merged, and a merged candidate is reported under
one name: the others are invisible, and nobody imports them.

Where two candidates do share a fragment, both are asked about it instead. That
is 55 candidates.

Normalising a name drops case, punctuation, accents and trademark marks, and
spells out Greek letters, so `α-Sens®` and `alpha-sens` are one key. Keys are
compared only for equality, never as substrings: searching for "SARA" inside
other names finds a tumour organoid, and "lymph node" finds a hyaluronan
organoid, so substring matching invents duplicates.

**A nameless model stands alone.** With no name there is nothing to group or
match on, so each is its own candidate and carries a question asking for a name
from its description. There are 420 of them.

### Pass 3 — compare each candidate with the registry

The records in `nams/` are indexed once. Each record's id, name and synonyms
give *name* keys; the fragments inside their parentheses give *acronym* keys,
kept apart for the same reason as on the DisMech side; each name's
distinguishing words give a token set; and every reference CURIE maps to the
records citing it, which catches a NAM the registry holds under a quite
different name.

Each candidate is then tested in order of firmness, stopping at the first hit:

| Order | Test | Reported as | Firm? | Count |
|---|---|---|---|---|
| 1 | name key ↔ registry name | `name` | yes | 6 |
| 2 | name key ↔ registry's bracketed fragment | `registry acronym, check` | no | 3 |
| 3 | bracketed fragment ↔ registry name | `acronym, check` | no | 1 |
| 4 | bracketed fragment ↔ registry's bracketed fragment | `acronym both sides, check` | no | 2 |
| 5 | the token sets are equal | `name` | yes | 0 |
| 6 | one token set contains the other | `partial name, check` | no | 32 |
| 7 | a cited publication matches a record's reference | `publication only, check` | no | 0 |
| 8 | nothing matched | — | — | 5,230 |

Only a whole name on both sides, or equal distinguishing words, is treated as
settled — **6 of 5,274 candidates**. Everything else is reported for a curator
to confirm, because the two ways of being wrong do not cost the same: a missed
match duplicates a record, which a reviewer sees, while a wrong match hides a
NAM that should have been imported, which nobody sees.

Word-level matching exists because whole-string keys miss real overlaps — the
registry's "KeratinoSens test method" is DisMech's "KeratinoSens" — so a
name's distinguishing words are compared with the kind-of-thing words (`test`,
`method`, `assay`, `model`, `system`, `in vitro`) dropped.

## The questions the inventory raises

Each of these is attached to the candidate, in the `questions` column of the
TSV and as a list in the markdown report. The inventory decides none of them.

- **Instances citing different papers**: they may be different models sharing a
  name, or one model with several papers. 62 candidates span more than one
  DisMech entry and 20 of those cite more than one paper.
- **No publication on any instance.**
- **No name**, so the candidate was not grouped with anything.
- **A bracketed fragment shared with another candidate**, which may be a second
  name for one model or a qualifier two models share.
- **One name, instances in two slots**: either DisMech types the same model two
  ways or they are two models sharing a name. None at `f153783`; there were two
  a day later.
- **A plural name**, which may be a group of models rather than one NAM.
- **An `animal_models` instance**, because the slot holds regulatory test
  methods, which this registry collects as NAM-adjacent, alongside
  disease-mechanism models, and the two cannot be told apart from the data.
- **A `ModelMechanismLink`**, which no registry slot holds.
- **The NAMO class**, where the crosswalk cannot derive one. DisMech's
  `namo_type`, where populated, states the class directly and wins. Otherwise
  the type enums are mapped through the crosswalk, and a type with no rule —
  or one NAMO has no class for, such as an ex vivo tissue — is never guessed:
  the inventory reports no class, and a record drafted from it would carry no
  `model.type`, which the schema permits.
- **Instances disagreeing on the DisMech type**, or declaring more than one
  `namo_type`.

`animal_models` is deliberately exempt from the class questions. Its type field
is `category`, which is free text rather than an enum: 3,331 of 3,652 animal
instances leave it empty and the rest spell it as they please — `Knockout`,
`KNOCKOUT`, `Genetic`, `Transgenic`. Looking it up would have asked a curator
to write a crosswalk rule against each of some 3,600 candidates, for rules
nobody intends to write.

Two things a curator has to do that the inventory does not ask about, because
they belong to drafting rather than to collection: re-verify every DisMech
evidence snippet against `references_cache/` before it enters a record, which
`just check-snippets --strict` then enforces, and decide the granularity of a
candidate that looks like a protocol variant rather than its own system.

## Running it

```bash
just dismech-model-inventory Contact_Dermatitis          # one entry
just dismech-model-inventory Contact_Dermatitis Psoriasis
just dismech-model-inventory --all --format tsv --out candidates.tsv
```

Without `--out` the report goes to standard output and is not saved. The
markdown report carries the candidate table, the questions and any unmapped
DisMech fields; the TSV carries one row per candidate with the entries and
slots it was grouped from, its publications, whether its instances carry
evidence, any existing record and how it matched.

### Which DisMech is read

Never a copy inside this registry. In order:

1. `DISMECH_DIR`, if set — a checkout, read in place, nothing cached.
2. `dismech` beside this repository — the same, and the usual case, needing
   no configuration at all.
3. GitHub, only when neither exists, at the commit `pyproject.toml` pins or at
   `DISMECH_REF`.

On the third path a named entry is fetched as the single file it is, a few
hundred kilobytes. The repository tarball — some 300 MB — is downloaded for
`--all`, and also when a named entry cannot be fetched directly: a name that is
not a plain filename stem, or one GitHub answers with 404. A misspelled entry
name on a machine with no checkout therefore costs a large download before the
name is reported as missing. Either way the result is cached under
`cache/dismech/<commit>/`, which is not committed.

The inventory warns when the DisMech it reads is not the commit the crosswalk
was checked against, because an entry curated since then may hold enum values
the crosswalk has not seen. They show up as unmapped types rather than as wrong
classes.

## Then what

Import per entry, with a curator approving the candidate list before any record
is written, never in bulk. The procedure and the first case are in
[#150](https://github.com/monarch-initiative/nams-registry/issues/150); two
earlier imports were done by hand, in
[#119](https://github.com/monarch-initiative/nams-registry/issues/119) and
[#122](https://github.com/monarch-initiative/nams-registry/issues/122), and
#119 is worth reading for what close attention to a candidate list is worth: it
reduced 18 DisMech listings to 8 models.
