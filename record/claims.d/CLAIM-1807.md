---
number: 1807
status: Proposed
formerly:
- CLAIM-tmpt2wef
title: 'Excess log loss on developmental outcomes splits into information the representation lost and error in reading it'
short_label: "Foresight error splits"
statement: >-
  For a learner whose representation R is a function of its history H,
  predicting an outcome Y under a randomly assigned intervention A, the
  expected log loss in excess of H(Y | H, A) equals I(Y; H | R, A), the
  developmentally relevant information R does not keep, plus the expected
  divergence of its predictor from p(Y | R, A); both are nonnegative, so a
  small excess bounds each, but the excess is observable only where the
  floor H(Y | H, A) is known, and a falling excess does not show either
  part falling
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the decomposition: a joint distribution of H, A and Y, a
  representation R = R(H) and a predictor for which the excess differs
  from the sum of the two terms. Not defeated by settings where A is not
  randomized, which the claim excludes.
version: 1
tags:
- information-theory
- cognition
- causality
date: '2026-12-03'
line:
- learning-and-inquiry
- formal-apparatus
bears_on:
- QUESTION-575
complements:
- CLAIM-1732
summary: >-
  A's §8, "an information-theoretic result about private cultivation", in
  the synthesis the owner pasted on 2026-12-03. The decomposition is
  correct (checked numerically). A calls it "an observable upper bound on
  the amount of developmentally relevant information the learner has
  failed to preserve". It is observable only with the floor H(Y | H, A),
  which is unknown unless outcomes are deterministic given history and
  intervention (a correction by the assistant, Claude, in this session).
  The statement carries the corrected form. A's qualification, that the
  two parts can move in opposite directions, ties it to the record's
  distinction between content and the consumers that read it
  ([CLAIM-1418](CLAIM-1418.md)). The wording is A's, as corrected; adopting it is the
  owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1100, CLAIM-1142 — new or Proposed; the study and held claims the second turn maps to -->
<!-- pattern-ok-file: retired-citations CLAIM-003, CLAIM-1418 — Proposed, Rejected or new; entries of the filing of 2026-12-03 and held entries cited as open -->

# CLAIM-1807: Excess log loss on developmental outcomes splits into information the representation lost and error in reading it

## A's decomposition

L(R, p̂) − H(Y | H, A) = I(Y; H | R, A) + E_{R,A} D_KL(p(Y | R, A) ‖ p̂(Y | R, A)).

| Component | A's interpretation |
|---|---|
| I(Y; H \| R, A) | "Developmentally relevant information not preserved in the acquired representation" |
| Expected KL divergence | "Error in the prediction procedure that operates on the retained representation" |

It follows from E[−log p̂] = H(Y | R, A) + E KL. Since R is a function of
H, H(Y | H, A) = H(Y | H, R, A), and so H(Y | R, A) − H(Y | H, A) =
I(Y; H | R, A). Random assignment of A makes p(Y | H, A) the
interventional law. Checked in this session with `python3 -I` on a
discrete example (four histories, two interventions, three outcomes, a
two-class R): both sides 1.119561.

## Correction (the assistant's)

What a measurement sees is L, not L − H(Y | H, A). The floor is the
outcome's irreducible unpredictability given the whole history, and no
learner's loss reveals it. In the check above the floor is 0.826 and L is
1.945. So L bounds I(Y; H | R, A) only after an unknown floor is
subtracted. The bound is observable outright when outcomes are
deterministic given history and intervention, so that the floor is 0. It
is also observable when the floor is estimated by a predictor known to be
near-optimal. Comparing learners on the same tasks cancels the floor
from their difference of losses. That difference is not a difference of
lost information, though, since the KL terms differ too.

## What A draws from it

"The representation could improve while its consumers deteriorate, or
vice versa." That is the record's account of access: the same content
can drive a computation without being in a format the flexible consumers
read ([CLAIM-1418](CLAIM-1418.md), [CLAIM-003](CLAIM-003.md)). A ties it to the J-space work ([LEAD-290](../leads.d/LEAD-290.md)).

## Note of 2026-12-04: A states the floor caveat

In the exchange's second turn (§8), A states the caveat this claim's
correction added: the excess log loss bounds divergence only above the
entropy floor, and the floor is not observed. A also proposes that
improvements in prediction lag improvements in the model behind them.
The record holds the nearest neighbours in [CLAIM-1100](CLAIM-1100.md) and [CLAIM-1142](CLAIM-1142.md).
There, what is decodable from a learner is stored, not yet known, and
storing, believing and knowing come apart. A lag in either direction is
one of the measurements [LEAD-372](../leads.d/LEAD-372.md) would take.
