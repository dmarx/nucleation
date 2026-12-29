---
number: 649
status: Proposed
formerly:
- CLAIM-tmpkr3ti
title: 'Absent response is diagnostic evidence'
short_label: "Silence is diagnostic"
statement: >-
  An absence of response under an inserted intervention with an expected
  response profile is diagnostic evidence about the mechanism under test,
  carried with nothing emitted: under a probabilistic response model it
  shifts support toward fault by its likelihood ratio, and in the limiting
  case of a deterministic, independently validated response guarantee it
  entails that the guarantee was violated
version: 3
history:
- version: 2
  date: '2026-11-12'
  note: >-
    Revised at the review of #483 the owner relayed on 2026-11-12. The
    review objected that version 1 read "means" in Grice's factive sense
    while its own worked model has a 2% error rate, so the likelihood
    ratio of 49 establishes strong evidence, not that the mechanism is
    broken, and restricting the claim to cases where it really is
    broken makes the account retrospective. The claim now separates two
    readings, each with its own criterion of correctness. The defeasible
    reading is the general one and the factive reading its limiting
    case. The defeater is rewritten to match. The owner's U3 wording
    stays quoted as the owner's; the narrowing is the review's. Old
    title: A failure to respond under an inserted intervention with an
    expected response profile means that the mechanism under test is
    broken: the meaning is carried by an absence, with nothing emitted.
- version: 3
  date: '2026-11-18'
  note: >-
    Carries distributed-agency after its own line(s) under ADR-085,
    which it takes part in: bears_on QUESTION-285 (distributed-
    agency). Found at the line audit of 2026-11-18. No other change.
role: thesis
warrant: interpretive
defeated_if: >-
  For the defeasible reading: a correctly delivered intervention with a
  stated expected response model under which the absence is no likelier
  with the mechanism out of profile than in it (likelihood ratio 1), and
  yet the absence is still taken as evidence of a fault; or an argument
  that shifting support among fault hypotheses is not meaning in any
  sense the record uses (TERM-089's operational sense, or Grice's natural
  meaning in its evidential use) but only an observer's inference. For
  the factive reading: a response guarantee that is deterministic and
  independently validated, the intervention delivered as the guarantee
  specifies, no response, and the guarantee not violated. Not defeated
  by a silence that fails to say which component failed: both readings
  are about the mechanism under test as a whole, its test path included
  (A5 §1). Not defeated by an absence the model gives a low but nonzero
  probability under health: that is what "defeasible" means here.
tags:
- philosophy-of-language
- epistemology
- causality
date: '2026-11-12'
line:
- record-as-apparatus
- pragmatic-transport
- distributed-agency
grounds:
- CASE-240
bears_on:
- QUESTION-285
summary: >-
  The owner's, U3 of the exchange "Meaning Transmission Explained"
  (2026-11-07): "if the alarm doesn't trigger when presented with
  appropriate conditions (i.e. the debugger interrogates the system by
  inserting an intervention with a particular expected response profile)
  that *means* the alarm mechanism is broken." It was put forward as a
  case of meaning with no sentient emitter, on U1's question. Narrowed
  at the review of [#483](https://github.com/dmarx/nucleation/issues/483) the owner relayed on 2026-11-12 into two
  readings with their own criteria of correctness. Defeasible: under a
  probabilistic response model the absence shifts support toward fault
  hypotheses, as with the likelihood ratio of 49 in [CASE-242](../cases.d/CASE-242.md); it is
  correct when the shift matches the model, whether or not the
  mechanism turns out broken. Factive: under a deterministic,
  independently validated response guarantee, the absence entails that
  the guarantee was violated; it is correct only when it was. The first
  is the general reading, the second its limiting case. Proposed.
---
<!-- pattern-ok-file: retired-citations CASE-240, CLAIM-1489 — Proposed or new; cited in the note of 2026-11-28 on the exchange "Explain Questions Answer Game" -->
<!-- pattern-ok-file: retired-citations CLAIM-651, CASE-242, ARG-085, ARG-084 — filed from the same exchange, Proposed -->
<!-- pattern-ok-file: retired-citations THEORY-220 — Proposed; readings cited with their standing -->

# CLAIM-649: Absent response is diagnostic evidence

## The claim

The owner, at U3 of the exchange "Meaning Transmission Explained"
(https://chatgpt.com/share/6af517f7-cb48-83ea-8395-df7d52333dc7), on the
smoke detector of [CASE-243](../cases.d/CASE-243.md): "consider someone debugging a
malfunctioning system. if the alarm doesn't trigger when presented with
appropriate conditions (i.e. the debugger interrogates the system by
inserting an intervention with a particular expected response profile)
that *means* the alarm mechanism is broken."

U1 asked how meaning can be transmitted "independent of any sentient
emitter or receiver". The owner's case answers the emitter half in an
unexpected way. Nothing is emitted. The broken detector produces no
signal, and "Indeed, its failure might prevent it from generating any
output whatsoever" (A5 §2). What carries the meaning is an absence. It
carries it only because an intervention with an expected response was put
to the system.

## Two readings of "means"

The review of [#483](https://github.com/dmarx/nucleation/issues/483) the owner relayed on 2026-11-12 separated the two
readings below. Its summary: "meaningful diagnostic evidence need not be
infallible evidence."

| reading | model of the response | what the absence establishes | correct when |
|---|---|---|---|
| **defeasible** (general) | probabilistic: P(response \| healthy, do(I)) and P(response \| fault, do(I)) | a shift of support toward fault, by the likelihood ratio P(none \| fault, do(I)) / P(none \| healthy, do(I)) | the shift is the one the model licenses; it stays correct if the mechanism turns out healthy |
| **factive** (limiting) | deterministic: a response guarantee, validated independently of this test | that the guarantee was violated | the guarantee was in fact violated |

- **The defeasible reading is the general one.** In [CASE-242](../cases.d/CASE-242.md)'s chain,
  with a 2% readout error, the silent injector test has a likelihood
  ratio of 0.98/0.02 = 49, and silence in clean air has 1. That is A5 §1's
  contrast made exact (recomputed): "In ordinary operation, silence is
  compatible with normal functioning. Under controlled stimulation,
  silence can be evidence of a malfunction." It is evidence before
  anyone knows whether the mechanism is broken, which is what a diagnosis
  is for.
- **The factive reading is its limiting case.** As the healthy
  probability of no response goes to zero, the likelihood ratio grows
  without bound. Where a response guarantee holds with certainty and has
  been validated independently of the test, the absence entails a
  violation. This is natural meaning in Grice's sense, "x means that p
  entails p" ([NOTE-735](../notes.d/NOTE-735.md); [THEORY-444](../theory.d/THEORY-444.md)), and holds only under the guarantee.
- **The owner's "*means*"** is the second reading if the debugger's
  "appropriate conditions" carry such a guarantee, and the first if they
  carry only a reliable expectation. The claim takes the first as the
  general case.
- **Both readings are about the mechanism under test, its test path
  included.** A failed injector makes the absence count against the
  arrangement, not the detector (A5 §1; [CASE-152](../cases.d/CASE-152.md)).

## What the record already holds, and what this adds

- **The formal core is held and demonstrated.** [CLAIM-414](CLAIM-414.md) and [CLAIM-407](CLAIM-407.md):
  systems that agree under ordinary operation can differ in their response
  to an intervention, which only the intervention exposes.
- **That one silence does not localize the fault is held** ([CASE-152](../cases.d/CASE-152.md)).
- **Inquiry fixing what would count as an answer is held** ([CLAIM-470](CLAIM-470.md)).
- **New here** is the semantic reading. The record's line on meaning with
  no sentient party ([TERM-089](../terms.d/TERM-089.md), [CLAIM-525](CLAIM-525.md), [QUESTION-285](../questions.d/QUESTION-285.md)) locates meaning in
  what an organization does with a difference that reaches it. This claim
  locates it in a difference that does not arrive, read against a response
  the intervention made expected. On both readings the meaning lies in the
  relation among the intervention, the response model and the outcome,
  not in any signal (A5 §2: "The meaning is not encoded in the silence
  alone").

## What it does not say

- That the debugger must be sentient. A5 §3 replaces the person with an
  automated tester. What a tester needs to register a bounded
  non-response is [CLAIM-651](CLAIM-651.md).
- That the response model is the system's own. Here it is the designer's
  ([QUESTION-128](../questions.d/QUESTION-128.md); [THEORY-220](../theory.d/THEORY-220.md) for a system that holds its own).
- Which component failed, or how a real test's error rates are known.

The inference to the defeasible reading is [ARG-085](../arguments.d/ARG-085.md), and to the
factive reading under a guarantee, [ARG-084](../arguments.d/ARG-084.md).

## Note of 2026-11-28: the exchange "Explain Questions Answer Game", U8–A15

The owner's U8 ([CLAIM-1489](CLAIM-1489.md)) takes this claim's case as a premise: "an indicator
sensor can 'communicate' that it is broken during a diagnostic that
produces no output from the sensor", and generalizes it: "all processes are
capable of communicating a negative appraisal". A15 §1 cites [CASE-240](../cases.d/CASE-240.md),
this claim and [CLAIM-651](CLAIM-651.md) correctly and narrows the generalization: the
failing process need not appraise; obstruction is general, negative
evidence needs "an appropriate observational arrangement" (this claim's
inserted intervention with an expected response profile), and negative
appraisal needs an interpreting process. That is the claim's own scope: the
evidence is carried "with nothing emitted", and the inference is the
tester's. The claim is unchanged.
