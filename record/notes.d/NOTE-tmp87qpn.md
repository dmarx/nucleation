---
status: Read
paper: LIT-3494
title: 'Roelofs et al. — A meta-analysis of overfitting in machine learning'
version: 1
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Read for LEAD-361 from the NeurIPS 2019 proceedings PDF
    (papers.nips.cc), text extracted with pdftotext: the whole main
    paper, nine pages and references. The supplementary appendices
    (selection criteria, per-competition plots, the p-value computation)
    are not in that PDF and were not read. The proceedings page lists the
    authors as Roelofs, Shankar, Recht, Fridovich-Keil, Hardt, Miller and
    Schmidt; the PDF's header lays them out in another order, with
    Roelofs and Fridovich-Keil marked equal contributors.
date: '2026-12-08'
summary: >-
  Roelofs and colleagues compare public and private leaderboard scores in
  120 Kaggle classification competitions with at least 1,000 submissions.
  In the 34 accuracy competitions, public and private accuracy track the
  diagonal; among top submissions gaps reach about 1%, and at the finest
  level public–private differences exceed what an idealized null predicts
  in most of the four largest competitions, but effect sizes stay small,
  and the five outliers have small or non-i.i.d. test splits.
---
<!-- inactive-ok-file: CLAIM-1711 CLAIM-1749 CLAIM-1801 THEORY-2449 THEORY-tmpqeje5 ARG-tmpm8jzh — Proposed; the claims this reading bears on, its expected reading and what was filed from it -->

# NOTE-tmp87qpn: Roelofs et al. — A meta-analysis of overfitting in machine learning

## Contribution

A large natural experiment on test-set reuse. Kaggle shows contestants a
public leaderboard computed on part of the test set and ranks them at the
end on the rest, which they never saw scored; the two parts are, in most
competitions, an i.i.d. split. The private score is therefore a fresh
evaluation of exactly the model that was adapted to the public one, and
their difference estimates the adaptivity gap with no distribution shift
in between.

## Key insight

When the fresh evaluation is an i.i.d. split of the reused one, adaptive
overfitting can be read off submission by submission; read that way,
thousands of adaptive submissions per competition produced gaps that are
often statistically detectable but practically small.

## Assumptions

- **Proxy.** "We assume that the submitted models may be overfit to
  S_public but not to S_private" (p. 3), so L_private − L_public
  approximates the adaptivity gap L_D − L_S. Contestants hold the
  unlabeled test inputs, so unsupervised overfitting to the private part
  is assumed not widespread (footnote 3).
- **Sample.** Classification competitions with at least 1,000 submissions
  before the deadline, and metrics used by at least ten competitions:
  accuracy (34), AUC (40), MAP@K (17), log loss (15), multiclass log loss
  (14) (Section 4, Fig. 6).
- **Null model (Section 3.3).** A submission's errors on the whole test
  set are split at random into public and private parts; its p-value is
  P(|public − private| ≥ ε). Each submission is treated as having its own
  independent split, which the authors call "highly idealized".

## Key results

- **Headline.** "Our study shows, somewhat surprisingly, little evidence
  of substantial overfitting" (abstract, p. 1); "the overall effect sizes
  of (potential) overfitting are typically small (e.g., less than 1%
  classification accuracy)" (p. 2).
- **All submissions.** In all but one accuracy competition the linear fit
  of private on public accuracy is close to y = x; "it is easier to make
  genuine progress on the data distribution in these competitions than to
  substantially overfit to the test set" (p. 4).
- **Top 10%.** Two of the four largest competitions deviate by about 1%;
  in competition 3788 the public score overestimates the private one,
  at accuracies near 55% (p. 5).
- **Finest level.** Under the null the p-values would be uniform, "However,
  this is only the case for Competition 5275 and the first submissions in
  Competitions 7634 & 7115, and even there only approximately. Most other
  curves show a substantially larger number of small p-values (large gaps
  between public and private accuracy) than expected under the null
  model", the top 10% most of all (p. 6). The authors attribute part of
  this to correlated submissions and to large test sets making small
  deviations significant.
- **Outliers.** Five accuracy competitions in the tail of the mean
  public–private difference, each with a non-i.i.d. split or a private set
  of 100 to 209 examples (or a public set of 90, or 7 subjects); "we do not
  consider these competitions as examples of adaptive overfitting" (p. 7).
- **Test size.** "At least 10,000 examples is a reasonable minimum test
  set size to protect against adaptive overfitting" (p. 7), for accuracy
  competitions.
- **Verdict.** "[W]e view our findings as evidence that overfitting did not
  pose a significant danger in the most popular classification accuracy
  competitions on Kaggle" (p. 8); "In spite of up to 35,000 submissions
  to these competitions, there are no large overfitting effects" (p. 8).
- **Against Recht.** Recht and colleagues "assembled new test sets from
  scratch, which makes it hard to disentangle the effects of adaptive
  overfitting and distribution shifts. In contrast, most of the public /
  private splits in Kaggle competitions are i.i.d., which removes
  distribution shifts as a confounder" (p. 9).

## Claims

| id | claim | strength | support |
|---|---|---|---|
| C1 | Across popular Kaggle accuracy competitions, public and private accuracy agree closely | strong | scatter plots for 34 competitions |
| C2 | Where overfitting is detectable it is small, about 1% or less | moderate | top-10% plots and p-value CDFs for the four largest; the rest in appendices not read |
| C3 | Large gaps come with small or non-i.i.d. test sets | moderate | five outliers, each with a documented pathology |
| C4 | The other metrics behave alike | weak | qualitative, no uncertainty available from aggregate scores |

## Concepts

- **Adaptive overfitting** — "overfitting caused by test set reuse",
  distinguished from performance drops due to distribution shift, which
  the paper sets aside (Section 2.1).
- **Mean accuracy difference** — the average over a competition's
  submissions of public minus private accuracy (eq. 2).

## Computation

From Table 1 (scratch/studies/lead-361/, [CASE-tmp5in95](../cases.d/CASE-tmp5in95.md)). Under the binomial null the
standard deviation of public minus private accuracy is 0.08 to 0.25
points for three of the four largest accuracy competitions and 0.9 for
competition 7634, whose public split has 3,171 examples. The roughly 1%
public overestimate in competition 3788 (59,657 public and 139,199
private examples, accuracy near 55%) is about four null standard
deviations: real, and small. Table 1 prints competition 7115's public size
as "53,0455"; the computation reads it as 530,455.

## Connections

It is the follow-up the authors of [LIT-3447](../literature.d/LIT-3447.md) proposed, by an overlapping
group. Its theory side is Dwork and colleagues' adaptive data analysis,
the Ladder of Blum and Hardt, and model-similarity and multiclass
arguments (Mania et al., Feldman et al.). Kaggle's own "shake-up"
analyses of rank changes are set aside as noisy for this purpose.

## Bearing on the record

- **The lead's question.** It is the cleanest separation of adaptive
  overfitting from capability gain the five works offer, for one access
  regime. Because the private split is i.i.d. with the public one, the
  public–private difference isolates the adaptivity gap, and progress on
  the public board carries to the private one nearly point for point; the
  evidence is per-submission scores from MetaKaggle with a null model for
  sampling error. It shows the separation is possible, and that the
  adaptivity term in these competitions was small but, at large n, not
  zero. The support judgement is [ARG-tmpm8jzh](../arguments.d/ARG-tmpm8jzh.md).
- **[THEORY-2449](../theory.d/THEORY-2449.md).** Its expected reading is confirmed in substance and
  overstated in one clause: public and private scores do not "agree within
  sampling noise in most" competitions; at the finest level most of the
  four examined show more large gaps than the null allows, with small
  effect sizes. See the dated note there and [THEORY-tmpqeje5](../theory.d/THEORY-tmpqeje5.md).
- **[CLAIM-1749](../claims.d/CLAIM-1749.md).** A negative control: up to 35,000 adaptive submissions in
  a competition did not produce a large adaptivity gap, so counting
  evaluations overestimates adaptive dependence, as the claim concedes.
  It also supplies the claim a test bed: MetaKaggle has, per competition,
  the submission counts an exposure measure needs and the private scores
  that measure depreciation.
- **[CLAIM-1711](../claims.d/CLAIM-1711.md).** Its finding that test size governs the gap (the outliers
  are the small splits; 10,000 as a minimum) is the empirical face of the
  claim's bound, in which the certifiable resolution scales with
  √(k/n). A parallel; the paper does not estimate max-information.
- **[CLAIM-1801](../claims.d/CLAIM-1801.md).** It shows that an i.i.d. private split anchors the
  depreciation term directly, which is the fresh evaluation the claim
  needs; Kaggle's short, prize-driven competitions are a particular
  access regime.

## Limitations

The authors' own: classification only; aggregate scores only for metrics
other than accuracy; the null model is idealized; unsupervised overfitting
to the private split not excluded; competition platforms other than
Kaggle untested. Beyond them: competitions last weeks to months, not the
years a field reuses a benchmark, and the analysis cannot see the
information that flows between competitions through shared code.

## Open questions

Whether a field reusing one test set for years, with results propagating
through publications, behaves like a Kaggle competition; and whether
regression competitions show more overfitting.
