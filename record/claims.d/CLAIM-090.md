---
number: 90
status: Active
formerly:
- CLAIM-tmppvvyq
title: 'Stable endpoints can be far from the ancestor'
statement: >-
  Serial transmission is reconstructive and filtered by the transmitters'
  inductive biases, so a stable endpoint can be far from the ancestral
  utterance while remaining interpretable
version: 5
history:
- version: 2
  date: '2026-10-16'
  note: >-
    THEORY-489 added to grounds. The section on evidence from human
    chains argues from the Kalish, Griffiths and Lewandowsky result, which
    that THEORY now states with its limits. The claim is unchanged.
- version: 3
  date: '2026-10-29'
  note: >-
    LIT-768 (Bartlett) removed from grounds by the thirteenth status
    review (ADR-058): it is cited only because the manuscript cites
    it, and the claim says it is unread here, so the body's citation
    is the link. LIT-768's supports entry for this claim is removed.
    The claim is unchanged.
- version: 4
  date: '2026-11-11'
  note: >-
    bears_on gains QUESTION-137, a relation the synthesis review of
    2026-11-11 found missing, on its note of 2026-10-29: the general
    form "waits on a chain whose endpoint matches a prior measured on
    its own transmitters before transmission (QUESTION-137)". The line
    is unchanged under ADR-085: the target's line is already this
    entry's. No other change.
- version: 5
  date: '2026-12-07'
  note: >-
    Active in the promotion review of 2026-12-07 (ADR-tmp0ao99; the
    curation entry of 2026-12-07 08:56), at the owner's word: "promote the
    652". A manuscript's argument works it in, so its wording is adopted,
    and the review found nothing on the record against holding it. Its
    untested defeater is carried by LEAD-187, at the owner's ruling:
    "promote them and move the untested defeaters into LEADs".
role: thesis
warrant: empirical
defeated_if: >-
  A serial-reproduction or iterated-learning chain whose stationary
  output tracks the ancestral input rather than any measured prior of
  the transmitters.
tags:
- linguistics
- cognition
- compositionality
date: '2026-10-09'
line: pragmatic-transport
works:
- what-survives-translation
- governance-of-becoming
- from-obstruction-to-reorganization
- organizational-origins-of-misalignment
grounds:
- THEORY-155
- LIT-769
- LIT-771
- THEORY-489
summary: >-
  The manuscript's §8, citing Bartlett, Griffiths and Kalish, and Kirby,
  Cornish and Smith together as showing the same thing. [CLAIM-066](CLAIM-066.md)
  separates what each shows.
bears_on:
- QUESTION-137
---
<!-- inactive-ok-file: LIT-768 — Unavailable; Bartlett, cited from the manuscript and said to be unread, no ground here -->
<!-- inactive-ok-file: CLAIM-068 CLAIM-182 CLAIM-191 — Proposed; the dependents a narrowing would not free, named in the note of 2026-11-20, cited as open -->

# CLAIM-090: Stable endpoints can be far from the ancestor

## The claim

§8: "Bartlett's serial reproduction experiments and Bayesian iterated-learning
models both show that transmission is reconstructive and filtered by inductive
biases rather than neutral copying." The manuscript adds the data-processing
inequality: information about the ancestor cannot increase along a Markov
chain, even as later retellings become easier to process.

## What it does not say

It does not say messages get less comprehensible along a chain; the manuscript
is explicit that conventionalization can make them easier. Bartlett is unread
here ([LIT-768](../literature.d/LIT-768.md)).

## Evidence from human chains

Kalish, Griffiths and Lewandowsky ([LIT-820](../literature.d/LIT-820.md)) report human
function-learning chains: 28 of 32 converged on a positive linear function,
a bias stated before the experiment, mostly whatever the starting function.
Two of the eight negative-start families ended on the negative linear
function, which is partial counter-evidence. The prior was taken from
earlier studies rather than measured on these learners.

## Note of 2026-10-29: what holds it back

The claim's general form, that transmission is filtered by the transmitters'
inductive biases, waits on a chain whose endpoint matches a prior measured
on its own transmitters before transmission ([QUESTION-137](../questions.d/QUESTION-137.md)). [THEORY-489](../theory.d/THEORY-489.md)'s
chains converge on a bias taken from earlier studies and do not tell
sampling learners from MAP learners. [CASE-068](../cases.d/CASE-068.md)'s priors were measured after
the experiment (Moussaïd), or predict less than the received message
(Jagiello and Hills). [ARG-035](../arguments.d/ARG-035.md), from the two readings the manuscript cites,
is Proposed because it holds only for sampling learners.

## Note of 2026-11-20: what holds it back

The wait of 2026-10-29 is not over: no chain the record holds ends on a
prior or bias measured on its own transmitters before transmission
([QUESTION-137](../questions.d/QUESTION-137.md); [LEAD-187](../leads.d/LEAD-187.md) is the plan to find or run one). The moves since
were checked: version 4 added only a bearing, and [LIT-1895](../literature.d/LIT-1895.md) ([NOTE-1478](../notes.d/NOTE-1478.md)) is
a formal instance with a stated bias whose endpoint is the zero function,
measuring no human prior. Narrowing the title to [THEORY-489](../theory.d/THEORY-489.md)'s one
function-learning task would free nothing, since [CLAIM-068](CLAIM-068.md) waits on
chains from different stances and [CLAIM-191](CLAIM-191.md) on [CLAIM-182](CLAIM-182.md).
