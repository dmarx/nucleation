---
number: 362
status: Done
formerly:
- LEAD-tmpgxgcj
title: 'Read the two companion papers of the reusable holdout and check the deferred proofs of Thresholdout''s reuse guarantee'
short_label: "Check reusable holdout"
version: 2
history:
- version: 2
  date: '2026-12-09'
  note: >-
    Done at the owner's word of 2026-12-09 ("mark LEAD-362 done"): both
    companion papers and the transfer theorem they rely on are read and checked.
stage: idea
delegation: agent
urgency: high
method:
- reading
- formal
tags:
- mathematical-statistics
- learning-theory
date: '2026-12-04'
line:
- gamed-evaluators
advances:
- QUESTION-196
- CLAIM-1736
summary: >-
  A's, from the turn on the reusable holdout of the four turns of A the
  owner pasted on 2026-12-04 with the request to file works for the
  factorization's components. The wording is A's; adopting it is the
  owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1024, CLAIM-1736 — Proposed, Rejected or new; entries this filing cites as open -->
<!-- pattern-ok-file: retired-citations CLAIM-2001, THEORY-2654 — Proposed; the reading and the claim filed by the lead's run of 2026-12-09 -->

# LEAD-362: Read the two companion papers of the reusable holdout and check the deferred proofs of Thresholdout's reuse guarantee

[NOTE-848](../notes.d/NOTE-848.md) read the supplementary material of [LIT-964](../literature.d/LIT-964.md), not its main text, and
found the stronger guarantee's proofs deferred to two companion papers,
now registered: [LIT-3528](../literature.d/LIT-3528.md) and [LIT-3479](../literature.d/LIT-3479.md), with expected readings
[THEORY-2463](../theory.d/THEORY-2463.md) and [THEORY-2462](../theory.d/THEORY-2462.md). Read both and check the guarantee
[QUESTION-196](../questions.d/QUESTION-196.md) states, n = O(ln(m/β)/τ² · min{B, √(B ln(m/β))/τ}). Then ask
what [THEORY-318](../theory.d/THEORY-318.md) implies for [CLAIM-342](../claims.d/CLAIM-342.md), [CLAIM-1024](../claims.d/CLAIM-1024.md), [CLAIM-1183](../claims.d/CLAIM-1183.md) and
[CLAIM-1185](../claims.d/CLAIM-1185.md), which [CLAIM-1736](../claims.d/CLAIM-1736.md) names.

The wording is A's; adopting it is the owner's call.

## Note of 2026-12-08: Dwork et al. (2015), the STOC and NeurIPS companion papers, read

Run on 2026-12-08 on branch claude/lead-362-readings. Both works read
from arXiv ([NOTE-2512](../notes.d/NOTE-2512.md) for [LIT-3528](../literature.d/LIT-3528.md), [NOTE-2519](../notes.d/NOTE-2519.md) for [LIT-3479](../literature.d/LIT-3479.md)),
both now Active. The guarantee [QUESTION-196](../questions.d/QUESTION-196.md) asks about is Theorem 25 of the
NeurIPS paper; its proof holds, and [CLAIM-1968](../claims.d/CLAIM-1968.md) answers the question
yes, with three conditions the record's statement leaves out or misstates
(the budget condition Z_i < B, m fixed in advance, and the bound's second
term). The STOC paper's moment lemma is false as stated, leaving a gap in
the written proof of the SM's Theorem 8 but not touching Thresholdout's
guarantee ([CLAIM-1970](../claims.d/CLAIM-1970.md)). Arithmetic on the bounds is [CASE-474](../cases.d/CASE-474.md)
(scratch/studies/lead-362/). The expected readings [THEORY-2462](../theory.d/THEORY-2462.md) and
[THEORY-2463](../theory.d/THEORY-2463.md) are confirmed and meet their promote_when; [ARG-297](../arguments.d/ARG-297.md)
argues from them to [CLAIM-1736](../claims.d/CLAIM-1736.md). The lead's second part, what [THEORY-318](../theory.d/THEORY-318.md)
implies for [CLAIM-342](../claims.d/CLAIM-342.md), [CLAIM-1024](../claims.d/CLAIM-1024.md), [CLAIM-1183](../claims.d/CLAIM-1183.md) and [CLAIM-1185](../claims.d/CLAIM-1185.md), is
answered in a dated note on each. What remains: Nissim and Stemmer's
approximate-privacy transfer, on which Thresholdout's second branch rests,
is taken as stated and unread; the promotions and [QUESTION-196](../questions.d/QUESTION-196.md)'s status
are the owner's.

## Note of 2026-12-09: Nissim and Stemmer (2015), read

Run on 2026-12-09 on branch claude/lead-362-transfer-theorem. The item
the note of 2026-12-08 left, Nissim and Stemmer's approximate-privacy
transfer, is read from arXiv:1504.05800v1 ([NOTE-2556](../notes.d/NOTE-2556.md)); [LIT-3838](../literature.d/LIT-3838.md) is
Active, its account [THEORY-2654](../theory.d/THEORY-2654.md), and the withdrawn paper's merged
successor is registered Deferred as [LIT-4171](../literature.d/LIT-4171.md). Verdict
([CLAIM-2001](../claims.d/CLAIM-2001.md)): the theorem holds as Thresholdout uses it. Theorem 8
of the NeurIPS paper has its constants; its proof was checked step by
step and carries over from predicates to functions into [0, 1]; Lemma
24's ε and δ give exactly τ and β. The one defect is Lemma 24's explicit
n1: its side condition is unstated and its constant 80 short, which
inside Theorem 25 matters only for budgets of 10⁵ or more, by at most
8.5%; 87 covers it ([CASE-501](../cases.d/CASE-501.md), scratch/studies/lead-362/transfer.py).
Remark 3.2 of the paper misprints its δ; Thresholdout does not use it.
Left unchecked: the paper's many-query results (Lemma 3.6, Lemma 5.1,
Corollary 5.2), which Thresholdout does not use. What remains of the
lead: the promotions and [QUESTION-196](../questions.d/QUESTION-196.md)'s status, the owner's.

## Note of 2026-12-09: done

Marked Done at the owner's word of 2026-12-09, after the transfer theorem was read and checked. Nothing remains in the lead. Promotions and [QUESTION-196](../questions.d/QUESTION-196.md)'s status are the owner's.
