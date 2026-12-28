# Extracting test-method details from OECD Test Guidelines

An OECD Test Guideline is the authoritative statement of what a validated test method
measures. It is also unstructured prose, which means a claim sourced from it cannot be
checked without re-reading the PDF.

This tooling was written in DisMech and moved here
([dismech#21738](https://github.com/monarch-initiative/dismech/issues/21738)), because
the records of the test methods are here. DisMech keeps a copy of the rendered
guideline text.

## Why the method name is not enough: IL-8 in TG 442D and TG 442E

Two guidelines in this series address different key events of the skin sensitisation
AOP, and **IL-8 appears in both, meaning something different each time.**

- **TG 442D — Key Event 2, keratinocyte activation.** IL-8 is one of four marker genes
  (with ATF3, GCLM and DNAJB4) quantified by RT-qPCR in the EpiSensA and Epi2SensA test
  methods, in reconstructed human epidermis.
- **TG 442E — Key Event 3, dendritic cell activation.** TG 442E covers the **IL-8 Luc
  assay**, a luciferase reporter method. TG 442D points at it in its own paragraph 5:
  "the OECD TG 442E addresses the activation of dendritic cells, the third key event of
  the skin sensitisation AOP".

Both usages are correct and they are not interchangeable. The string `IL-8` does not
distinguish a marker gene at one key event from a reporter assay at another; only the
guideline, the method and the paragraph do. This registry holds both, as
`epidermal-sensitization-assay` (EpiSensA) and `interleukin-8-luciferase-assay`.

It is an easy distinction to lose. While
[dismech#16338](https://github.com/monarch-initiative/dismech/issues/16338) was being written,
the proposal itself claimed that a published figure had misplaced IL-8 at Key Event 3 —
reasoning from TG 442D alone, where IL-8 is a Key Event 2 marker gene, without checking
TG 442E, which covers the reporter assay and makes Key Event 3 correct. There was no
error in the paper. The mistake was in the proposal, which is the sharpest argument for
recording which guideline, which method, which key event, and which paragraph each fact
came from: that record settles the question in one lookup.

Two features of the guidelines make the distinction easy to lose, and both are things an
extraction can preserve:

- **A gene symbol carries no key event on its own.** `IL-8` means one thing in a list of
  reconstructed-human-epidermis marker genes and another in the name of a reporter
  assay. What disambiguates them is the sentence and the paragraph they sit in.
- **Adjacent paragraphs make different kinds of claim.** TG 442D's paragraph 2 states
  scope — which key event the guideline addresses. Paragraph 3 states validation status
  — "These test methods have all been considered scientifically valid", then separates
  the validated reference methods from the Performance-Standards-based ones, naming a
  different peer-review body for each. A fact lifted from paragraph 3 without its
  paragraph loses the difference between *what a method measures* and *how it was
  validated*.

## The contract

**Every extracted fact carries three things: the value, the guideline's own sentence,
and the paragraph number.**

A field holding `"key_event": 2` is a paraphrase. It may well be right, and nothing can
check it. The same field carrying the sentence it came from and `442D/IA/1` can be
checked by a script and by any reader with the PDF.

**A field may record an absence instead of a value**, because omitting the key can
only say "nobody extracted this". `absent: NOT_APPLICABLE` says the method has no
such thing and is sourced like any other claim, with a quote and a paragraph:
EpiSensA has no reporter construct, and the sentence naming its four endogenous
marker genes is what establishes that. `absent: NOT_IN_INDEXED_SCOPE` says no
in-scope paragraph states the fact, carries a note and is refused a quote — it is
a claim about the committed index, deliberately not about the PDF, because whether
the fact sits in `PROCEDURE` or is missing from the guideline altogether cannot be
told from the extracted sections. The vocabulary is closed; `absent: UNKNOWN` is
rejected, since an omitted key already means that.

**Paragraph numbering restarts in every division**, so a bare paragraph number is
ambiguous across the five methods TG 442D describes. A citation key names both:
`442D/IA/3` is paragraph 3 of Appendix IA, not paragraph 3 of the guideline. The
General Introduction is `GI`.

## Scope

In scope:

- the General Introduction
- within each appendix, `Initial Considerations` and `Principle of the Test`

Out of scope: `PROCEDURE`, `DATA AND REPORTING`, the interpretation of results and
prediction model sections, and the preparation details for biological elements and test
chemicals.

Note this is narrower than the whole document but wider than the introduction alone.
Each method's biology — cell line, reporter construct, tissue model, marker genes — is
described in its appendix, so extracting only the General Introduction would drop
exactly what the extraction is for.

## The two layers, and why they are separate

**Layer 1 is deterministic.** `scripts/extract_oecd_tg.py` turns the PDF into a
paragraph index: every in-scope numbered paragraph, with its division, section,
subheading and page. It extracts text and nothing else.

```bash
just extract-oecd-tg 442D path/to/TG_442D.pdf
just check-tg-extraction                       # reports on the index alone
```

**Layer 2 is a judgement.** Which paragraph supports which fact about which method is
not something a script can decide, and the extraction's whole purpose is to get that
right. It is made against the index rather than against the PDF, so the result is
checkable.

```bash
just check-tg-extraction --records data/oecd_tg/tg442d-methods.json
```

A record is one per **test method**, not one per guideline — TG 442D yields five —
with the source guideline as a property of the record. The judgement itself is
guided by the `extract-tg-method` skill, which carries the field vocabulary and the
four ways a verbatim quote can still be cited for a claim it does not make.

`data/oecd_tg/tg442d-methods.json` holds the result: KeratinoSens™, LuSens, EpiSensA,
Epi2SensA and α-Sens®, plus `CITED_COMPARATOR` stubs for the five animal methods TG 442D
names but does not describe (GPMT and the Buehler Test under TG 406, the LLNA under
TG 429, and its modifications under TG 442A and TG 442B). Every quoted
fact is verified against the index, by `just check-tg-extraction` and by `just test`.

## What actually distinguishes the five methods

The method names carry none of this, and it is the reason to extract at all. Every
statement below is quoted and paragraph-cited in `tg442d-methods.json`.

**The guideline's own split is two families, not five methods** (GI ¶2): "three in vitro
ARE-Nrf2 luciferase test methods and two test methods based on gene expression
quantification". That division decides almost everything else.

| | KeratinoSens™ · LuSens · α-Sens® | EpiSensA · Epi2SensA |
|---|---|---|
| What is measured | a transgenic luciferase reporter | four endogenous transcripts by RT-qPCR |
| Response arms seen | Nrf2–ARE cytoprotective only | **inflammatory** (ATF3, IL-8) **and cytoprotective** (GCLM, DNAJB4) |
| Substrate | adherent keratinocyte culture (2D is implied, never stated) | 3D reconstructed human epidermis, air–liquid interface |
| Chemical delivery | dissolved or dispersed in the exposure medium | applied directly to the tissue surface |
| Lipophilic range | LogP above 7 may be insoluble | lipophilic vehicles usable, logKow > 3.5 testable |
| Metabolic capacity | "limited metabolic capability of the cell line used" | "similar metabolic capacity as human skin, but further confirmation is still needed" |
| Pro-/pre-haptens | may read negative | rated correct-positive, unless activation needs > 6 h |
| Readout artefact | chemicals acting on luciferase itself — phytoestrogens above 1 µM over-activate the reporter | none of that class; no reporter enzyme |

**Both families share one mechanistic blind spot**, and it is chemical rather than
technical: the pathway is entered by "the electrophilic reaction of stressors with
nucleophilic thiols (cysteine sulfhydryl groups) of Keap-1", so "substances with an
exclusive reactivity towards lysine-residues can be detected as negative". That is why
the guideline insists these methods be used inside an IATA rather than alone.

**Within the luciferase family the differences are in the construct, not the pathway:**

| | KeratinoSens™ (IA) | LuSens (IB) | α-Sens® (ID) |
|---|---|---|---|
| Response element | ARE of the **human** *AKR1C2* gene | ARE of the **rat** *NQO1* gene | quadruplicated ARE, sequence-identical to the VRM (*AKR1C2*) |
| Reporter | luciferase, constitutive promoter fused to the ARE | luciferase, promoter fused to the ARE | Firefly Luc+ **plus** TK-driven Renilla |
| Viability | measured separately | measured separately | **same cells**, via Renilla; readout is normalised ARE Activity |
| Nrf2 dependence | demonstrated directly | direct for the VRM, **indirect** for LuSens | direct for the VRM |
| Culture | — | — | **FBS-free** |
| Host line | not named by the guideline | not named by the guideline | **PHK 16-0b** (HPV16-immortalised) |

**Within the RhE family the only biological difference is the tissue** — LabCyte
EPI-MODEL24 for EpiSensA, EpiDerm™ EPI-200 for Epi2SensA — with the exposure schedule
(6 h versus 1 h + 5 h post-incubation), viability floor (≥ 80% versus ≥ 60%) and
decision rule (one marker gene versus two) following from it.

**Two things the guideline does not say, which matter as much as what it does.**
"HaCaT" appears nowhere in its 98 pages, and neither does "monolayer": the host line of
KeratinoSens™ and LuSens is only ever "an immortalised adherent cell line derived from
human keratinocytes", and the 2D format is implicit. The records leave both unstated
rather than supplying the familiar answer from memory, and say so in a note — which is
what the `absent` markers above now make structural rather than prose. An absent fact
recorded as absent is a curation gap someone can close; one filled in from recall is a
false statement about a source.

**Performance figures are mostly agreement with a mouse assay.** All five methods report
accuracy against the LLNA; only EpiSensA and α-Sens® also report it against human data,
and the two diverge — EpiSensA is 67.6% specific against the LLNA and 52.9% against
human results. The comparator is therefore part of the field name
(`performance_vs_llna`, `performance_vs_human`), not a neighbouring field that can be
dropped while the number survives.

## Citing a guideline from a NAM record

**A NAM record may quote a guideline, as `OECDTG:442D`.** The record describes the test
method, and the guideline is the authoritative statement of what that method measures.
The quote goes in the `quotes` of an application or a limitation, with the paragraph
key in `note`:

```yaml
limitations:
- description: >-
    Substances that react only with lysine residues may read as negative.
  quotes:
  - snippet: >-
      substances with an exclusive reactivity towards lysine-residues can be
      detected as negative
    reference: OECDTG:442D
    note: Paragraph 442D/IA/5.
```

`just check-snippets` checks the quote, as it does one from a paper.

DisMech decides this the other way: `OECDTG:` is not an evidence prefix there. Its
reason is about disease mechanisms. A guideline describes an assay in the key events of
an Adverse Outcome Pathway, a key event is not a node in a DisMech graph, and citing the
guideline for the link between them would assert a correspondence it does not state. That
reason still applies here to a claim about a disease mechanism, so source one of those
from the primary literature the guideline names.

**Cite `OECDTG:442D`, not the DOI, for a quote.** The DOI caches with no text, because
the OECD iLibrary page has no abstract, so a quote cannot be checked against it. It also
resolves to the current edition, which may not be the one quoted.

**Quote only the guideline's own sentences.** In the rendered file those are the
paragraphs under a `### 442D/<division>/<n>` heading. The scope note, the tables, the
italic line under each heading and the Source section were written by the script, and a
quote taken from them would verify and be attributed to the OECD.

NAMO has no slot for the guideline a method is defined by; that is requirement 5 of
[namo#102](https://github.com/monarch-initiative/namo/issues/102). Until it has one, a
record names its guidelines in `source_resources` > `guidelines`, as its source gives
them.

## The rendered text

`scripts/render_oecd_tg.py` writes each index in the manifest to
`references_cache/OECDTG_<number>.md`:

```bash
just oecd-tg-list            # the guidelines that can be quoted
just oecd-tg-rebuild         # write every references_cache/OECDTG_*.md
just oecd-tg-rebuild 442D    # just one
```

The file is generated, so never edit it by hand. Nothing is downloaded: the index is
committed, so a rebuild needs no network, and the text changes only when the index does.
`just test` fails if the committed file is not what the script writes.

## What the checker does and does not establish

It checks that each recorded quote is a real substring of the paragraph it cites. That
catches a fabricated quote, a quote attributed to the wrong appendix (it says where the
sentence actually is), and a citation to an out-of-scope paragraph.

It also rejects three shapes that would otherwise pass as citations without being any:
a bare value with no quote at all (`"key_event": 2`), a quote that normalises to nothing
(`"(TM)"`, whitespace — the empty string is a substring of every paragraph), and a quote
below a five-word floor (`MIN_QUOTE_WORDS`): a three-word fragment matches in many
paragraphs, so neither the match nor the "appears in &lt;other paragraph&gt;" diagnosis
means anything.

**It cannot tell whether a quoted sentence supports the value attached to it.** A quote
can be verbatim, correctly located, and cited for a claim it does not make — a TG 442D
marker-gene sentence recorded against Key Event 3, say. That needs a reader, and
`test_the_checker_cannot_tell_whether_a_quote_supports_its_value` pins the limitation so
nobody mistakes a green run for a correct extraction.

## Five things that will bite

**Use pypdf's `layout` extraction mode, not the default.** On this document the default
`plain` mode inserts spaces inside words — `asses sing`, `Ker atinoSens`, `de pendent`.
Whitespace normalisation collapses runs of spaces but does not close a gap inside a
word, so every quote taken from `plain` output is unusable as a verbatim quote. The
extractor pins this, and
`test_a_mid_word_gap_still_fails` keeps the checker from papering over it.

**A hyphenated word breaks across a line, and the join splits it.** `layout` mode has
its own version of the same defect, and it is harder to see because the gap lands on a
hyphen where it reads as punctuation. "non-sensitisers" printed across a line break
arrived as `non- sensitisers`, and `Reverse Transcription-quantitative PCR` as
`Transcription- quantitative` from justified spacing inside a single line. Seventeen
such spots were committed in the first index, including `IL- 8` in the EpiSensA
marker-gene list, which made that list unquotable. `join_lines` and
`close_hyphen_gaps` close both causes, keeping the hyphen and dropping only the space;
a suspended hyphen (`5- and 10-fold`) is exempted.
`test_committed_index_has_no_word_split_at_a_hyphen` keeps the committed index clean.

**The guideline writes the same method name several ways.** Body text has
`KeratinoSens™`; title blocks have `KeratinoSensTM` — and appendices IB and ID use the
title-block spelling in running prose. The checker drops the trademark marker on both
sides, so a quote typed `KeratinoSens`, `KeratinoSens(TM)` or `KeratinoSens™` all
verify.

**One α is not the other.** Paragraph ID/3 writes the α-Sens® name once with U+237A,
the APL functional symbol, where every other mention uses U+03B1. Both fold to `alpha`,
so a quote copied from either sentence verifies — but a tool comparing the raw strings
would see two different method names.

**A symbol can arrive as an unreadable character.** The PDF sets some "≥" signs in the
Symbol font, which pypdf returns as a private-use codepoint (U+F0B3) that shows as a
blank. `SYMBOL_FONT` maps these to the real character, and an unmapped one is refused.
DisMech's copy of TG 442D still has four of them, in the positivity thresholds of
KeratinoSens™, LuSens and α-Sens®.

## Source pinning

`data/oecd_tg/MANIFEST.yaml` pins each guideline's sha256, DOI, adoption date and page
count. The PDFs are not committed; the index is, so it is reviewable and the extraction
is auditable without the 3 MB binary.

A guideline is revised under the same number, and its iLibrary DOI resolves to the
current edition rather than the pinned one. A checksum mismatch therefore usually means
a new adoption, not a corrupt download. Record the new checksum and adoption date and
re-extract — do not edit the checksum to make an old index validate.

OECD Guidelines for the Testing of Chemicals are published under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); quoted guideline text is
attributed to the OECD.

## Adding a guideline

1. Get the PDF of the current edition, and add its entry to `data/oecd_tg/MANIFEST.yaml`:
   `id`, `title`, `citation`, `doi`, `adopted`, `sha256`, `pages` and `index`.
2. Run `just extract-oecd-tg <number> <pdf>`. It refuses a PDF, and says what to change,
   when a paragraph number goes backwards, when a heading it doesn't know falls in an
   in-scope section, or when a symbol has no readable character. Read the
   summary it prints: `MISSING` lists paragraph numbers it did not find, and
   body text among the subheadings is missing from its paragraph. Check each `CHECK` line
   against the PDF too: it is text the layout alone could not place, such as a footnote
   left out or a block joined to the paragraph above.
3. Read the index against the PDF. The layout rules were written for TG 442D, whose
   methods are in lettered appendices. A guideline with another layout needs them
   extended, and one that yields no paragraphs is refused.
4. Run `just oecd-tg-rebuild <number>`, and commit the manifest, the index and the
   rendered file together.
5. Extract the methods with the `extract-tg-method` skill.

Only TG 442D has been extracted so far. The next needed are TG 429, 442A and 442B, for
the LLNA (monarch-initiative/nams-registry#184). The LLNA is not a NAM: it is an animal
test that needs to be replaced by NAMs. It gets no record in `nams/`. Its facts stay in
`data/oecd_tg/`, to show what a replacement has to cover and to read the accuracy
figures that NAMs report against it.
