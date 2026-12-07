---
number: 66
status: Superseded
formerly:
- CLAIM-tmpj2kjo
title: 'Kirby and Griffiths results are narrower'
statement: >-
  Kirby, Cornish and Smith show structure emerging under transmission with
  an experimenter's filter, not filtering by measured inductive biases, and
  Griffiths and Kalish's convergence to the prior holds only for sampling
  learners
version: 2
history:
- version: 2
  date: '2026-10-28'
  note: >-
    Moved to ARG-035 under ADR-061, as an argument about
    support; the claim's text below is unchanged.
role: granted
warrant: interpretive
tags:
- linguistics
- cognition
- compositionality
date: '2026-10-09'
line: pragmatic-transport
works:
- what-survives-translation
superseded_by:
- ARG-035
grounds:
- THEORY-155
- LIT-771
- LIT-769
summary: >-
  From the readings of Griffiths and Kalish ([NOTE-599](../notes.d/NOTE-599.md)) and Kirby,
  Cornish and Smith ([NOTE-596](../notes.d/NOTE-596.md), Skimmed). The manuscript cites them as
  showing one thing; they show different things.
---
<!-- inactive-ok-file: ARG-035 — Proposed; the argument this claim moved to -->
<!-- inactive-ok-file: CLAIM-090 — Proposed; the claim this objection was to, open -->
<!-- inactive-ok-file: CLAIM-234 — Superseded; moved to an argument the same day, cited as the claim that rested on this one -->

# CLAIM-066: Kirby and Griffiths results are narrower

## The claim

Kirby et al. measured no prior and use no Bayesian learners. Without the
homonym filter (Experiment 1) the languages collapsed to two to five words
that underspecified meaning; compositional structure appeared only when the
experimenter removed homonyms before each generation (Experiment 2), which is
a selection on the data, the case Griffiths and Kalish's analysis explicitly
excludes. Griffiths and Kalish show convergence to the prior for learners who
sample from the posterior; learners who take the most probable language depend
also on how much data passes between generations, and can amplify weak biases
([THEORY-155](../theory.d/THEORY-155.md)).

## What it does not say

It does not undercut the manuscript's §8 conclusion that a stable endpoint can
be far from the ancestor: for sampling learners the stationary distribution is
the prior, independent of the starting language. It says the three citations
are not one finding, and that which learner model applies decides whether the
endpoint reflects the learners or the transmission filter.

## A chain without a filter

Kalish, Griffiths and Lewandowsky ([LIT-820](../literature.d/LIT-820.md)) supply the unfiltered chain
with a bias stated in advance that Kirby, Cornish and Smith lack. They still
cannot tell sampling learners from MAP learners.

## Note of 2026-10-28: moved to [ARG-035](../arguments.d/ARG-035.md)

This claim says what two sources show, and that the manuscript cites them as showing one thing. Its reading is already [THEORY-155](../theory.d/THEORY-155.md)'s, homonym filter and MAP case included, so nothing goes to a THEORY, and its objection moved to [ARG-035](../arguments.d/ARG-035.md), from [THEORY-155](../theory.d/THEORY-155.md) and [LIT-771](../literature.d/LIT-771.md) to [CLAIM-090](CLAIM-090.md), form source, Proposed. [CLAIM-234](CLAIM-234.md), the Active claim that rested on it, moved to an argument the same day, so [ADR-061](../decisions.d/ADR-061.md)'s split rule, applied after the moves, does not hold it. The text above is unchanged.

## Note of 2026-12-07: out of what-survives-translation, which its successor holds

Re-read at the owner's request under [ADR-tmpwc5v5](../decisions.d/ADR-tmpwc5v5.md) as revised on 2026-12-07 (a
citation of a Superseded entry passes to its successor): the workbench entry of 2026-10-09 cites it for the narrower reading of the iterated-learning results; its text moved unchanged into [ARG-035](../arguments.d/ARG-035.md) ([ADR-061](../decisions.d/ADR-061.md)). The passage
draws on nothing that [ARG-035](../arguments.d/ARG-035.md) does not hold, and [ARG-035](../arguments.d/ARG-035.md) is a member of what-survives-translation, so
this entry leaves the work. The note is the assistant's (Claude, in this
session).

## Note of 2026-12-07: what-survives-translation restored

At the owner's word of 2026-12-07: "retiring in the status should be
sufficient without modifying field values like this that might be useful
for reconstructing provenance". This entry was a member of what-survives-translation
before it was superseded, so the work is restored to its `works:` as
provenance. The work's page leaves it out by status ([ADR-tmpwc5v5](../decisions.d/ADR-tmpwc5v5.md)). Its
successor remains the in-force member that the work's citations pass to.
The note above that took the work out is left as written. The note is the
assistant's (Claude, in this session).
