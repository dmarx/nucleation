---
number: 70
status: Active
formerly:
- CLAIM-tmpjl8xd
title: 'A global kernel carries global extensions'
short_label: "Global extension carried"
statement: >-
  Transport induced by one global stochastic kernel carries a global
  extension of the source model to a global extension of the target model
version: 2
history:
- version: 2
  date: '2026-11-11'
  note: >-
    Stale text corrected, from the by-topic reading review of
    2026-11-11: the note of 2026-10-27 says THEORY-174's
    characterization half stays Proposed. THEORY-174 was promoted
    on 2026-10-29. A dated correction after the note says so, as
    CLAIM-121, CLAIM-125 and CLAIM-245 carry; the note is kept as
    written and the grounds are unchanged. No other change.
role: thesis
warrant: demonstrated
defeated_if: >-
  A source model with a global extension, transported by restrictions of
  one global kernel, yields a target model with no global extension.
tags:
- mathematics
- contextuality
date: '2026-10-08'
line:
- pragmatic-transport
- formal-apparatus
works:
- what-survives-translation
answers:
- QUESTION-240
uses:
- TERM-008
grounds:
- LIT-846
- THEORY-720
summary: >-
  Proposition II of A84, Proposition B2 of C6, the manuscript's
  Proposition 2. Without a common global kernel preservation is not
  automatic, which leaves open whether transport can create or destroy
  contextuality.
---
<!-- pattern-ok-file: retired-citations CLAIM-105 — Proposed; open, and cited as open: the claim, argument or reading is under test, not settled -->

# CLAIM-070: A global kernel carries global extensions

## The claim

A84, Proposition II: global noncontextuality is preserved under local
postprocessing "induced by a common global stochastic channel". Manuscript §6:
"Suppose source e is the collection of marginals of a global distribution p, and
each K_C is the appropriate restriction of one global stochastic kernel K_X into
the target full outcome space. Then (K_X)#p has the required target marginals
and is a global extension of the transported model."

## What it does not say

C6: "Without a common global kernel or a compatible target cover, preservation
is not automatic." It gives a sufficient condition for a transport ([TERM-008](../terms.d/TERM-008.md)<!-- ref::uses: TERM-008 -->) not to create
contextuality. It says nothing about transports that destroy or create it, which
is where [CLAIM-105](CLAIM-105.md) and [QUESTION-004](../questions.d/QUESTION-004.md) sit.

## What was checked

C7 Appendix A, read on 2026-10-09: "assume a source global law p and a target
global kernel K_X such that every K_C#e_C equals the marginal of K_X#p on τ(C).
Then K_X#p is an explicit global extension." As written this assumes its
conclusion: the equality of marginals is the hypothesis. The manuscript's
statement is the real one. Each K_C is "the appropriate restriction" of K_X,
which reads as naturality: the marginal of K_X on τ(C) depends only on the
source outcome's restriction to C and equals K_C applied to it. Then the
marginal of K_X#p on τ(C) is K_C#(ρ_C#p) = K_C#e_C, since p's marginal on C is
e_C. That is the one-line argument the manuscript gives ("direct by
compatibility of pushforward with marginalization"), and it holds. Active, on
that reading of "appropriate restriction"; Appendix A's own proof restates the
hypothesis and adds nothing. Appendix A also adds the right limit: "The assertion
becomes false if one assumes only local kernels with no globally compatible
realization." 

## Prior art

This proposition is a special case of Karvonen's "Categories of Empirical
Models" ([LIT-846](../literature.d/LIT-846.md)). His natural transformation σ is exactly the component on the whole measurement set, a single global kernel, and his
Lemma 3.12 states the limit that local kernels need not glue. The record's
reader drew this mapping; Karvonen does not mention translation. The
manuscript should cite it, and this claim now names it in its grounds,
with the THEORY that states the general result ([THEORY-174](../theory.d/THEORY-174.md)): classical
simulations between scenarios, cover-changing ones included, never create
contextuality. The open remainder is [CLAIM-125](CLAIM-125.md).

## Note of 2026-10-27: grounded in the proved half

The status review of this date ([ADR-057](../decisions.d/ADR-057.md)) moved this claim's ground from
[THEORY-174](../theory.d/THEORY-174.md) to [THEORY-720](../theory.d/THEORY-720.md). The claim uses the classical simulations and their
monotonicity, that they never create contextuality, which is proved in
refereed venues and Active as [THEORY-720](../theory.d/THEORY-720.md). It does not use [THEORY-174](../theory.d/THEORY-174.md)'s
characterization, that a map is such a simulation exactly when a
non-contextual model of the hom scenario induces it. That half waits on an
independent proof of the corrected Theorem 44 and stays Proposed.

Correction of 2026-11-11: [THEORY-174](../theory.d/THEORY-174.md) is Active since the fifteenth status
review (2026-10-29), on a checked re-derivation of the corrected Theorem 44
(its note of 2026-10-29). This claim's grounds are unchanged, and
[THEORY-174](../theory.d/THEORY-174.md) is not among them.
