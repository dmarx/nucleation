---
number: 2433
status: Proposed
formerly:
- THEORY-tmpazhd8
promote_when: >-
  A re-derivation on the record, or an independent published proof, of
  Theorem 1, Lemma 1 and Theorems 2–3 for channels: prescience at every
  finite length, refinement almost everywhere under a stated input
  process with the measure named, minimality of the input-dependent
  complexity, and uniqueness when it agrees for every input process.
title: 'The causal states of a channel, grouped by future outputs given every future input, are its minimal unique prescient states'
short_label: "Channel causal states"
statement: >-
  Barnett and Crutchfield show that for a stationary, ergodic, causal
  channel on discrete alphabets, grouping joint input–output pasts by the
  conditional law of future outputs given every future input yields
  states, the ε-transducer, that are as predictive as the full past,
  jointly unifilar, refined by every equally predictive partition, of
  least entropy under any given input process, and unique when that holds
  for every input process, though their entropy depends on the input
  process driving the channel
version: 1
warrant: demonstrated
defeated_if: >-
  A channel meeting the assumptions with an equally prescient partition
  of its joint pasts that is not a refinement of the causal states almost
  everywhere under some input process, or one of lower conditional
  complexity.
tags:
- information-theory
- complex-systems
date: '2026-12-03'
source:
- LIT-3498
extends:
- THEORY-756
corroborates:
- CLAIM-152
summary: >-
  Barnett & Crutchfield (2015), [LIT-3498](../literature.d/LIT-3498.md), read in [NOTE-2444](../notes.d/NOTE-2444.md).
  Proposed: the reader followed the proofs, but the paper's own measure
  theory is loose where input processes give some pasts zero weight. It
  widens [THEORY-756](THEORY-756.md)'s coarsest-prescient result from processes to
  channels, and it is the construction behind the synthesis's
  developmental predictive state, with inputs exogenous.
---

# THEORY-2433: The causal states of a channel, grouped by future outputs given every future input, are its minimal unique prescient states

## Source

Barnett and Crutchfield (2015), [LIT-3498](../literature.d/LIT-3498.md), Eq. 9, Props. 5–6,
Theorem 1, Lemma 1 and Theorems 2–3 (pp. 12–17); read in [NOTE-2444](../notes.d/NOTE-2444.md).

## What was actually shown

Causal equivalence for channels and the ε-transducer, with the optimality
results of computational mechanics carried over: maximal prescience,
refinement by every equally prescient rival, least conditional
complexity, uniqueness, and joint unifilarity, so that the state updates
from the last input–output pair.

## What it does not show

- Anything for inputs chosen by the channel's outputs: inputs are fixed
  sequences, and the closed loop is proposed, not developed.
- Approximate causal states, or how to estimate them from data.
- Anything for a test family short of every future input and output.
