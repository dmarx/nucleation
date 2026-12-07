---
number: 667
status: Active
formerly:
- CLAIM-tmppk8g6
title: 'Governed schema change helps where categories fail'
statement: >-
  Governance raises the value of a modifiable schema on tasks whose
  inherited categories are inadequate: with review, rationale and migration,
  letting a collective change its schema improves justified correction more
  than it does without them
version: 6
history:
- version: 1
  date: '2026-11-12'
  note: Filed from the exchange "luria experiment design", A45 §3, with a second prediction about routine tasks.
- version: 2
  date: '2026-11-12'
  note: >-
    Narrowed at the owner's review of #484 on 2026-11-12 to the interaction
    alone. Version 1 also predicted that on routine tasks governance adds
    cost and no correction, and was defeated if governance improved
    correction as much on routine tasks as on misfit ones. The owner: that
    prediction "does not necessarily follow from A. Governance could
    improve source verification, provenance, or review quality even when no
    schema change is needed. Such an improvement would not invalidate the
    hypothesized interaction". It is now CLAIM-665, secondary and
    tested on its own; neither claim rests on the other.
- version: 3
  date: '2026-11-25'
  note: >-
    Joins the work luria-beyond-software (ADR-145): Article 2 of A45
    in the exchange "Hyper article interpretation" states its proposition
    or uses it as a step, in §8. No other change.
- version: 4
  date: '2026-11-26'
  note: >-
    Dated note of 2026-11-26 from the exchange "Alignment consequences
    brainstorm" (ChatGPT, 2026-11-26): A4 §4's statement of the prediction,
    checked, and a variant study filed. No other change.
- version: 5
  date: '2026-11-26'
  note: >-
    Dated note of 2026-11-26 from the exchange "Alignment
    consequences brainstorm" (ChatGPT, 2026-11-26), U7–A13 and
    U8–A15: A13 §10 places the claim in a wider set of experiments;
    A15 calls its R12 a generalization of it. The claim is
    unchanged.
- version: 6
  date: '2026-12-07'
  note: >-
    Active in the promotion review of 2026-12-07 (ADR-tmp0ao99; the
    curation entry of 2026-12-07 08:56), at the owner's word: "promote the
    652". A manuscript's argument works it in, so its wording is adopted,
    and the review found nothing on the record against holding it. Its
    untested defeater is carried by LEAD-085, at the owner's ruling:
    "promote them and move the untested defeaters into LEADs".
role: thesis
warrant: empirical
defeated_if: >-
  In a study that holds evidence, models, tools and budget fixed and
  crosses a fixed or modifiable schema with informal or explicit change
  governance, the interaction on tasks whose categories are inadequate is
  zero or negative: the gain from modifiability is no larger with
  governance than without, measured as justified correction completed
  without material regression; or a performance-gated arm, changes
  accepted on held-out tests alone, matches the governed arm at no greater
  cost. Not defeated by a benefit of governance that does not depend on
  modifiability, in correction, source verification, provenance or review
  quality: it adds to the fixed and the modifiable arms alike and cancels
  in the interaction. Not defeated by the governed arm scoring
  better on compliance or traceability alone: those are reported
  separately and are not the outcome.
tags:
- design-rationale
- databases
- epistemology
date: '2026-11-12'
line:
- record-as-apparatus
bears_on:
- QUESTION-458
summary: >-
  What A45 §3 adds to its components, the synthesis of the exchange "luria
  experiment design" (2026-11-10) that the owner asked for at U19 ("reflect
  back on the full conversation and consider what different pieces might
  be worth synthesizing into our experimental program"). A: "Luria's schema
  flexibility and governance may be most valuable together", and "The
  scientifically interesting outcome is whether governance changes the
  value of schema modifiability." A48 §6, after the owner's U20, keeps it
  as the central test of its second study. The coupling it is about is the
  owner's U8. Filed under the synthesis audit by the discriminating-
  prediction route: no component predicts the interaction, and its sign
  can come out against. A states it as a hypothesis to test; filed
  Proposed with an empirical warrant that no result yet supplies. The
  wording is A's; adopting it is the owner's call.
works:
- luria-beyond-software
- from-obstruction-to-reorganization
- organizational-origins-of-misalignment
---
<!-- inactive-ok-file: CLAIM-685 — filed from the exchange "Analyze technological civilization trap" (2026-11-13), Proposed -->
<!-- inactive-ok-file: CASE-253 CLAIM-665 — filed from the same exchange, Proposed -->
<!-- inactive-ok-file: ARG-098 — filed from the exchange "luria experiment design", Proposed or Deferred; cited as filed alongside this entry -->

# CLAIM-667: Governed schema change helps where categories fail

## The claim

From A45 §3 of the exchange "luria experiment design"
(https://chatgpt.com/share/6af35bfc-35f8-83e9-a63d-d594703eabda): "A
flexible schema without governance may allow rapid but incoherent
adaptation. Governance without flexibility may reliably enforce inadequate
categories." Cross the two in a 2×2, with Y the probability of completing
a justified correction without material regressions within budget:

Δ = (Y_flexible,governed − Y_fixed,governed) − (Y_flexible,ungoverned − Y_fixed,ungoverned)

The claim is that Δ is positive on tasks where the inherited categories
cannot express a needed distinction. A45: "A positive interaction would indicate that flexibility
becomes more useful in the governed condition, within the tested tasks. It
would not automatically identify which governance mechanism caused the
difference." A48 §6: "The central test is the interaction, not merely
whether B11 scores highest."

The mechanism A proposes (A45 Study 2): governance helps "the handling of
changes whose meaning cannot be exhausted by immediate benchmark
performance". Its example: "a schema change may improve current retrieval
while making an old objection impossible to express correctly. A
performance gate that only tests the current query set may accept it; a
broader regression process may reveal the problem."

## Admission

Filed under the synthesis audit ([ADR-075](../decisions.d/ADR-075.md)'s step 5) by the route of a
**discriminating prediction**. The components A45 integrates, [CLAIM-419](CLAIM-419.md)
(the grammar is amended by decision when a misfit is noticed), [CASE-178](../cases.d/CASE-178.md)
(refinements came with an ADR nine times in ten), [TERM-085](../terms.d/TERM-085.md) (correctability)
and [CLAIM-470](CLAIM-470.md) (inquiry can revise what counts as an answer), say that the
record couples schema change to decision. None says the coupling changes
what modifiability is worth, and all of them hold whichever sign Δ takes.
The outcome against the claim is stated in `defeated_if`; the study that
would measure it is [CASE-253](../cases.d/CASE-253.md).

## What it does not say

- Not that the governed, modifiable arm scores highest. It could, with a
  zero interaction, if governance and modifiability each help on their
  own.
- Not that formal governance is better than performance gating. A48 makes
  performance-gated evolution, as in EvoOntology ([LIT-2311](../literature.d/LIT-2311.md)), "a serious
  comparator"; the claim is defeated if it does as well.
- Not what governance does on routine tasks, where no schema change is
  warranted. A45 also predicted that there it adds cost and no
  correction; that is [CLAIM-665](CLAIM-665.md), secondary and tested on its own.
  The interaction does not imply it: governance could improve source
  verification, provenance or review quality whether or not the schema
  can change, and such a benefit leaves Δ where it was.
- Not which governance mechanism does the work. The claim is about the
  combination of review, rationale and migration as one treatment; A48 §6
  varies who holds authority as a secondary design.

## Note of 2026-11-12: Chong, Zhang, Fan and Du, read

Read on 2026-11-12 among the works of the exchange "luria experiment design"; each reading's NOTE and THEORY hold the detail.

EvoOntology ([THEORY-1733](../theory.d/THEORY-1733.md)) is the performance-gated arm this claim's
defeat condition names. Removing its gate costs 11.2 points, and evolving
the schema alone costs 8.7. [ARG-098](../arguments.d/ARG-098.md) holds why that is not support: the
gate is governance's rival, not governance, and the paper measures nothing
the claim is about, with no misfit tasks, no regression of what the old
schema could express, and no migration. It is the comparator [CASE-253](../cases.d/CASE-253.md)
draws on. Jansen et al., Xie et al. and the TRACE-OU benchmark have no arm
that varies modifiability. The claim is unchanged.

## Note of 2026-11-13: the exchange "Analyze technological civilization trap"

A17 §VIII and A20 §XV of the exchange "Analyze technological
civilization trap" (https://chatgpt.com/share/6af6b47c-8b0c-83ea-ae04-3e3eb2649597) read the record as a case of its own subject,
with [CLAIM-419](CLAIM-419.md), [CLAIM-469](CLAIM-469.md) and [CASE-253](../cases.d/CASE-253.md), and reported this claim correctly
as "still a hypothesis". A20's Proposition D carries this claim's
prediction from a record's schema to institutions' governing standards,
with [CLAIM-665](CLAIM-665.md)'s limit on routine work; it is filed as [CLAIM-685](CLAIM-685.md),
which complements this claim. No change.

## Note of 2026-11-26: the exchange "Alignment consequences brainstorm" (ChatGPT, U2–A4)

<!-- inactive-ok-file: TERM-180 — Proposed; the held generalization and the term of 2026-11-26 the variant study measures -->

A4 §4 states this claim's prediction correctly, Δ = (Y_FG − Y_RG) −
(Y_FU − Y_RU) > 0, with "the outcome ... justified correction without
material regression within budget, not mere procedural compliance", and
its four conditions as "Hypothesized properties ... not observed
results". It reframes the study as one of "constitutional adaptability":
"An AI's inherited ontology of acceptable behaviour may eventually prove
inadequate. Does a system with governed mechanisms for revising that
ontology outperform one with a fixed constitution?" It cites [CLAIM-685](CLAIM-685.md) as
the generalization to institutions, accurately, and calls both "untested
hypotheses", as they are.

A4 §15 proposes a variant that adds rising automation as a factor and the
human members' retained governing capacity as an outcome ([LEAD-291](../leads.d/LEAD-291.md)),
the constitutional capability of [TERM-180](../terms.d/TERM-180.md). An application; the claim
and its study ([LEAD-085](../leads.d/LEAD-085.md)) are unchanged.

## Note of 2026-11-26: the exchange "Alignment consequences brainstorm" (ChatGPT, U7–A13, U8–A15)

<!-- inactive-ok-file: CLAIM-1453 — new or Proposed; the lead and claim of 2026-11-26 that cite this one, and the held generalization -->

Two applications, no change. A13 §10 says this claim's "factorial
experiment on governed schema change could become part of a larger
research programme on the organizational conditions of alignment", and
lists it among seven comparisons on governed records ([LEAD-316](../leads.d/LEAD-316.md); its
"Constitutional adaptability" row is [LEAD-085](../leads.d/LEAD-085.md)'s design). A15's R12, that a
platform must let an institution "legitimately revise an inadequate
standard while preventing the process governed by that standard from
unilaterally weakening it", is "a generalization of the governed
schema-change hypothesis" here ([CLAIM-1453](CLAIM-1453.md)); the generalization to
institutions the record already holds is [CLAIM-685](CLAIM-685.md)'s. Neither adds
evidence.
