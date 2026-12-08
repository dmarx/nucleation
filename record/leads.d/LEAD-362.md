---
number: 362
status: Open
formerly:
- LEAD-tmpgxgcj
title: 'Read the two companion papers of the reusable holdout and check the deferred proofs of Thresholdout''s reuse guarantee'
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
<!-- inactive-ok-file: CLAIM-1024 CLAIM-1736 THEORY-2462 THEORY-2463 — Proposed, Rejected or new; entries this filing cites as open -->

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
from arXiv ([NOTE-tmpojvg0](../notes.d/NOTE-tmpojvg0.md) for [LIT-3528](../literature.d/LIT-3528.md), [NOTE-tmpqes1d](../notes.d/NOTE-tmpqes1d.md) for [LIT-3479](../literature.d/LIT-3479.md)),
both now Active. The guarantee [QUESTION-196](../questions.d/QUESTION-196.md) asks about is Theorem 25 of the
NeurIPS paper; its proof holds, and [CLAIM-tmpoc5ie](../claims.d/CLAIM-tmpoc5ie.md) answers the question
yes, with three conditions the record's statement leaves out or misstates
(the budget condition Z_i < B, m fixed in advance, and the bound's second
term). The STOC paper's moment lemma is false as stated, leaving a gap in
the written proof of the SM's Theorem 8 but not touching Thresholdout's
guarantee ([CLAIM-tmprq7ni](../claims.d/CLAIM-tmprq7ni.md)). Arithmetic on the bounds is [CASE-tmp0g74f](../cases.d/CASE-tmp0g74f.md)
(scratch/studies/lead-362/). The expected readings [THEORY-2462](../theory.d/THEORY-2462.md) and
[THEORY-2463](../theory.d/THEORY-2463.md) are confirmed and meet their promote_when; [ARG-tmpbkk2e](../arguments.d/ARG-tmpbkk2e.md)
argues from them to [CLAIM-1736](../claims.d/CLAIM-1736.md). The lead's second part, what [THEORY-318](../theory.d/THEORY-318.md)
implies for [CLAIM-342](../claims.d/CLAIM-342.md), [CLAIM-1024](../claims.d/CLAIM-1024.md), [CLAIM-1183](../claims.d/CLAIM-1183.md) and [CLAIM-1185](../claims.d/CLAIM-1185.md), is
answered in a dated note on each. What remains: Nissim and Stemmer's
approximate-privacy transfer, on which Thresholdout's second branch rests,
is taken as stated and unread; the promotions and [QUESTION-196](../questions.d/QUESTION-196.md)'s status
are the owner's.
