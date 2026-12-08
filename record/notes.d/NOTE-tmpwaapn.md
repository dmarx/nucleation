---
status: Read
paper: LIT-3100
title: 'Are Human Judgments of Real and Fake Faces Quantum-like Contextual?'
version: 1
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Read in full for LEAD-182 on 2026-12-08, from the PMC Open Access
    copy in the pmc-oa-opendata bucket
    (pmc-oa-opendata.s3.amazonaws.com/PMC12386047.1/PMC12386047.1.xml,
    JATS XML, CC BY, is_pmc_openaccess true), a documented machine
    interface ADR-101 admits and one the run of 2026-11-22 had not tried.
    Every section, the tables and the reference titles. The XML gives
    sections, not page numbers, so quotes cite sections. They were checked
    against that text by the filer. Table 5 was recomputed under the
    cyclic-system criterion and checked a second way by a linear programme
    (scratch/studies/lead-182/recheck_readings.py, 9 tests): no coin is
    contextual. The data repository the paper names was not fetched.
date: '2026-12-08'
summary: >-
  Two hundred Prolific participants, 50 a context, judge which of two
  faces, one real and one AI-generated, is fake; twenty four-face sets are
  each treated as a four-context cyclic system, and nine are reported
  contextual by CbD. Recomputed, none is: a forced one-of-two choice makes
  every pair perfectly anticorrelated, and a four-cycle of
  anticorrelations has an even sign pattern, so it cannot be contextual
  whatever the signalling. The paper's criterion takes s_odd as 3 where
  it is 2.
---
<!-- inactive-ok-file: CASE-329 — Proposed; the design this reading bears on -->

# NOTE-tmpwaapn: Are Human Judgments of Real and Fake Faces Quantum-like Contextual?

## Contribution

It applies Contextuality-by-Default to a perceptual judgement with a
topical stimulus, real against AI-generated faces, in a between-subjects
cyclic design, and reports nine of twenty systems contextual. The result,
read here, does not stand: the design cannot produce contextuality, and
the reported verdicts come from a misstated criterion.

## Key insight

The paper's own: a pair of faces, one of which must be called fake, is
like a "generalized coin" whose facets are faces, and contextuality there
would mean the judgement "cannot be reduced to a causal explanation based
on the traits of the image itself or of the one with which it is paired"
(§1). The reading's: the forced choice fixes every within-context
correlation at −1, and with four contexts the product of the signs is
+1, so a global assignment (alternate "fake" and "real" round the cycle)
always exists.

## Assumptions

- Between subjects across contexts: each participant sees one of four
  contexts, C0 = {F0, R1}, C1 = {R1, F2}, C2 = {F2, R3}, C3 = {R3, F0},
  for each of twenty face sets, so each participant answers twenty pairs,
  one from each set (§3.1).
- Exactly one face of a pair is judged fake (§3.3), so in every context
  p(⊤,⊤) = p(⊥,⊥) = 0 (Tables 1-4).
- Signalling (their "disturbance") is measured as the summed absolute
  differences of probabilities, eq. 8, not of ±1 expectations.

## Key results

- **Sample** (§3.2): "Two hundred participants were recruited from the
  crowd-sourcing platform Prolific, with 50 participants in each of the
  four measurement contexts." The number follows Nightingale's earlier
  experiments, not a power analysis.
- **The criterion** (§2.2, eq. 4): "s_odd − (n−2) − Δ > 0". For the ideal
  coin they take "s_odd = 3" and conclude 3 − (4 − 2) − 0 = 1 > 0, so the
  coin is contextual.
- **The Boole inequality** (§2.2, eq. 3): the four-facet coin is said to
  violate it "as p_i = 0.5, 0≤i≤3 and p_ij = 0", including the pairs
  (A0, A2) and (A1, A3) that no context measures.
- **Inference** (§4): "independent random resamples (10,000 iterations
  per coin) were computed for each coin to obtain a 95% confidence
  interval". "Nine out of the 20 coins ... were found to be CbD
  contextual". No correction for twenty tests is mentioned.
- **Accuracy** (§4, Table 6): near chance, grand mean 0.48.
- **Data**: said to be openly available in the GitHub repository
  pbruza/Contextuality_Real_Fake_faces (Data Availability Statement).

## Claims

| id | claim | strength | support |
|---|---|---|---|
| C1 | The ideal four-facet coin is contextual | none | s_odd misstated; a global section exists (below) |
| C2 | Nine of twenty face sets are CbD-contextual | none | follows from C1's criterion; recomputed, none is |
| C3 | Judging faces fake is near chance | moderate | Table 6, consistent with the earlier study they follow |

## Concepts

- **Generalized coin** (§2, after Tezzin): an n-cycle of binary
  measurements in which each adjacent pair is perfectly anticorrelated
  and every marginal is ½.
- **Disturbance Δ**: the paper's name for signalling, in probability
  units (eq. 8).
- **CbD value**: in Table 5, 1 − Δ, i.e. eq. 4 with s_odd = 3.

## Connections

It cites Cervantes and Dzhafarov's line (Basieva et al. 2019 among its
references) for the criterion. Snow Queen ([LIT-3099](../literature.d/LIT-3099.md)) also makes the
within-context correlations perfect, but by a story line with "+1 of Aij
and +1 of Bij ... associated with a very high probability in three out of
four pairs ... and with a very low probability in the fourth" ([LIT-3099](../literature.d/LIT-3099.md),
p. 10): an odd sign pattern. The faces design makes all four the same
way.

## Bearing on the record

- **The recheck** (scratch/studies/lead-182/recheck_readings.py). In ±1
  coding, every context's correlation is −1. The largest signed sum with
  an odd number of minus signs is then 3 − 1 = 2 = n − 2, not 3, and the
  criterion's value is −Δ ≤ 0 for every coin. A linear programme asking
  for a CbD coupling (each context's distribution as observed, each
  face's two variables maximally coupled) finds one for all twenty coins
  and for the ideal coin. Their Table 5 is reproduced exactly from
  s_odd = 3 and probability-scale Δ, except coin 15, whose printed Δ of
  0.26 is 0.28 from its own p's. This is filed as a claim of the
  record's, with the argument that the paper's result does not show what
  it says.
- **The lead's question** ([LEAD-182](../leads.d/LEAD-182.md)):
  - *Human judgements*: met.
  - *Pragmatic content*: not met; the judgement is perceptual.
  - *Signalling accounted for*: estimated, but on half the CbD scale and
    against a misstated correlation term.
  - *Adequate power*: not met. Fifty a context, twenty 95% intervals,
    no multiplicity correction, no power analysis.
  - *Outcome coding fixed in advance*: met, by the forced choice. That is
    what makes the design unable to be contextual.
- **[CASE-053](../cases.d/CASE-053.md)** and **[CLAIM-325](../claims.d/CLAIM-325.md)**: the record's notes of 2026-11-22 said
  that, if it held, this was "a second positive off content". It is not a
  positive. Nor is it a null that counts for [CLAIM-325](../claims.d/CLAIM-325.md): a design that
  cannot be contextual is no evidence of absence.
- **[CASE-329](../cases.d/CASE-329.md)**: a design constraint its free-answer format already meets.
  A forced choice between the two answers of a context, or any format
  that makes the within-context correlations all −1 (or all +1) on an
  even cycle, cannot test contextuality.

## Limitations

- The design cannot host contextuality (above); the paper's
  interpretation of contextual and non-contextual coins in §5 rests on
  verdicts the criterion does not give.
- The analysis of the ideal coin treats the unmeasured pairs as having
  probability 0 of both being fake; nothing in Definition 1 fixes them.
- Fifty participants a context, twenty tests at 95% without correction.
- Each participant judged twenty pairs in sequence, female then male,
  with free-text reflections between; order effects across sets are not
  analysed.

## Open questions

Whether face judgements are contextual in a design whose answers are not
forced to be complementary, for example each face of a pair rated real
or fake on its own, so that the correlations and their sign pattern are
the respondents'. Relabelling the question ("which is real") does not
help: one of two chosen is a correlation of −1 under any coding. This
paper does not answer it.
