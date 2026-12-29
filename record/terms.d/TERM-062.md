---
number: 62
status: Active
formerly:
- TERM-tmp23du2
title: 'causal state'
short_label: "Causal state"
statement: >-
  causal state, of a process relative to a target future: a class of pasts
  that induce the same conditional law over a declared target future, the
  coarsest prescient partition of the pasts; the causal-state machine
  organizes those classes and the transitions they induce, and the ε-machine
  and the υ-machine are that machine for different choices of source pasts
  and target
version: 3
history:
- version: 2
  date: '2026-10-21'
  note: >-
    Clarified at the owner's second review of 2026-10-21: causal states are
    the classes of pasts, and the causal-state machine organizes them and
    their induced transitions; the ε-machine and υ-machine are machines for
    different sources and targets. Adopted: status Proposed → Active.
- version: 3
  date: '2026-11-12'
  note: >-
    Draws on THEORY-756 ("a process's own pasts for its own
    future") and THEORY-820 ("the micro pasts for a
    coarse-graining's future"). First application of draws_on
    (ADR-095). No other change.
tags:
- information-theory
- complex-systems
date: '2026-10-21'
line: formal-apparatus
summary: >-
  Crutchfield and Shalizi's causal states ([THEORY-756](../theory.d/THEORY-756.md), from [LIT-1260](../literature.d/LIT-1260.md)) and
  Rosas et al.'s υ-machine ([THEORY-820](../theory.d/THEORY-820.md)), under one definition with the
  target and the source of the pasts explicit. Used in [THEORY-820](../theory.d/THEORY-820.md),
  [THEORY-756](../theory.d/THEORY-756.md) and [CLAIM-152](../claims.d/CLAIM-152.md) with no TERM. A13 of the exchange of
  2026-10-20: "A TERM would make that concept discoverable before someone
  knows which theorem to search for", and A14 asked that it say whose
  histories are taken. It is the owner's U13 category exactly,
  "definitions we've crystallized that are not currently in conflict".
  Adopted by the owner on 2026-10-21. A13 called it "predictive state"; the
  record's word is kept.
draws_on:
- THEORY-756
- THEORY-820
- THEORY-2205
---
<!-- pattern-ok-file: retired-citations CLAIM-1732, CLAIM-1824, THEORY-2433 — Proposed, Rejected or new; the entries of the filing of 2026-12-03 cited in its dated note -->
<!-- pattern-ok-file: retired-citations THEORY-2028 — Proposed; cited in this filing of 2026-11-19 -->
<!-- pattern-ok-file: retired-citations THEORY-2205 — Proposed; the reading of Shalizi and Moore, 2026-11-22 -->

# TERM-062: causal state

## Definition

Fix a source of pasts (a process W, with past W⃗_t) and a target future
(a block Z⃗⁺ of some process Z). Two pasts are equivalent when they induce
the same conditional law over the target:

w⃗ ∼ w⃗′ ⟺ P(Z⃗⁺ | W⃗_t = w⃗) = P(Z⃗⁺ | W⃗_t = w⃗′), at every block length.

A **causal state** is a class of this relation: a set of pasts, nothing
more. The **causal-state machine** is a further object: the causal states
together with the transitions between them that the process induces, and
the symbols emitted on each. The states are the partition; the machine is
the predictive mechanism they form. A13 gave the relation as
h ∼_Z h′ ⟺ P(Z_future | h) = P(Z_future | h′), and A14 asked that the
entry "state explicitly whether the histories are taken from the
microscopic process or from the macro process. [THEORY-820](../theory.d/THEORY-820.md) depends on
comparing those two predictive-state partitions." So:

The two named machines differ in the source of pasts and the target:

- **ε-machine**, W = Z: a process's own pasts for its own future
  (Crutchfield and Shalizi; [THEORY-756](../theory.d/THEORY-756.md)).
- **υ-machine**, W = X and Z = g(X⃗): the micro pasts for a
  coarse-graining's future (Rosas et al.; [THEORY-820](../theory.d/THEORY-820.md) (b)).

The partition is the coarsest prescient one: any function of the pasts
that carries all they carry about the target future refines it
([THEORY-820](../theory.d/THEORY-820.md) (b), [THEORY-756](../theory.d/THEORY-756.md)). For a coarse-graining Z, the two coincide
exactly when Z is informationally closed ([THEORY-820](../theory.d/THEORY-820.md) (c); [TERM-068](TERM-068.md),
sense 1).

## What it is not

- **Not "predictive state" in a separate sense.** A13's name. The
  record's word is causal state, and the title keeps it.
- **Not any sufficient statistic.** It is the coarsest one ([THEORY-820](../theory.d/THEORY-820.md) (b),
  [THEORY-756](../theory.d/THEORY-756.md)).
- **Not target-free.** It is canonical only given the target, and the
  target only given the measuring instrument ([CLAIM-152](../claims.d/CLAIM-152.md)'s note of
  2026-10-20, from Crutchfield and Shalizi's logistic map).
- **Not interventional.** The classes are of conditional laws, so "causal"
  here is predictive, as in [THEORY-820](../theory.d/THEORY-820.md)'s Granger sense.

## Note of 2026-11-19: readings for the exchange "Topological protection explained"

Rupe and Crutchfield ([THEORY-2028](../theory.d/THEORY-2028.md)), read: supports the TERM and adds a choice of source and target beside the ε- and υ-machines. The source is the past lightcone at a spacetime point and the target its future lightcone; two past lightcones are equivalent when they give the same distribution over future lightcones. The resulting local causal states are "minimal sufficient statistics for optimal local prediction". They confirm that causal states are not interventional: the states "do not detect direct causal relationships".

No status change.

## Note of 2026-11-22: Shalizi and Moore, read

**Supports the term's target-relativity**, as an early statement of it
([LIT-2996](../literature.d/LIT-2996.md), read in [NOTE-2294](../notes.d/NOTE-2294.md); [THEORY-2205](../theory.d/THEORY-2205.md), which this term now
`draws_on`). Shalizi and Moore use the ε-machine case, the observed
process's own pasts for its own future (§II), and read the causal states
of a chosen observable as its macrostates: "A different set of initial
variables will, generally, lead to a different set of causal states"
(§VI). Their observation function is the term's "declared target", and
the paper's thesis, that macrostates are both subjective (the
observables) and objective (the partition the dynamics then fix), is the
term's relativity stated for thermodynamics. Status unchanged.

## Note of 2026-12-03: the ε-transducer and predictive state representations, read

Barnett and Crutchfield ([THEORY-2433](../theory.d/THEORY-2433.md)) give a third instance of the
term beside the ε-machine and the υ-machine: joint input–output pasts,
grouped by the law of future outputs given every future input, with
minimality and uniqueness proved. The term fits with "target" read as the
family of laws indexed by input futures. Littman, Sutton and Singh
([THEORY-2435](../theory.d/THEORY-2435.md)) give the action-conditional, finite-dimensional
counterpart without a minimality result. A synthesis pasted the same day
rebuilds the construction as a "developmental predictive state"
([CLAIM-1732](../claims.d/CLAIM-1732.md)). It is a state only when its test family is closed under
continuation ([CLAIM-1824](../claims.d/CLAIM-1824.md)). The term is unchanged.
