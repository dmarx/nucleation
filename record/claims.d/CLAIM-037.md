---
number: 37
status: Proposed
status_note: >-
  On 2026-10-29: "Needs Contextuality-by-Default" is contested by two
  sheaf routes the record holds that allow for signalling: LIT-843's
  causal past and LIT-844's signalling-corrected test. LIT-844's data
  show the two verdicts diverging (0.148% against 71.1%) without showing
  which is right. It goes Active on a comparison of a sheaf route with
  CbD 2.0 on one signalling data set.
formerly:
- CLAIM-tmpaviuz
title: 'Contextuality is failure of global extension'
statement: >-
  Formal contextuality is a failure of global extension, distinct from
  ordinary context dependence, and needs Contextuality-by-Default when
  marginals shift with context
version: 5
history:
- version: 2
  date: '2026-10-19'
  note: >-
    Split under ADR-043 at the owner's direction, carrying out the promotion
    audit's decision (record/promotion-audit/decisions/CLAIM-037.yaml, batch
    002). The coincidence of the two criteria on consistently connected systems,
    which NOTE-600 states as the reader's inference and which was the second
    disjunct of the defeat condition, is now CLAIM-374, demonstrated and Active,
    with a proof. This claim rests on it and keeps the methodological thesis,
    that formal contextuality "needs Contextuality-by-Default when marginals
    shift with context". LIT-843's causal-past route contests that "needs", so
    the warrant is interpretive. The defeat condition keeps its first disjunct.
    The title is unchanged, and the status stays Proposed.
- version: 4
  date: '2026-10-29'
  note: >-
    Grounds moved as the note of 2026-10-29 directed (thirteenth status
    review, ADR-057): LIT-831, CbD 2.0, added; LIT-777 stays for cyclic
    and consistently connected systems, and THEORY-722 and THEORY-168 are
    cited in the body only, since they qualify the claim rather than
    ground it. The summary no longer cites CLAIM-069, whose successor
    ARG-022 is Rejected, and the Superseded CASE-008 is dropped from
    illustrated_by, its successor CASE-035 being listed. The claim is
    unchanged.
- version: 5
  date: '2026-12-22'
  note: >-
    In the grounds, LIT-842 is replaced by its reading, THEORY-623, which
    holds that the corpus models are all signalling (NOTE-645), as CLAIM-800
    v2 and CLAIM-830 v2 do. "What it does not say" now states the limit on
    "needs" that sat in the history of version 2, in "Language data are
    signalling" and in the dated note of 2026-10-19: where the shift can be
    attributed to a declared causal order, LIT-843's causal-past route
    (THEORY-171, NOTE-646) applies the sheaf criterion instead. The
    statement and status are unchanged.
role: thesis
warrant: interpretive
defeated_if: >-
  A pragmatic data set in which inconsistent connectedness is handled by
  the sheaf-theoretic test without loss.
tags:
- contextuality
- philosophy-of-language
date: '2026-10-09'
line:
- pragmatic-transport
- formal-apparatus
works:
- what-survives-translation
rests_on:
- CLAIM-374
grounds:
- THEORY-012
- LIT-016
- LIT-777
- LIT-831
- THEORY-623
- LIT-844
- THEORY-014
- THEORY-020
summary: >-
  The manuscript's §3 and §9. It separates three things: context
  dependence, stochastic noncommutativity, and contextuality as an
  obstruction to a global section. Its note of 2026-10-29 names the
  version it should cite: CbD 2.0 ([LIT-831](../literature.d/LIT-831.md)).
complements:
- CLAIM-041
- CLAIM-044
- CLAIM-131
- CLAIM-141
- CLAIM-143
- CLAIM-310
---
<!-- pattern-ok-file: retired-citations CASE-417, CLAIM-1176, CLAIM-1164, CLAIM-1166, CLAIM-1207 — new; filed by the lead run of 2026-11-23 -->
<!-- pattern-ok-file: retired-citations THEORY-2615 — Proposed; filed by the lead's readings run of 2026-12-08 -->

# CLAIM-037: Contextuality is failure of global extension

## The claim

An observational scenario is a cover of observables by jointly accessible
contexts; an empirical model is noncontextual when a global law has the
contexts' laws as marginals (Abramsky and Brandenburger, [LIT-016](../literature.d/LIT-016.md)). The
manuscript insists that this is not every context effect: asking two questions
together may shift one's marginal, and then Contextuality-by-Default
(Dzhafarov and Kujala, [LIT-777](../literature.d/LIT-777.md)) is the right tool. Order effects (AB ≠ BA)
occur in classical Markov systems and establish no contextuality (§9).

## What it does not say

It does not claim pragmatic observables are contextual; the parity example
(solidarity, condemnation, humour) is offered as an obstruction pattern, not a
finding about judgements. [NOTE-600](../notes.d/NOTE-600.md)'s reader adds that for consistently
connected systems the two criteria coincide, and that this is the reader's
inference, not the paper's.

Nor does it say that Contextuality-by-Default is the only tool when
marginals shift. Where the shift can be attributed to a declared causal
order, Abramsky, Barbosa and Searle's causal-past route ([LIT-843](../literature.d/LIT-843.md),
[THEORY-171](../theory.d/THEORY-171.md)) makes signalling from the causal past part of the classical
model, and the sheaf criterion applies to the relaxed no-signalling
conditions. CbD is needed where the signalling cannot be so attributed,
which is the paper's own account of the difference. The subject-to-verb
influence that makes Wang et al.'s corpus models signal is the kind of
thing a declared order could absorb ([NOTE-646](../notes.d/NOTE-646.md)). So "needs" holds, as stated,
for shifts no declared causal order accounts for; whether it concedes to
"can handle" beyond them is open ([CLAIM-1164](CLAIM-1164.md), [CLAIM-1166](CLAIM-1166.md), [CLAIM-1207](CLAIM-1207.md)).

## Language data are signalling

In Wang et al. ([LIT-842](../literature.d/LIT-842.md), read in [THEORY-623](../theory.d/THEORY-623.md)), every model estimated from the corpora is signalling.
The sheaf criterion could not be applied to any of them, and only
Contextuality-by-Default could. That is direct support for this claim.

Abramsky, Barbosa and Searle ([LIT-843](../literature.d/LIT-843.md)) offer a second route. In their
approach, signalling from a declared causal past becomes part of the
classical model.

## The BERT study, again

In Lo et al. ([LIT-844](../literature.d/LIT-844.md)) every instance signals unless all its probabilities are
½. The two criteria that allow for signalling then diverge widely: 71.1%
of instances are contextual by Contextuality-by-Default, 0.148% by the
sheaf criterion. That supports this claim.

## Note of 2026-10-12: evidence now linked

Two THEORYs now ground this claim:

- [THEORY-014](../theory.d/THEORY-014.md): in Contextuality-by-Default a signed maximally connected quasi-coupling always exists, signalling or not, and noncontextuality is the existence of a nonnegative one. This sharpens "global extension" here to mean nonnegative extension.
- [THEORY-020](../theory.d/THEORY-020.md): the Kochen–Specker failure cannot sit in any one context, only in the agreement where contexts overlap. It is the deterministic case of [THEORY-012](../theory.d/THEORY-012.md), which already grounds this claim.

## Note of 2026-10-19: split under [ADR-043](../decisions.d/ADR-043.md)

That the two criteria coincide on consistently connected systems is now
[CLAIM-374](CLAIM-374.md). It is proved there, for connections of any size, and it is
Active. The defeat condition's second disjunct, a consistently connected
system on which they disagree, now belongs to that claim, so it is removed
here. This claim keeps the thesis about systems whose marginals shift. It is
supported by [LIT-842](../literature.d/LIT-842.md) and [LIT-844](../literature.d/LIT-844.md), and contested by [LIT-843](../literature.d/LIT-843.md)'s causal-past
route, which folds signalling into the classical model instead. Per
[CLAIM-069](CLAIM-069.md), the version of Contextuality-by-Default it should name is the
one with multimaximal couplings, for observables in more than two contexts.
The thesis is interpretive until the record compares the two routes on a
signalling data set, or concedes "needs" to "can handle".

## Note of 2026-10-29: its source argument is Rejected

[ARG-022](../arguments.d/ARG-022.md), which held that the 2016 Contextuality-by-Default paper ([LIT-777](../literature.d/LIT-777.md))
grounds the criterion the manuscript's general observational covers need,
is Rejected: [THEORY-168](../theory.d/THEORY-168.md)'s note of this date works a binary system with a
content in four contexts on which the 2016 criterion and CbD 2.0 disagree.
For contents in more than two contexts, the ground this claim's
"needs Contextuality-by-Default" should cite is CbD 2.0, Dzhafarov and
Kujala's multimaximal criterion ([LIT-831](../literature.d/LIT-831.md), read in [NOTE-643](../notes.d/NOTE-643.md)), with
[THEORY-722](../theory.d/THEORY-722.md) and [THEORY-168](../theory.d/THEORY-168.md) for how the verdict depends on the
representation. [LIT-777](../literature.d/LIT-777.md) still grounds it for cyclic and consistently
connected systems, where the two versions agree. Moving the ground is left
to the next pass on this claim.

## Note of 2026-11-23: the comparison its promotion names, run

The comparison this claim's note of 2026-10-29 asks for was run on
[LIT-844](../literature.d/LIT-844.md)'s published figures. The per-instance probabilities are not
published, so the 51,966,480 instances could not be reanalysed one by one
([CASE-417](../cases.d/CASE-417.md)).

**What the comparison shows** ([CLAIM-1176](CLAIM-1176.md), demonstrated). On
[LIT-844](../literature.d/LIT-844.md)'s support, the corrected sheaf test is the signalling threshold
SF < 1/6 and CbD 2.0 is Δ < 2. The sheaf set lies inside the CbD set, so
the 36,861,830 diverging instances are all CbD-contextual and not
sheaf-contextual. Read as "the no-signalling part is contextual", the
sheaf route is SF < 1 instead, and calls at least 71.1% contextual.
Either way, the sheaf test [LIT-844](../literature.d/LIT-844.md) applies is a sufficient test on these
data, not an exact one. So this claim's defeat condition, a sheaf test
that handles inconsistent connectedness "without loss", is not met.

**What it means for "needs".** Three alternative readings are filed. The
owner chooses; the lead worker leans to the first.

- [CLAIM-1164](CLAIM-1164.md): the data cannot say which verdict is right, because
  their support is fixed. On this reading the promotion condition is not
  met, and a data set with a measured support is needed.
- [CLAIM-1166](CLAIM-1166.md): only CbD 2.0 gives a single verdict here. It
  corroborates this claim, in the form "only CbD gives a verdict".
- [CLAIM-1207](CLAIM-1207.md): on the reading of signalling as error, the sheaf figure
  is the defensible one, and "needs" concedes to "can handle". It objects
  to this claim.

The claim, its grounds and its status are unchanged.

## Note of 2026-12-08: two readings that touch "language data are signalling"

- Snow Queen ([LIT-3099](../literature.d/LIT-3099.md), [THEORY-2615](../theory.d/THEORY-2615.md), which corroborates this claim):
  a behavioural system that signals heavily and can be given a
  contextuality verdict only by a criterion that discounts signalling.
  [CASE-053](../cases.d/CASE-053.md) already counted it so; the reading confirms the figures.
- The garden-path study ([LIT-3101](../literature.d/LIT-3101.md), [NOTE-2522](../notes.d/NOTE-2522.md)) is a parallel, with no
  edge. Its authors say no-signalling "is much harder to impose on
  linguistic scenarios", and their models' signalling fraction tracks
  reading difficulty. But the models are a language model's, the contexts
  differ by the word added, and the scenarios cannot be contextual, so it
  is not evidence that judgement data signal in the sense this claim
  needs. [LIT-3101](../literature.d/LIT-3101.md)'s entry, filed unread, said more than this; it is
  corrected there.
