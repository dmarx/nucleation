---
status: Read
paper: 'LIT-tmpsudlo'
title: 'Russell and Wefald — a computation is worth its effect on the action eventually taken, including through the computations it enables, and the tractable theory drops that'
version: 1
history:
- version: 1
  date: '2026-12-04'
  note: >-
    Read by a delegated reader from
    https://people.eecs.berkeley.edu/~russell/papers/aij-principles.ps,
    linked as "Principles of Metareasoning. Artificial Intelligence 49,
    1991" from
    https://people.eecs.berkeley.edu/~russell/publications.html, fetched
    2026-12-04 with no obstacle: a 33-page PostScript reformat of 1994,
    converted with ghostscript; §§1–8 and footnotes read in full,
    references skimmed. Pages are the manuscript's. The Elsevier copy is
    closed (OpenAlex: oa_status closed) and was not fetched; the KR-89
    version is not posted. The filer rechecked the quotations below
    against the extracted text.
date: '2026-12-04'
summary: >-
  Defines the net value of a computation as the gain in utility of the
  action eventually taken over the current default, net of time cost,
  valuing partial computations through their completions; approximates it
  with meta-greedy and single-step assumptions that undervalue enabling
  computations; derives closed forms under subtree independence (DTA*,
  MGSS*, which beats alpha-beta at Othello); defers learning and
  compilation to utility over lifetimes.
---
<!-- inactive-ok-file: CLAIM-756 CASE-295 THEORY-359 CLAIM-1404 CLAIM-1576 — Proposed, Deferred, Unfetched or new; entries this reading bears on, cited as open -->

# NOTE-tmpqiqzf: Russell and Wefald — a computation is worth its effect on the action eventually taken, including through the computations it enables, and the tractable theory drops that

## Contribution

A decision-theoretic theory of which computation to do next, as an
extension of information value theory. It names the meta-greedy and
single-step approximations and says when each is exact. It derives cheap
formulas for game-tree search.

## Key results

- **First principle (§3.1, p. 7).** "Computations are to be treated as
  actions, and are therefore to be selected among on the basis of their
  expected utilities."
- **Confidence (fn. 4, p. 7).** "there can be no utility to computations
  whose sole possible outcome is to increase confidence."
- **Partial computations (§4.1, eq. 4).** The value of an internal state is
  the expected utility of the action the agent will ultimately take, summed
  over the ways deliberation might continue. So the definition is
  non-myopic.
- **Myopia (§5.3, p. 17).** "it is difficult to estimate the value that
  computations provide by making further computations possible or more
  valuable". Hence the meta-greedy and single-step assumptions. The
  single-step assumption "can cause underestimation of the value of some
  computations".
- **Credit (§5.4, p. 19).** A computation S1 that changes no choice gains
  zero, yet a later S2 flips the choice; some of the benefit should go to
  S1, "since it made it possible for S2 to have its effect". The general
  problem is called unsolved.
- **Meta-greedy barrier (§6.2, p. 27).** The search reaches a point where no
  single expansion can change the move, and so it stops.
- **Lifetimes (§7, p. 27).** For learning and compilation, "Hence to include
  them in the framework we need to consider utility over lifetimes".
- **Results (Table 1).** MGSS* wins 24.5 of 32 Othello games against
  alpha-beta while searching far fewer nodes.

## Assumptions

A fixed utility function. Episodic decisions. A default best action.
Deterministic computations treated as stochastic experiments, which the
paper admits gives only a heuristic justification. Time cost does not depend
on the action.

## Concepts

Value of computation; complete and partial computation; default action;
meta-greedy and single-step assumptions; meta-greedy barrier; subtree
independence; bounded optimality.

## Bearing on the record

- **[CLAIM-756](../claims.d/CLAIM-756.md) (structural analogue).** The S1/S2 example is a step worth
  nothing alone whose value appears through a later one. The meta-greedy
  barrier is myopic valuation stopping too early. The setting is one
  episode, not the cost of later acquisitions, and no ranking reversal is
  shown. [CASE-295](../cases.d/CASE-295.md) is its two-step twin.
- **[CLAIM-572](../claims.d/CLAIM-572.md) (supports by analogy).** The meta-greedy barrier and the
  single-step underestimate are myopic stopping halting when a sequence
  would pay. There are no nested probes.
- **[CLAIM-1575](../claims.d/CLAIM-1575.md) (contrast).** The decision problem and utility are fixed, so
  what is valued never moves with the computation. The deferred utility over
  lifetimes is where present and future valuation would come apart.
- **[CLAIM-1580](../claims.d/CLAIM-1580.md), [QUESTION-558](../questions.d/QUESTION-558.md) (background).** The agent's model of its own
  future computations enters the value of computation. That is a
  self-model thesis, though within one decision.
- **Neighbours found on recheck.** [LIT-1071](../literature.d/LIT-1071.md) and [THEORY-359](../theory.d/THEORY-359.md) (resource-rational
  analysis), [CLAIM-1404](../claims.d/CLAIM-1404.md), [CLAIM-303](../claims.d/CLAIM-303.md) (filing pays only when reuse covers its
  cost: the record's lemma case), [CLAIM-1576](../claims.d/CLAIM-1576.md).

## Limitations

- Partial-computation value is defined but operationally unsolved. The
  adaptive fix is circular, as the paper concedes.
- Valuing learning across episodes is said to pose no theoretical
  difficulty, but it is not shown.
- Evidence is game tournaments and puzzles.
- Goal-changing computations are excluded.
