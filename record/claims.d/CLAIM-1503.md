---
number: 1503
status: Active
formerly:
- CLAIM-tmpfk3w1
title: 'Shared affect can outlast a withdrawn hub past a coupling threshold, and persistence does not show a collective'
short_label: "Affect outlasts its hub"
statement: >-
  In A22's model of three communities driven by a common hub and coupled
  to one another, a_i(t+1) = tanh(0.8 a_i + (k/2)Σ_{j≠i} a_j + b h(t)), the
  shared state persists after the hub is withdrawn exactly when the
  symmetric mode's gain 0.8 + k exceeds 1, that is k > 0.2, so a hub can
  start a collective affective regime that then maintains itself; but
  persistence after withdrawal is equally produced by learned individual
  dispositions, residual exposure or continued authority, so telling a
  self-maintaining collective from these needs interventions on the
  relations among members, not withdrawal alone
version: 4
history:
- version: 4
  date: '2026-12-02'
  note: >-
    At the line hygiene of 2026-12-02 (ADR-162, version 5, which
    applies a summary's proposals to held entries as to Proposed ones):
    uses TERM-198, as proposed in the black-sheep sections of the line
    summaries, rechecked and checked against ADR-085. No other change.
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the stability computation; or a showing that withdrawal of
  the common drive, with no intervention on the couplings, separates a
  coupled collective from independent members who each retain a learned
  disposition.
tags:
- complex-systems
- emotion-and-affect
- network-science
date: '2026-11-28'
line:
- organizational-affect
- transient-support
- distributed-agency
rests_on:
- CLAIM-1310
grounds:
- CASE-333
bears_on:
- QUESTION-063
- QUESTION-053
uses:
- TERM-198
summary: >-
  A22 §9 and A24 §12 of the exchange "Explain Questions Answer Game"
  (ChatGPT, 2026-11-28). A22 §9 builds the model and states the threshold
  ("The zero-affect equilibrium becomes unstable when k>0.2"), and adds
  that "persistence by itself is insufficient to establish collective
  agency"; A24 §12, after the owner's U13, lists what else persistence can
  be. [QUESTION-063](../questions.d/QUESTION-063.md) and [CASE-333](../cases.d/CASE-333.md) hold the identification problem for
  synchrony under a shared drive, and [CLAIM-1310](CLAIM-1310.md) the threshold for a
  transient seed; this is their affective instance with a hub as the
  drive. The threshold was checked by the assistant (Claude, in this
  session). The wording is A's (ChatGPT, in the exchange "Explain Questions Answer Game"); adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations TERM-198 — not in force; named in the line-hygiene history note as relation targets -->

# CLAIM-1503: Shared affect can outlast a withdrawn hub past a coupling threshold, and persistence does not show a collective

## The model and its threshold

A22 §9 (https://chatgpt.com/share/6b0b4302-d914-83ea-a591-77a10c9f6ff2): "After the hub is withdrawn, the symmetric mode satisfies
a(t+1)=tanh((0.8+k)a(t)). The zero-affect equilibrium becomes unstable when
k>0.2, allowing nonzero collective states to persist without the common
drive."

Check (the assistant, python3 -I): the linearization at zero has gain 0.8 + k
on the symmetric mode and 0.8 − k/2 on the two others, so only the symmetric
mode can go unstable, at k = 0.2. Run with A22's defaults (b = 0.65,
withdrawal at t = 12), mean affect after 400 steps is 0 at k = 0.15, near 0
(0.06, decaying slowly) at k = 0.2, and 0.37 at k = 0.25. A22's widget
starts at k = 0.15, below the threshold, so as first shown it illustrates
decay, not persistence. A22 says the model is "Stipulated ... not empirical
social-network data".

## Why persistence does not show a collective

A22 §9: "Independent individuals could also retain learned affective
dispositions after withdrawal." A24 §12: "Persistence might reflect learned
individual dispositions, residual exposure, continued authority or genuinely
self-maintaining collective organization." The model's own persistence comes
from coupling; a model with k = 0 and a slowly decaying individual term
(0.8 replaced by a value near 1) persists for long after withdrawal too. That
is [CASE-333](../cases.d/CASE-333.md)'s lesson for oscillators: a shared drive hides the architecture,
and only perturbation and withdrawal of the couplings separate it. A24 §12's
probes (suppress communication between communities; withdraw the curator's
authority while keeping exposure; interrupt and watch resumption) are
[LEAD-325](../leads.d/LEAD-325.md)'s.

## Note of 2026-11-29: withdrawal separates nothing at a fixed symmetric gain

Under a symmetric hub, each member's state is the symmetric mode,
a(t+1) = tanh((a+k)a(t) + b h(t)), so any two models with the same a + k
produce the same observations. Run with b = 0.65 and withdrawal at t = 12,
the coupled model (a = 0.8, k = 0.25) and independent members with no
coupling (a = 1.05, k = 0) agree to within 1e-15 at every step and settle
at 0.372. Withdrawal of the drive cannot tell coupling from a retained
individual disposition; only interventions on the couplings can
([CASE-333](../cases.d/CASE-333.md)).

## Note of 2026-12-14: the exchange "Wars of the Roses", A13 §§1 and 5

The owner's U9, "reminds me of how people can bond through shared stress,
like military training", is filed as [CLAIM-2029](CLAIM-2029.md). A13 reads it as this
claim's pattern with hardship as the common drive: "the stressful
conditions are temporary, yet the relationships, dispositions and
collective identity they help establish can persist for decades", so that
"the hardship may belong to the group's formation provenance without
necessarily belonging to its maintenance provenance" ([TERM-100](../terms.d/TERM-100.md)). A13 §4
adds that a collective capacity comes where members "must regulate
adversity together", and [DISTINCTION-033](../distinctions.d/DISTINCTION-033.md) files that as the
difference between a common driver and mutual regulation.

This claim's caveat applies unchanged. Veterans' bonds that persist after
the hardship are equally produced by "learned individual dispositions";
A13 does not separate them. [CLAIM-2029](CLAIM-2029.md)'s section on what would tell
the routes apart uses this claim's intervention on the couplings. Military
training is a candidate specimen in which a common drive is withdrawn on a
known date. The assistant's reading (Claude, in this session); no change
to this claim proposed.
