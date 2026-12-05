---
status: Open
title: 'At self-play checkpoints, clone the whole learner, train branches under different curricula for equal budgets, return all of them to ordinary self-play, and compare their later trajectories with predictions made beforehand'
version: 2
history:
- version: 2
  date: '2026-12-05'
  note: >-
    Flagged in the sweep of the Open leads of 2026-12-05
    (ADR-tmp9ies6): novelty-unchecked, since nothing the record
    holds says what others have done on it. No other change.
stage: idea
delegation: human
urgency: medium
method:
- empirical
tags:
- learning-theory
- game-theory
- novelty-unchecked
date: '2026-12-04'
line:
- learning-and-inquiry
advances:
- CLAIM-tmpfa1gr
- CLAIM-tmpo267m
- CLAIM-1580
- CLAIM-756
summary: >-
  A's counterfactual self-play, from §§5, 9 and 10 of the turn on self-
  play of the exchange on developmental prediction the owner pasted on
  2026-12-04, "the experiment I would most like to run". It asks whether a
  developmental intervention changes what becomes learnable later, even
  after it is withdrawn. The wording is A's; adopting it is the owner's
  call.
---
<!-- inactive-ok-file: CLAIM-1013 CLAIM-758 TERM-tmpfw7re THEORY-tmpe9l1c THEORY-tmprreo5 — Proposed, Rejected or new; entries this filing cites as open -->

# LEAD-tmpbawi9: At self-play checkpoints, clone the whole learner, train branches under different curricula for equal budgets, return all of them to ordinary self-play, and compare their later trajectories with predictions made beforehand

## Design

At regular checkpoints the complete learner is cloned, with its optimizer
and replay buffer. Each branch gets a different curriculum for an equal
budget:

| Branch | Experience selection |
|---|---|
| A | Ordinary self-play |
| B | Historical opponents |
| C | Stronger opponents |
| D | Targeted strategic positions |
| E | Positions selected for immediate learning progress |
| F | Positions selected for predicted long-term developmental utility |

Every branch then returns to ordinary self-play, and both immediate
effects and later trajectories are measured. Before the intervention, a
developmental predictor associated with each learner states
μ̂_(t+h)^a, scored against μ_(t+h)^a. A control branch gets the same data
and the same immediate improvement without the intervention's formative
structure, to separate preconditioning from generic extra training.

## Measures beyond Elo

Two systems of equal strength can differ in developmental organization
([CLAIM-758](../claims.d/CLAIM-758.md), [CLAIM-1013](../claims.d/CLAIM-1013.md)). The measures are:

- fixed-position performance;
- concept acquisition cost;
- cross-concept transfer, giving a capability-to-capability transfer
  matrix ([TERM-tmpfw7re](../terms.d/TERM-tmpfw7re.md));
- movement of the state distribution;
- conceptual diversity (the methods of [THEORY-tmprreo5](../theory.d/THEORY-tmprreo5.md) and [THEORY-tmpe9l1c](../theory.d/THEORY-tmpe9l1c.md));
- curriculum prediction error and acquisition regret;
- adaptation to rule variants.

Fixed opponents, a historical opponent population and, in small games,
exploitability guard against strategic cycles, forgetting and shared
blind spots.

## Environments

The environments come in order:

1. small, exactly solvable games;
2. small-board Hex, where [THEORY-342](../theory.d/THEORY-342.md)'s compute scaling is known;
3. mini-chess or chess;
4. procedurally varied games;
5. open-ended multi-agent environments.

## The assistant's note

The comparison after withdrawal can be split by the coverage
decomposition filed in the pull request filing the earlier turns on developmental active learning. A branch can raise later coverage by
moving the distribution toward what it already does well, with no gain in
readiness. The control branch does not exclude that.
