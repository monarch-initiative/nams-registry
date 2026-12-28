# Importing models from DisMech

[DisMech](https://monarch-initiative.github.io/dismech/) curates disease
mechanisms, and along the way it curates the models a paper used to establish
something about one. That makes it the largest single supply of candidate NAM
records available to this registry, and a secondary source: a model is in
DisMech because a disease needed it, not because anyone set out to inventory
methods.

`just dismech-model-inventory <entry>` reads what is there and reports it as
candidate NAMs. It is **read-only**: it writes nothing to `namo_records/`, and the
decisions it surfaces belong to a curator. This page is the logic it follows,
so that a candidate list can be read knowing what was decided mechanically and
what was deliberately left open.

The mapping itself — which DisMech type becomes which NAMO class, which field
feeds which — is `conf/dismech_model_crosswalk.yaml`, and changing it is a
change to that file rather than to a script.

## Terms

- **Model instance:** one item in one of a DisMech entry's model lists
  (`experimental_models`, `computational_models` or `animal_models`), in a
  disease entry or a mechanism module. It is a model as curated in one place,
  identified as `entry:slot:index`. DisMech curates a model again in each entry
  that uses it, so a model curated under three diseases is three instances.
- **Candidate NAM**, or **candidate:** the instances this inventory judges to
  be one model. A candidate is what would become one NAM record in `namo_records/`. It
  is a proposal, not a confirmed NAM: what the inventory could not settle about
  it is listed with it as questions, in the `to_decide` column.

**How instances are judged to be one model.** Two instances are the same model
only when their whole names are identical once case, punctuation, accents and
trademark marks are dropped and Greek letters are spelled out. A model with no
name is a candidate on its own. A weaker resemblance, such as the same name
without its brackets, is never merged. It is raised as a question for a curator
instead ([Pass 2](#pass-2--group-instances-into-candidates) explains why).
Merging happens in `group()`, with names compared through `normalise()`, both
in `src/nams_registry/dismech_models.py`. The resemblances that become questions
are found by `variant_overlaps()`, and `questions_for()` writes them up.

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
    C --> D[5,320 candidate NAMs]
    D --> E[Pass 3: compare<br/>one candidate at a time]
    E --> F[44 matched a record<br/>5,276 not in the registry]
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
    B -- yes --> D["its key is the whole name,<br/>normalised"]
    D --> E{does that key reach<br/>an existing candidate?}
    E -- "one" --> F[join it]
    E -- "two" --> G[join the first<br/>and merge the second into it]
    E -- none --> H[start a new candidate]
```

Grouping is decided on **the whole name alone**. The DisMech type, the slot,
the publication and the description play no part in it; where they disagree
inside a candidate, that becomes a question.

Where an instance's key reaches two candidates they are merged, so grouping
does not depend on the order instances arrive in.

### Why only the whole name

Two weaker keys are derived from a name and used for matching and for
questions, but never for grouping: the name with its parentheses stripped, and
each parenthesised fragment that could be a name.

```mermaid
flowchart TD
    A["Human Cell Line Activation Test (h-CLAT)"] --> B["the whole name<br/>groups, and matches firmly"]
    A --> C["variants<br/>never group"]
    B --> D["humancelllineactivationtesthclat"]
    C --> E["brackets stripped:<br/>humancelllineactivationtest"]
    C --> F{"a fragment that is<br/>certainly not a name?<br/>species, guideline,<br/>bare number"}
    F -- yes --> G[discarded]
    F -- no --> H["hclat"]
    E --> I["matches the registry as a check,<br/>and raises a question where shared"]
    H --> I
```

Both variants merged real models when they were grouping keys, in mirror-image
ways.

**A shared fragment merged models that share a qualifier.**
`(Nothobranchius furzeri)` alone made **nine distinct killifish models** into
one candidate — an aging epigenome, a kidney marrow, a stab-wound injury, an
APRT heterozygote — and `(CRISPR/Cas9)` merged five more. Across DisMech no
fragment key equals any instance's whole name, so grouping on fragments never
once joined two namings of one model.

**Stripping the brackets merged models the bracket was the only thing between.**
"Cbg knockout mouse (Petersen 2006)" with "(Richard 2010)"; "Cdh11 null mouse
(calvaria)" with "(cardiac valves)"; two Alpk3 knockout lines distinguished by
strain and laboratory. That key alone joined **45 of the 87 multi-instance
candidates it produced, every one of them wrongly.**

Nor can the text be judged. "IL-8 Luc assay" is a genuine second name, three
words with a capital and a digit; so is "2D monolayer culture", which is a
qualifier. Requiring a single capitalised word lost the real IL-8 Luc match and
still admitted `(iPSC-derived)`. So the filter removes only what is certainly
not a name, and the guarantee is structural: a variant cannot merge two models,
and a match made through one is a check.

What grouping has left is exact names, which is what DisMech produces when it
curates the same model for a second disease — 47 candidates hold more than one
instance on that basis. Where one candidate's variant is another's variant or
whole name, both are asked about it: 141 candidates. A bare name against its
own bracketed form — "Patient skin fibroblasts" against "Patient skin
fibroblasts (GEMIN5 compound heterozygous with p.Arg1016Cys)" — is the pair
most likely to be one model named twice, and 15 of the 141 are that shape.

Normalising a name drops case, punctuation, accents and trademark marks, and
spells out Greek letters, so `α-Sens®` and `alpha-sens` are one key. Keys are
compared only for equality, never as substrings: searching for "SARA" inside
other names finds a tumour organoid, and "lymph node" finds a hyaluronan
organoid, so substring matching invents duplicates.

**A nameless model stands alone.** With no name there is nothing to group or
match on, so each is its own candidate and carries a question asking for a name
from its description. There are 420 of them.

### Pass 3 — compare each candidate with the registry

The records in `namo_records/` are indexed once, and split the same way as the DisMech
side and for the same reason: each record's id, whole name and synonyms give
*whole-name* keys, while their names with the parentheses stripped and the
fragments inside those parentheses give *variant* keys. Each name's
distinguishing words give a token set, and every reference CURIE maps to the
records citing it, which catches a NAM the registry holds under a quite
different name.

The split has to hold on this side too. One record is named "U937 cell line
activation (U-SENS) Test" where DisMech writes "U-SENS"; another is "Primary
keratinocytes" where DisMech writes "Primary keratinocytes (mouse)". Both are
worth reporting, and neither is what a whole name matching a whole name would
be.

Each candidate is then tested in order of firmness, stopping at the first hit:

| Order | Test | Reported as | Firm? | Count |
|---|---|---|---|---|
| 1 | whole name ↔ a registry record's whole name | `name` | yes | 0 |
| 2 | whole name ↔ a record's variant | `matches name variant` | no | 2 |
| 3 | a variant ↔ a record's whole name | `matches name variant` | no | 3 |
| 4 | a variant ↔ a record's variant | `matches name variant` | no | 5 |
| 5 | the token sets are equal | `name` | yes | 2 |
| 6 | one token set contains the other | `partial name match` | no | 32 |
| 7 | a cited publication matches a record's reference | `same publication only` | no | 0 |
| 8 | nothing matched | — | — | 5,276 |

Rows 2 to 4 are reported alike, as `matches name variant`: which side the
variant is on is not something a curator needs to read off the report. A firm
match is shown as the record alone; any note beside a record means the match
is for a curator to confirm.

Only a whole name on both sides, or equal distinguishing words, is treated as
settled — **2 of 5,320 candidates**, and at `f153783` both of those are row 5
rather than row 1: no DisMech name matches a registry name outright.
Everything else is reported for a curator
to confirm, because the two ways of being wrong do not cost the same: a missed
match duplicates a record, which a reviewer sees, while a wrong match hides a
NAM that should have been imported, which nobody sees.

Contact Dermatitis shows the spread: of its 7 matches, KeratinoSens and LuSens
are firm, GARDskin and IL-8 Luc meet records named more fully than DisMech
names them, h-CLAT and U-SENS meet through parentheses on both sides, and the
decision-tree defined approach is a containment of `derek-nexus.yaml`, which it
uses rather than is.

Word-level matching exists because whole-string keys miss real overlaps — the
registry's "KeratinoSens test method" is DisMech's "KeratinoSens" — so a
name's distinguishing words are compared with the kind-of-thing words (`test`,
`method`, `assay`, `model`, `system`, `in vitro`) dropped. Dropping them is
what carries both of the firm matches — DisMech's "KeratinoSens" against the
record "KeratinoSens test method", and LuSens likewise — and it is also the
row's one weakness: "X assay" and "X model" leave the same distinguishing
words, so they would be reported as firm. Neither firm match at `f153783` is
that shape, but a later one could be.

## The questions the inventory raises

Each of these is attached to the candidate, in the `to_decide` column of the
TSV and as a list in the markdown report. The inventory decides none of them,
and it records no answers: a curator answers by what they write in the record.

- **Instances citing different papers**: they may be different models sharing a
  name, or one model with several papers. 62 candidates span more than one
  DisMech entry and 20 of those cite more than one paper.
- **No publication on any instance.** Where the instances' evidence cites
  references, at the model, on its mechanism links or on their readouts, the
  question lists them, since the paper is usually among them. They are also
  in the TSV's `cited_references` column. They are not treated as the
  publication, because evidence can cite a review or a second paper.
- **No name**, so the candidate was not grouped with anything.
- **A name variant shared with another candidate** — the same name without its
  brackets, or the same bracketed fragment, held by the other candidate as a
  variant or as its whole name — which may be one model named two ways or two
  models a bracket apart. 141 candidates.
- **One name, instances in two slots**: either DisMech types the same model two
  ways or they are two models sharing a name. None at `f153783`; there were two
  a day later.
- **A plural name**, which may be a group of models rather than one NAM.
- **An `animal_models` instance**, because the slot holds regulatory test
  methods, which this registry collects as NAM-adjacent, alongside
  disease-mechanism models, and the two cannot be told apart from the data.
- **The NAMO class**, where the crosswalk cannot derive one. DisMech's
  `namo_type`, where populated, states the class directly and wins. Otherwise
  the type enums are mapped through the crosswalk, and a type with no rule —
  or one NAMO has no class for, such as an ex vivo tissue — is never guessed:
  the inventory reports no class, and a record drafted from it would carry no
  `model.type`, which the schema permits.
- **Instances disagreeing on the DisMech type**, or declaring more than one
  `namo_type`.

What a curator should know but has nothing to decide about goes in the `notes`
column instead, and the markdown report counts it once rather than repeating it
under each candidate. There is one such note so far: the candidate carries a
`ModelMechanismLink`, which no registry slot holds
([#110](https://github.com/monarch-initiative/nams-registry/issues/110)).

`animal_models` is deliberately exempt from the class questions. Its type field
is `category`, which is free text rather than an enum: 3,331 of 3,652 animal
instances leave it empty and the rest spell it as they please — `Knockout`,
`KNOCKOUT`, `Genetic`, `Transgenic`. Looking it up would have asked a curator
to write a crosswalk rule against each of some 3,600 candidates, for rules
nobody intends to write. The class does not depend on the category, so the slot
states it instead: `namo_type: AnimalModel` on the slot types all 3,648 animal
candidates, reported as `crosswalk slot default`. A candidate whose instances
also sit in another slot does not take it — that disagreement is a question.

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
markdown report carries the candidate table, the questions, the notes and any
unmapped DisMech fields; the TSV carries one row per candidate with the slots
it was grouped from, its DisMech type and NAMO class, any existing record and
how it matched, then its entries, publications, the references its evidence
cites, the mechanism nodes it is linked to and whether its instances carry
evidence, and last what there is to decide and the notes.

### Selecting by mechanism

Naming entries selects models by where DisMech curates them. To select by what
they model, across the whole knowledge base:

```bash
just dismech-model-inventory --mechanism 'beta[- ]cell|islet' --format tsv
just dismech-model-inventory --classification ENDOCRINOLOGY_METABOLISM
```

- `--mechanism REGEX` keeps a model with a mechanism link whose target, the
  name of the node it models, matches, ignoring case.
- `--classification REGEX` keeps a model curated in an entry with a matching
  classification value, such as Harrison's chapter `ENDOCRINOLOGY_METABOLISM`.
  Only the values are matched, not the notes or evidence under them.
- Given both, a model matching either is kept. Many disorders carry no
  classification block at all (Type 2 Diabetes Mellitus is one), so the
  classification alone misses them, and a model with no mechanism link is
  never selected by `--mechanism`.
- With no entries named, every entry and module is read. Named entries are
  filtered instead.
- Models are grouped into candidates first, and a candidate is selected whole
  when any of its instances matches. Its entries, papers and questions are
  those of every instance, as in an unselected run: the Pancreatic Beta Cell
  Genome-Scale Metabolic Model is reached through Diabetes_Mellitus's
  classification, and its instance in Type_2_Diabetes_Mellitus, which matches
  neither option, is still listed. A question about a similarly named
  candidate can name one outside the selection.

The selection is stated at the top of the markdown report and on standard
error, so a saved report says how it was made. The TSV's `mechanism_targets`
column shows which nodes each candidate is linked to.

For example, the endocrine models behind namo#106's worked examples of a
study, selected at DisMech `f153783`:

```bash
just dismech-model-inventory --format tsv \
  --classification ENDOCRINOLOGY_METABOLISM \
  --mechanism 'endocrin|hormone|insulin|thyroid|adrenal|cortisol|glucocortic|pituitar|gonad|estrogen|androgen|testosterone|parathyroid|beta[- ]cell|islet|aldosterone|leptin|GLP-1|incretin'
```

It selects 393 of the 5,320 candidates, which hold 412 of the 5,388 model
instances.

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
