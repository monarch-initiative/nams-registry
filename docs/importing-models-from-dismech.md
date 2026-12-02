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

Both disease entries and mechanism modules are read. As of DisMech
`bfd0a8f` (2 December 2026):

| Source | Files | Model instances |
|---|---|---|
| `kb/disorders` | 4,278 | 5,334 — 3,683 animal, 1,525 experimental, 126 computational |
| `kb/modules` | 245 | 89 — 29 experimental, 36 computational, 24 animal |

Modules are 1.6% of the supply but a fifth of the computational models, so they
are worth reading even though the disease entries dominate.

## The three passes

Collection is not disease-at-a-time. Nothing is compared while DisMech is being
read; the comparisons happen afterwards, over everything at once.

```mermaid
flowchart TD
    A[Pass 1: harvest<br/>one file at a time] --> B[5,423 model instances<br/>flat list, nothing grouped]
    B --> C[Pass 2: group<br/>all instances at once]
    C --> D[5,274 candidate NAMs]
    D --> E[Pass 3: compare<br/>one candidate at a time]
    E --> F[43 already held<br/>5,231 not in the registry]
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

Instances are sorted by name and entry — for determinism, not because order
carries meaning — and each one either joins an existing candidate or starts a
new one.

```mermaid
flowchart TD
    A[a model instance] --> B{does DisMech<br/>give it a name?}
    B -- no --> C["its own candidate, keyed<br/>entry:slot:index"]
    B -- yes --> D[derive its name keys]
    D --> E{any key already<br/>belongs to a candidate?}
    E -- yes --> F[join that candidate;<br/>its keys join too]
    E -- no --> G[start a new candidate]
```

Grouping is decided on **names alone**. The DisMech type, the slot, the
publication and the description play no part in it — they become questions
instead, which is the next section.

### The name keys

```mermaid
flowchart TD
    A["Human Cell Line Activation Test (h-CLAT)"] --> B[name keys: firm]
    A --> C[acronym keys: weaker]
    B --> D["the whole name, normalised<br/>humancelllineactivationtesthclat"]
    B --> E["the name outside parentheses<br/>humancelllineactivationtest"]
    C --> F{is the bracketed<br/>fragment name-like?}
    F -- "a species: human, mouse" --> G[not a key]
    F -- "a guideline: OECD, TG, ISO" --> G
    F -- "a bare number: 442E, 3" --> G
    F -- anything else --> H["hclat"]
```

Normalising a name drops case, punctuation, accents and trademark marks, and
spells out Greek letters, so `α-Sens®` and `alpha-sens` are one key. Keys are
compared only for equality, never as substrings: searching for "SARA" inside
other names finds a tumour organoid, and "lymph node" finds a hyaluronan
organoid, so substring matching invents duplicates.

Two properties of this are worth holding in mind when reading a candidate list.

**Grouping is transitive.** A candidate keeps the union of its instances' keys,
so if A shares a key with B and B shares a different key with C, all three
become one candidate. A bad key is therefore expensive: keying on `(OECD TG
442E)` once merged h-CLAT with U-SENS, and the merged candidate then matched the
h-CLAT record firmly, so U-SENS vanished from the list of NAMs to import. That
is why a bracketed fragment has to look like a name.

**A nameless model stands alone.** With no name there is nothing to group or
match on, so each is its own candidate and carries a question asking for a name
from its description. There are 420 of them.

### Pass 3 — compare each candidate with the registry

The records in `nams/` are indexed once: every record id, name and synonym
becomes a key; each name's distinguishing words become a token set; every
reference CURIE maps to the records citing it, which catches a NAM the registry
holds under a quite different name.

Each candidate is then tested in order of firmness, stopping at the first hit:

| Order | Test | Reported as | Firm? |
|---|---|---|---|
| 1 | a name key is in the index | `name` | yes |
| 2 | an acronym key is in the index | `acronym, check` | no |
| 3 | the token sets are equal | `name` | yes |
| 4 | one token set contains the other | `partial name, check` | no |
| 5 | a cited publication matches a record's reference | `publication only, check` | no |
| 6 | nothing matched | — | new candidate |

Only an exact name or equal distinguishing words are treated as settled.
Everything else is reported for a curator to confirm, because the two ways of
being wrong do not cost the same: a missed match duplicates a record, which a
reviewer will see, while a wrong match hides a NAM that should have been
imported, which nobody will see. Of 5,274 candidates, 43 matched a record and
3 of those by an acronym alone.

Word-level matching exists because whole-string keys miss real overlaps — the
registry's "KeratinoSens test method" is DisMech's "KeratinoSens" — so a
name's distinguishing words are compared with the kind-of-thing words (`test`,
`method`, `assay`, `model`, `system`, `in vitro`) dropped.

## What the inventory never decides

Each of these becomes a question against the candidate, in the `questions`
column of the TSV or a list in the markdown report.

- **Granularity.** One record per NAM, however many endpoints it has. Where
  instances grouped across entries cite different papers, they may be different
  models sharing a name or one model with several papers. As of `bfd0a8f`, 72
  candidates span more than one entry and 31 of those cite more than one paper.
- **A candidate spanning two slots.** Two currently span `animal_models` and
  `experimental_models`, which is either a DisMech inconsistency or a genuinely
  dual system.
- **Whether an animal model belongs here at all.** The `animal_models` slot
  holds regulatory test methods, which this registry collects as NAM-adjacent,
  alongside disease-mechanism models. The two cannot be told apart from the
  data, so every animal candidate is referred to a curator.
- **A NAMO class the crosswalk cannot derive.** DisMech's `namo_type`, where
  populated, states the class directly and wins. Otherwise the type enums are
  mapped through the crosswalk, and a type with no rule — or one NAMO has no
  class for, such as an ex vivo tissue — is never guessed: the candidate is
  drafted with no `model.type`, which the schema permits.
- **A plural name**, which may be a group of models rather than one NAM.
- **Every quote.** A DisMech evidence snippet is a lead, not proof. It is
  re-verified against `references_cache/` before it enters a record, which
  `just check-snippets --strict` then enforces.

## Running it

```bash
just dismech-model-inventory Contact_Dermatitis          # one entry
just dismech-model-inventory Contact_Dermatitis Psoriasis
just dismech-model-inventory --all --format tsv --out candidates.tsv
```

Without `--out` the report goes to standard output. The markdown report carries
the candidate table, the questions and any unmapped DisMech fields; the TSV
carries one row per candidate with the entries and slots it was grouped from,
its publications, whether its instances carry evidence, any existing record and
how it matched.

DisMech's knowledge base is never copied into this registry. It is read from
`DISMECH_DIR` if that is set, else from `dismech` beside this repository — the
usual case, which needs no configuration and caches nothing — and only failing
both from GitHub, at the commit `pyproject.toml` pins. A named entry is then
fetched as the single file it is, and the repository is downloaded only for
`--all`.

The inventory warns when the DisMech it reads is not the commit the crosswalk
was checked against, because an entry curated since then may hold enum values
the crosswalk has not seen. They will show up as unmapped types rather than as
wrong classes.

## Then what

Import per entry, with a curator approving the candidate list before any record
is written, never in bulk. The procedure and the first case are in
[#150](https://github.com/monarch-initiative/nams-registry/issues/150); two
earlier imports were done by hand, in
[#119](https://github.com/monarch-initiative/nams-registry/issues/119) and
[#122](https://github.com/monarch-initiative/nams-registry/issues/122), and
#119 is worth reading for what close attention to a candidate list is worth: it
reduced 18 DisMech listings to 8 models.

The counts on this page were measured against DisMech `bfd0a8f` on 2 December
2026 and will drift as DisMech is curated. Re-run the inventory rather than
trusting them.
