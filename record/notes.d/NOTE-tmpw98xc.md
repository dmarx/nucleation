---
status: Read
paper: LIT-3447
title: 'Recht et al. — Do ImageNet classifiers generalize to ImageNet?'
version: 1
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Read for LEAD-361 from arXiv:1902.10811v2 (12 June 2019, the ICML
    2019 version), text extracted with pdftotext: sections 1–7 in full;
    the appendices (CIFAR-10 and ImageNet methodology, full model tables,
    the probit fits, the follow-up experiments) skimmed for the points the
    main text cites. Page numbers are the PDF's.
date: '2026-12-08'
summary: >-
  Recht, Roelofs, Schmidt and Shankar re-collect CIFAR-10 and ImageNet
  test sets by the original procedures and evaluate a decade of models:
  accuracy drops 3–15 points on CIFAR-10 and 11–14 on ImageNet, but new
  accuracy is a linear function of original accuracy with slope above 1
  (1.69 and 1.11), so there are no diminishing returns and adaptive
  overfitting in its growing form is ruled out; they attribute the drop
  to a distribution gap, and say a constant adaptivity offset is not
  excluded.
---
<!-- inactive-ok-file: CLAIM-1749 CLAIM-1801 THEORY-2420 ARG-tmpm8jzh — Proposed; the claims this reading bears on, its expected reading and what was filed from it -->

# NOTE-tmpw98xc: Recht et al. — Do ImageNet classifiers generalize to ImageNet?

## Contribution

The first reproduction of the test sets of two flagship benchmarks, built
to be as close to the originals as the documentation allows, with a broad
testbed of published models evaluated on old and new sets. It turns
years of reuse into an observable: how the advantage of later models over
earlier ones survives on images no model was tuned on.

## Key insight

Adaptive overfitting from reuse would show as diminishing returns: later,
more tuned models gaining on the old test set but not on the new. A slope
above 1 between old and new accuracy is the opposite, so the drop must
mostly come from the new set being harder, not from tuning.

## Assumptions

- **Decomposition (Section 2).** L_S − L_S′ = (L_S − L_D) + (L_D − L_D′) +
  (L_D′ − L_S′): adaptivity gap, distribution gap, generalization gap. The
  last is sampling error, under about ±1% at 95% for 10,000 images.
- **Identification (Section 2.1).** "For a single model f̂, it is unclear
  how to disentangle the adaptivity and distribution gaps"; across models,
  "a natural assumption is that later models have experienced more
  adaptive overfitting", so adaptivity would show as a gap growing with
  original accuracy.
- **Not i.i.d.** The new sets are re-collected, not held-out splits of the
  originals, which "introduces the difficulty of disentangling the
  adaptivity gap from the distribution gap" (p. 5).

## Key results

- **Drops.** "We evaluate a broad range of models and find accuracy drops
  of 3% – 15% on CIFAR-10 and 11% – 14% on ImageNet" (abstract, p. 1). On
  ImageNet the loss "amounts to approximately five years of progress"
  (p. 1).
- **Order kept.** "The relative order of models is almost exactly
  preserved on our new test sets" (p. 1); Table 1 shows rank changes of at
  most three places among the listed models.
- **Linear fits.** acc_new = 1.69·acc_orig − 72.7% on CIFAR-10 and
  1.11·acc_orig − 20.2% on ImageNet, 95% bootstrap intervals for the
  slopes [1.63, 1.76] and [1.07, 1.19] (p. 8).
- **Sampling matters.** Three ImageNet test sets drawn from the same
  Flickr pool by MTurk selection frequency move average top-1 accuracy by
  −11.8, −3.2 and +2.1 points (Table 2); "the variation in accuracy caused
  by the three sampling strategies is larger than the variation in
  accuracy among all post-AlexNet models we tested" (p. 10).
- **Adaptivity, Section 5.1.** "While our experiments rule out the most
  dangerous form of adaptive overfitting, we remark that they do not
  exclude all variants. For instance, it could be that any test set
  adaptivity leads to a roughly constant drop in accuracy" (p. 11);
  testing it "likely requires a new test set that is truly i.i.d.".
- **Why no overfitting.** Two candidate mechanisms, the Ladder (limited
  interaction with the test set) and a limited model class; "Our
  experiments offer little evidence for favoring one explanation over the
  other" (p. 11).
- **Distribution gap, Section 5.2.** "The lack of diminishing returns in
  our experiments points towards the distribution gap as the primary
  reason for the accuracy drops" (p. 12).

## Claims

| id | claim | strength | support |
|---|---|---|---|
| C1 | Models lose 3–15 (CIFAR-10) and 11–14 (ImageNet) points on re-collected test sets | strong | Table 1, Fig. 1 |
| C2 | Gains on the original sets carry over at slope above 1 | strong | linear fits with bootstrap intervals, p. 8 |
| C3 | Growing adaptive overfitting did not occur on these benchmarks | strong | C2 |
| C4 | The drop is mainly a distribution gap | moderate | C2 plus the sampling-strategy experiment; a constant adaptivity offset is not excluded |

## Concepts

- **Adaptivity gap** — L_S − L_D, how much tuning a model on the test set
  makes the test error understate the population error.
- **Distribution gap** — L_D − L_D′, the systematic effect of the new
  set's distribution.
- **Diminishing returns** — the signature of adaptive overfitting across
  successive models: old-set gains not matched on the new set.

## Computation

From Table 1 and the published fits (scratch/studies/lead-361/,
[CASE-tmp5in95](../cases.d/CASE-tmp5in95.md)). The gap
original minus new is nearly flat across the eight ImageNet rows of
Table 1 (slope −0.007; about 11–12 points from Fisher vectors at 35% to
PNASNet at 83%), and the full-testbed fit implies a gap falling from 13.6
points at 60% to 10.3 at 90%. On CIFAR-10 it falls steeply (slope −0.73
on Table 1's rows). So on ImageNet the drop is close to the constant
offset the authors say they cannot attribute: a uniform adaptivity
penalty and a uniform distribution gap would look the same.

## Connections

Roelofs and colleagues ([LIT-3494](../literature.d/LIT-3494.md)), the same group, extend the test to 120
Kaggle competitions where the private split is i.i.d., removing the
distribution gap as a confounder, as they say this study could not. Blum
and Hardt's Ladder and Dwork and colleagues' adaptive data analysis are
the theory it appeals to.

## Bearing on the record

- **The lead's question.** It separates capability gains from adaptive
  overfitting in one respect and leaves another open. Across a decade of
  models, gains on the reused test set transfer fully to a fresh one, so
  the growth of the leaderboard was capability, not a growing adaptivity
  gap; the evidence is the slope above 1 of fresh on reused accuracy. A
  constant adaptivity penalty cannot be told from the distribution gap,
  because the fresh sets are re-collected rather than i.i.d.; on ImageNet
  the gap is in fact close to constant. The support judgement is
  [ARG-tmpm8jzh](../arguments.d/ARG-tmpm8jzh.md).
- **[THEORY-2420](../theory.d/THEORY-2420.md).** Its expected reading is confirmed on every clause;
  precisions are given in the dated note there.
- **[CLAIM-1749](../claims.d/CLAIM-1749.md).** A negative control, as the lead says: the most heavily
  reused image benchmarks show no exposure-driven depreciation of the
  certified ordering. Exposure models must predict this.
- **[CLAIM-1801](../claims.d/CLAIM-1801.md).** It is the fresh evaluation the claim says is needed, and
  shows what a re-collected set can and cannot anchor: the growth of a
  depreciation term, yes; its level, no.

## Limitations

Two benchmarks, one task, mostly one model family (convolutional networks);
models evaluated as published, so the study observes the end of the reuse
process, not its course; the distribution gap is inferred, not
characterized. The authors' own: the constant-offset form of adaptivity
is not excluded; the cause of the drop beyond annotation details is
unknown.

## Open questions

What fills the ImageNet gap: a truly i.i.d. hidden split, which neither
benchmark had, would measure the constant adaptivity term directly.
