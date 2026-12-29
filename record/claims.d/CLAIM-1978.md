---
number: 1978
status: Proposed
formerly:
- CLAIM-tmp6fddv
status_note: >-
  Novelty unchecked against Cherapanamjeri et al. (COLT 2025, "The Space
  Complexity of Learning-Unlearning Algorithms"), which A10 of the same
  exchange reports establishes a related separation for one-dimensional
  thresholds; the derivation and the count are checked, the paper is not
  yet read.
title: 'Exact threshold inference under at most r named deletions needs the r+1 largest observations and no fewer: n+1 states with insertions alone, all 2^n with deletion unbounded'
short_label: "Thresholds need top r+1"
statement: >-
  For records that are sets of positive observations of a threshold rule
  1[x ≤ θ] on an n-point ordered domain, queries asking of each point
  whether it is inferred positive, and corrections that insert or delete a
  named observation, exact answers after every sequence of corrections with
  at most r deletions are possible from a condensed state exactly when the
  state determines the r+1 largest observations, so the least number of
  states is N(n, r) = Σ_{j ≤ min(r+1, n)} C(n, j); with insertions alone it
  is n+1, the maximum, and with deletions unbounded it is 2^n, the raw
  record, so no condensation saves anything; and for r < n−1 the
  indistinguishability at budget r is not preserved by a deletion, so a
  safe condensed state must carry the budget that remains
version: 1
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the derivation: two records with the same r+1 largest
  observations that some sequence of insertions and at most r deletions,
  followed by a query, tells apart; or two records with different r+1
  largest observations that no such sequence tells apart; or a count of
  the classes of that indistinguishability, for some n and r, other than
  N(n, r). Not defeated by prior art: that would bear on its novelty, not
  its truth.
tags:
- mathematics
- learning-theory
- databases
- novelty-unchecked
date: '2026-12-09'
line:
- records-of-inquiry
- formal-apparatus
rests_on:
- CLAIM-1427
bears_on:
- QUESTION-105
summary: >-
  A7 §2 of the exchange "Paper Neighborhood Overview" (ChatGPT,
  2026-12-09) gave the hierarchy ("At most \(r\) deletions | \(r+1\)
  largest observations") as sufficient, and the two ends, 2^n states under
  arbitrary deletion and n+1 under insertion; A8 §9 gave the count N(n, r)
  with a lower-bound sketch; A10 named Cherapanamjeri et al. (COLT 2025) as
  close prior art. The run below checks all of it for n ≤ 7. The
  assistant adds that the budget-r indistinguishability is not a
  congruence, so this case lies outside [CLAIM-1427](CLAIM-1427.md)'s frame of all
  correction sequences, and states the invariant a budgeted state keeps.
  [CASE-497](../cases.d/CASE-497.md) is its n = 3 seed. The wording of the hierarchy and the
  count is A's (ChatGPT, at A7 and A8 of the exchange "Paper Neighborhood
  Overview"); the non-congruence and the invariant are the assistant's
  (Claude, in this session).
---

<!-- pattern-ok-file: retired-citations CLAIM-2002 — Proposed; filed by the lead's run of 2026-12-11 -->

# CLAIM-1978: Exact threshold inference under at most r named deletions needs the r+1 largest observations and no fewer: n+1 states with insertions alone, all 2^n with deletion unbounded

## The claim

The setting is A7 §2's: "Suppose the observations come from a finite
ordered domain, arrive through insertions, and we want to preserve exactly
the positive inference region after at most \(r\) individually specified
deletions." A record is a set S of positive observations among n points;
the query at x asks whether x ≤ max S; a correction inserts or deletes a
named point.

**Sufficiency** (A7 §2's table, made exact). Keep the r+1 largest
observations, and the number d of deletions still allowed. The invariant
is that the kept set contains the d+1 largest observations of the current
record. A deletion of a kept point lowers d by one and the invariant holds,
since every unkept point is smaller than every kept one; a deletion of an
unkept point also lowers d, and the kept set still contains the d+1 largest;
an insertion of y keeps the invariant if y is added and the smallest point
dropped when the kept set exceeds d+1. The answer at x is x ≤ max of the
kept set, which is the current record's maximum while d ≥ 0.

**Necessity** (A8 §9's sketch). Two records with different r+1 largest
observations differ, among their r+1 largest, at a largest point x on which
they differ; the points above x are common and fewer than r+1, so at most
r deletions remove them, and then the query at x answers yes for one record
and no for the other. A8 §9: "Select the largest observation on which they
differ and delete all common observations above it. At most \(r\)
deletions suffice to expose a difference in their inferable positive
regions." By [CLAIM-1427](CLAIM-1427.md), a condensation is safe only if it never merges
records some admissible sequence and query tell apart; so the states are
at least the sets of at most r+1 points, N(n, r) = Σ_{j ≤ min(r+1, n)}
C(n, j), and A8's fixed-width memory M*(n, r) = ⌈log₂ N(n, r)⌉ bits.

**The ends.** Insertions alone (no deletion allowed) need the maximum
only: n+1 states, "using only \(\lceil\log_2(n+1)\rceil\) bits including
the empty-record state" (A7 §2). Deletions unbounded need every subset:
"For any two distinct records \(S,T\), choose an observation \(x\) in their
symmetric difference. Delete every other possible observation. The
remaining records are now distinguishable by the query at \(x\)" (A7 §2),
so 2^n states, n bits. That bound is the size of the raw record: under
unbounded deletion no condensation of this family saves anything.

**The gap: a budget is not a correction family.** [CLAIM-1427](CLAIM-1427.md) and
[THEORY-884](../theory.d/THEORY-884.md) quantify over every finite sequence of declared corrections, and
the least safe condensation is a quotient by an indistinguishability that
every correction preserves. "At most r deletions" is not such a family. The
budget-r indistinguishability is not preserved by a deletion when
r < n−1 (the run checks it): two records alike in their r+1 largest
observations, after one deletion, need only agree in their r largest, and
can differ in the (r+1)-th. So the result is not an instance of [CLAIM-1427](CLAIM-1427.md)
as stated. It rests on [CLAIM-1427](CLAIM-1427.md)'s "only if" half, applied to the
sequences the budget admits, and its sufficiency needs a state that
carries the remaining budget d, as the invariant above does: the condensed
form at budget r moves to the form at budget r−1, not to itself.

## The run

Script `budget.py` (python3 -I, standard library, in the filing session's
scratchpad, s2chk/budget.py). For n = 1 to 7 it enumerates every record
(all subsets), computes the coarsest indistinguishability by partition
refinement for insertions only, deletions only, both, and each budget
r = 0 to n−1 with insertions free (level r refined from level r−1 after
each deletion, then closed under insertions), and compares the class count
with N(n, r), the classes with the sets of r+1 largest points, and checks
whether each level is preserved by every deletion.

| n | insertions only | deletions unbounded | budget r = 0, 1, 2, … , n−1 |
|---|---|---|---|
| 3 | 4 | 8 | 4, 7, 8 |
| 4 | 5 | 16 | 5, 11, 15, 16 |
| 5 | 6 | 32 | 6, 16, 26, 31, 32 |
| 6 | 7 | 64 | 7, 22, 42, 57, 63, 64 |
| 7 | 8 | 128 | 8, 29, 64, 99, 120, 127, 128 |

Insertions with unbounded deletions also gave 2^n. Every budget count
equalled N(n, r); at every n and r the classes were exactly the sets of
r+1 largest points; and every level with r < n−1 failed to be preserved by
some deletion, while r = n−1 (the whole record) was preserved. Each check
could have come out otherwise: the congruence check did, on 21 of the 28
pairs (n, r).

## What it does not say

- Nothing beyond the threshold class, exact answers, deterministic states
  and these queries. With fewer queries the classes coarsen; with a
  tolerance the count changes. The general question is [QUESTION-105](../questions.d/QUESTION-105.md)'s.
- Not a claim about Hopkins et al.: A7 §2, "This is a candidate
  demonstration for the record, not a theorem claimed by Hopkins et al."
- Not new for one-dimensional thresholds, possibly. A10: Cherapanamjeri
  et al. show that "Two retained data points suffice to represent the
  entire version space" while "Centralized learning–unlearning can
  nevertheless require memory linear in the original dataset size", and
  "I would investigate their results before treating our construction as a
  potentially novel contribution." The objectives differ (their version
  space under unlearning, here exact positive inference under a deletion
  budget); the comparison waits on reading the paper.
- Counts states, not the work of updating them, nor the peak memory of an
  update ([CLAIM-571](CLAIM-571.md)'s question for transitions).

## Note of 2026-12-11: Hopkins, Kane, Lovett and Moshkovitz, read

Background, no relation. Hopkins, Kane, Lovett and Moshkovitz (COLT
2021, [LIT-4007](../literature.d/LIT-4007.md), read in [NOTE-2561](../notes.d/NOTE-2561.md)) consider insertions only; no
deletion or withdrawn answer appears anywhere in the model. Their
rectangle scheme keeps the extreme point in each coordinate direction,
the d-dimensional form of this claim's insertion-only end. [CLAIM-2002](CLAIM-2002.md)
shows that end holds for every label-only class with a lossless scheme
(the compressed set keeps the version space), and fails by definition
alone when the queries include comparisons. The paper offers nothing on
budgets of deletion, so this claim's hierarchy is untouched; its novelty
still waits on Cherapanamjeri et al.
