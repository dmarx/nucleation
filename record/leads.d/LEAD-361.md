---
number: 361
status: Open
formerly:
- LEAD-tmpd9e32
title: 'Reconstruct benchmark histories, starting with ImageNet and Kaggle, to separate capability development, adaptive depreciation and resolution exhaustion, and test whether exposure predicts depreciation better than age'
short_label: "Chart benchmark history"
version: 3
history:
- version: 2
  date: '2026-12-05'
  note: metadata
- version: 3
  date: '2026-12-22'
  note: >-
    metadata; `blocked_on` names the owner's ruling this lead's notes
    leave open (the owner-waits study)
stage: idea
delegation: human
urgency: medium
blocked_on:
- the owner's ruling on replacing CLAIM-1749's ground THEORY-2449 with THEORY-2619 (supersede rather than promote), and on promoting THEORY-2420 (CLAIM-1749, note of 2026-12-08). This blocks only those choices; phases 1–4 are not blocked by it.
method:
- empirical
- historical
tags:
- philosophy-of-science
- mathematical-statistics
- novelty-unchecked
date: '2026-12-04'
line:
- gamed-evaluators
- learning-and-inquiry
advances:
- CLAIM-1749
- CLAIM-1801
- CLAIM-1781
summary: >-
  A's, from the turn on benchmark depreciation of the four turns of A the
  owner pasted on 2026-12-04 with the request to file works for the
  factorization's components. The wording is A's; adopting it is the
  owner's call.
---
<!-- pattern-ok-file: retired-citations ARG-292, ARG-306, CLAIM-1749, THEORY-2449, THEORY-2579, THEORY-2608, THEORY-2619, THEORY-2634 — Proposed, Rejected or new; entries the readings run of 2026-12-08 cites -->

# LEAD-361: Reconstruct benchmark histories, starting with ImageNet and Kaggle, to separate capability development, adaptive depreciation and resolution exhaustion, and test whether exposure predicts depreciation better than age

A's design, in four phases:
1. **Reconstruct.** For each benchmark: release, all reported results (not
   only state-of-the-art ones, since the frontier is an extreme-value
   statistic that rises with the number of attempts), submission and
   publication activity, the evaluation-access regime, sample size,
   resource budgets, fresh re-evaluations, and the inheritance of the
   techniques behind each gain.
2. **Estimate.** Research activity, adaptive dependence (public–private
   divergence and exposure proxies), generalizable improvement (fresh
   test sets), resolution (item discrimination, uncertainty of model
   comparisons), technical inheritance and developmental efficiency; a
   hierarchical state-space model across communities with capability and
   benchmark-specific adaptation as separate latent processes, anchored by
   the fresh evaluations.
3. **Compare.** Calendar-age depreciation, exposure depreciation,
   capability-driven saturation, resource-driven progress, inherited
   organization under matched resources, and developmental acceleration.
4. **Predict held-out histories.** A benchmark's remaining useful life in
   another community, its public–fresh divergence, when its resolution
   fails, and the effect of changing its access regime.

ImageNet (long history, ImageNetV2, cost estimates) and Kaggle (explicit
adaptive interaction and private final sets) come first; GLUE to
SuperGLUE and SQuAD versions serve succession. The registered works
[LIT-3443](../literature.d/LIT-3443.md), [LIT-3521](../literature.d/LIT-3521.md) and [LIT-3453](../literature.d/LIT-3453.md) supply data and rivals;
[LIT-3447](../literature.d/LIT-3447.md) and [LIT-3494](../literature.d/LIT-3494.md) are the negative controls. The
Anthology of the SOTA could supply the record of technical inheritance.

The wording is A's; adopting it is the owner's call.

## Note of 2026-12-08: the reading part, done

The five works the lead names were read on branch
claude/lead-361-readings ([NOTE-2495](../notes.d/NOTE-2495.md), [NOTE-2521](../notes.d/NOTE-2521.md), [NOTE-2503](../notes.d/NOTE-2503.md),
[NOTE-2532](../notes.d/NOTE-2532.md), [NOTE-2482](../notes.d/NOTE-2482.md)); all five LITs are Active. The lead's
question for each, what it shows about separating capability gains from
adaptive overfitting to the benchmark, and with what evidence:

- **Ott and colleagues ([LIT-3443](../literature.d/LIT-3443.md)).** Nothing on the separation: they name
  three causes of a plateau and separate none; no fresh evaluation enters.
  A reconstruction source: released SOTA series and lifecycles for 3,765
  benchmarks, about a third of published SOTA results, SOTA values only
  ([THEORY-2579](../theory.d/THEORY-2579.md)).
- **Martínez-Plumed and colleagues ([LIT-3521](../literature.d/LIT-3521.md)).** Nothing on the
  separation; every result is taken at face value. A source for the
  activity counts and research groups phase 1 asks for, all entries not
  only SOTA, for 25 benchmarks including ImageNet ([THEORY-2608](../theory.d/THEORY-2608.md)).
- **Akhtar and colleagues ([LIT-3453](../literature.d/LIT-3453.md)).** Nothing on the separation: its
  index measures score compression among top models, lost resolution
  whatever its cause, from one snapshot per benchmark; the age effect is
  not significant alone, and the index's test-size effect is partly built
  in ([CASE-475](../cases.d/CASE-475.md)). Not a rival test of [CLAIM-1749](../claims.d/CLAIM-1749.md) ([ARG-292](../arguments.d/ARG-292.md),
  Rejected); an operationalization of resolution exhaustion
  ([THEORY-2634](../theory.d/THEORY-2634.md)).
- **Recht and colleagues ([LIT-3447](../literature.d/LIT-3447.md)).** Separates in part: fresh accuracy
  is linear in reused accuracy with slope above 1, so the decade's
  ImageNet and CIFAR-10 gains were capability, with no growing adaptivity
  gap. A constant adaptivity penalty stays confounded with the
  distribution gap, and on ImageNet the gap is nearly constant
  ([THEORY-2420](../theory.d/THEORY-2420.md) confirmed; [CASE-475](../cases.d/CASE-475.md)).
- **Roelofs and colleagues ([LIT-3494](../literature.d/LIT-3494.md)).** Separates cleanly for one access
  regime: the i.i.d. private split measures the adaptivity gap per
  submission, about a point or less, detectable at large n
  ([THEORY-2619](../theory.d/THEORY-2619.md); [THEORY-2449](../theory.d/THEORY-2449.md) overstates it).

Across them ([ARG-306](../arguments.d/ARG-306.md)): a re-collected test set anchors the growth of
the depreciation term, an i.i.d. hidden split its level. For phase 1,
MetaKaggle offers per competition both exposure (submission counts by
time) and depreciation (private minus public), the first place the
exposure-against-age comparison can be run. What remains: phases 1–4
themselves, and the owner's choices on [THEORY-2420](../theory.d/THEORY-2420.md) (promote_when met) and
[THEORY-2449](../theory.d/THEORY-2449.md) (supersede by [THEORY-2619](../theory.d/THEORY-2619.md) rather than promote).
