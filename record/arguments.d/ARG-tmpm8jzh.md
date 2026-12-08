---
status: Proposed
title: 'The ImageNet re-collection and the Kaggle private splits, as evidence, show that fresh evaluations separate capability gains from adaptive depreciation, fully only when the fresh set is i.i.d. with the reused one'
statement: >-
  Recht and colleagues' re-collected test sets and Roelofs and colleagues'
  private Kaggle splits are fresh evaluations of models adapted to a reused
  one. Both separate the community's capability development from adaptive
  depreciation in part: a slope above 1 of fresh on reused accuracy, or
  private scores tracking public ones, shows that leaderboard gains were
  capability and that no growing adaptivity gap accumulated. Only the
  i.i.d. private split also measures the level of the adaptivity gap; a
  re-collected set leaves a constant adaptivity penalty confounded with
  the distribution gap. So CLAIM-1801's requirement of fresh evaluations
  is supported, with the qualification that the kind of fresh evaluation
  decides how much of the depreciation term it anchors
form: evidence
grounds:
- THEORY-2420
- THEORY-tmpqeje5
- CASE-tmp5in95
concludes:
- CLAIM-1801
tags:
- mathematical-statistics
- philosophy-of-science
date: '2026-12-08'
line:
- gamed-evaluators
- learning-and-inquiry
summary: >-
  A support judgement made in [LEAD-361](../leads.d/LEAD-361.md)'s readings of Recht et al. and
  Roelofs et al. on 2026-12-08 ([NOTE-tmpw98xc](../notes.d/NOTE-tmpw98xc.md), [NOTE-tmp87qpn](../notes.d/NOTE-tmp87qpn.md)), answering
  the lead's question of what each work shows about separating capability
  gains from adaptive overfitting. Proposed: the readings carry the
  separation for two image benchmarks and short Kaggle competitions;
  [CLAIM-1801](../claims.d/CLAIM-1801.md) is about benchmark histories in general, and its third
  process, resolution exhaustion, is not touched. The wording is the
  assistant's (Claude, in this session); adopting it is the owner's call.
---
<!-- inactive-ok-file: THEORY-2420 THEORY-tmpqeje5 CLAIM-1801 — Proposed; the readings argued from and the claim argued to -->

# ARG-tmpm8jzh: The ImageNet re-collection and the Kaggle private splits, as evidence, show that fresh evaluations separate capability gains from adaptive depreciation, fully only when the fresh set is i.i.d. with the reused one

## The inference

Premises: [THEORY-2420](../theory.d/THEORY-2420.md) (Recht and colleagues, read in [NOTE-tmpw98xc](../notes.d/NOTE-tmpw98xc.md)),
[THEORY-tmpqeje5](../theory.d/THEORY-tmpqeje5.md) (Roelofs and colleagues, read in [NOTE-tmp87qpn](../notes.d/NOTE-tmp87qpn.md)), and the
checks of [CASE-tmp5in95](../cases.d/CASE-tmp5in95.md).

- Write the reused-set score as capability plus an adaptivity term. A
  fresh evaluation of the same models removes the adaptivity term and
  adds, if the fresh set differs in distribution, a distribution term.
- **Re-collected sets (CIFAR-10.1, ImageNetV2).** Fresh accuracy is linear
  in reused accuracy with slope 1.69 and 1.11. Had later, more tuned
  models gained by adaptivity, the gap would grow with reused accuracy;
  it does not, so the decade's leaderboard growth was capability. The
  ImageNet gap is near-constant ([CASE-tmp5in95](../cases.d/CASE-tmp5in95.md)), and a constant term is
  either a uniform adaptivity penalty or the distribution gap; the
  authors say so: "it could be that any test set adaptivity leads to a
  roughly constant drop in accuracy" ([NOTE-tmpw98xc](../notes.d/NOTE-tmpw98xc.md)).
- **i.i.d. private splits (Kaggle).** No distribution term, so the
  public–private difference is the adaptivity term itself, measured per
  submission: about a point or less, detectable at large n
  ([CASE-tmp5in95](../cases.d/CASE-tmp5in95.md)), with capability gains on the public board carried to
  the private one.

Conclusion: [CLAIM-1801](../claims.d/CLAIM-1801.md)'s statement that the processes superimposed in a
benchmark history cannot be separated from the trajectory alone and that
independent evaluations are needed to separate them, with the
qualification that a re-collected evaluation anchors the change of the
depreciation term over time but not its level, and an i.i.d. hidden split
anchors both.

## Critical questions

- **Would the evidence be expected if the claim were false?** If the
  trajectory alone sufficed, the fresh evaluations would add nothing; they
  add the decisive fact (no diminishing returns, small public–private
  gaps) that the trajectories could not show, since a rising ImageNet or
  public-board curve looks the same under both readings. If the processes
  could not be separated even with fresh evaluations, the claim's defeater,
  the Kaggle design would fail too; it does not.
- **Does it tell the claim from its rivals?** The rival in the claim's
  `defeated_if`, that histories are capability alone, is not refuted by
  these readings: both find adaptive overfitting small. They support the
  claim's method (separate by fresh evaluation), not that depreciation is
  large. The decomposition into three processes is supported only for
  capability against adaptivity; resolution exhaustion is untouched here.
- **Does the measure measure what it is said to?** For Kaggle, yes under
  the authors' stated assumption that contestants did not overfit the
  private split through the unlabeled test inputs. For the re-collected
  sets, only the slope does; the level is confounded, which is why the
  conclusion is qualified.
- **Scope.** Two image benchmarks dominated by one model family, and
  competitions of weeks or months. A field's years-long reuse of a test
  set, with results passing through papers, is the case [CLAIM-1801](../claims.d/CLAIM-1801.md) is
  about and neither study observes in progress.

The wording is the assistant's (Claude, in this session); adopting it is
the owner's call.
