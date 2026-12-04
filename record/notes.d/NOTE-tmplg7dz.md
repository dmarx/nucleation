---
status: Read
paper: 'LIT-tmprxx76'
title: 'Bickford Smith et al. — information about parameters is not information about predictions, and EPIG targets predictions on a supplied distribution'
version: 1
history:
- version: 1
  date: '2026-12-04'
  note: >-
    Read by a delegated reader from https://arxiv.org/pdf/2304.08151,
    arXiv v1 of 17 April 2023 (the paper as published at AISTATS 2023,
    PMLR 206), fetched 2026-12-04 with no obstacle: §§1–7 in full,
    Appendix D (the EPIG derivation) and the opening of Appendix A (the
    proof of Example 1); Appendices B, C, E, F and G skimmed; the algebra
    of the proof not checked. The PMLR page and PDF answered but were not
    read. The filer rechecked the quotations below against the extracted
    text.
date: '2026-12-04'
summary: >-
  BALD scores a candidate by the information its label gives about the
  parameters, which can be unbounded while predictive information is nil;
  EPIG scores it by the expected mutual information between its label and
  the label of a target input from a target distribution the practitioner
  supplies (the pool, unlabelled target samples, or a reweighted pool),
  and beats or matches BALD in classification.
---
<!-- inactive-ok-file: THEORY-2045 LIT-1675 THEORY-2263 — Proposed, Deferred, Unfetched or new; entries this reading bears on, cited as open -->

# NOTE-tmplg7dz: Bickford Smith et al. — information about parameters is not information about predictions, and EPIG targets predictions on a supplied distribution

## Contribution

A prediction-oriented acquisition function. Going back to Lindley, the
paper takes expected information gain about the label y* of a target input
x* ~ p*(x*) rather than about θ.

## Key results

- **The problem (§1).** "BALD lacks a notion of how the model will be used."
- **Example 1 (§3.2, App. A).** For a Gaussian process with inputs at M, 2M,
  …, M², in the limit "BALD converges to infinity while the EIG in the
  prediction of interest" converges to zero; "If the aim is to predict, then
  maximising BALD is not guaranteed to help to any extent whatsoever."
- **No input distribution (§3.3).** "BALD has no notion of an input
  distribution".
- **Definition (§4, Eqs. 3–4).** EPIG(x) = E_{p*(x*)}[I(y; y* | x, x*)].
- **Where p* comes from (§1, §4.1).** It "can be chosen to be the same
  distribution that the pool of unlabelled inputs is drawn from, or it can be
  a distinct distribution that reflects a downstream task of interest". §4.1
  offers three routes: subsample the pool, use unlabelled target samples, or
  reweight the pool using the current model.
- **Results (§5).** BALD can do worse than random on large uncurated pools.
  EPIG matches or beats it on UCI and MNIST variants, and most of all on
  Redundant MNIST.

## Assumptions

Labels are conditionally independent given θ. Acquisition is pool-based and
greedy, one label at a time. p* is fixed and exogenous. The "generalisation
error" reading (Eq. 5) is an expectation under the model's own predictive.

## Concepts

Expected information gain; BALD; parameter against predictive uncertainty;
target input distribution; transductive active learning.

## Bearing on the record

- **[CLAIM-1575](../claims.d/CLAIM-1575.md) (qualifies; background).** EPIG with fixed p* is the claim's
  special case: utility under the present distribution, exact only when the
  acquisition leaves the distribution unchanged. A question outside p*'s
  support, like [CLAIM-1575](../claims.d/CLAIM-1575.md)'s q3, contributes nothing to EPIG. The paper
  supplies the fixed-target formalism; the endogenous-target extension is
  the exchange's.
- **[THEORY-2045](../theory.d/THEORY-2045.md) (supports).** A sharp instance of Settles's caveat: a
  standard criterion can be worse than random.
- **[CLAIM-1580](../claims.d/CLAIM-1580.md), [QUESTION-558](../questions.d/QUESTION-558.md) (background).** EPIG needs a model of the
  target distribution, but treats it as given. It has nothing on predicting
  how that distribution moves.
- **[TERM-185](../terms.d/TERM-185.md) (contrast).** Information about predictions at target inputs is
  present relevance to a fixed task. [TERM-185](../terms.d/TERM-185.md)'s consequences attainable only
  through development have no counterpart.
- **[LIT-1336](../literature.d/LIT-1336.md), performative prediction (contrast).** There the distribution
  depends on the deployed model; here p* is exogenous. The paper does not
  cite it.
- **Neighbours found on recheck.** [LIT-1675](../literature.d/LIT-1675.md) (Lindley), [CLAIM-470](../claims.d/CLAIM-470.md), [LIT-2014](../literature.d/LIT-2014.md),
  [THEORY-2263](../theory.d/THEORY-2263.md) and [LIT-tmpsnvdh](../literature.d/LIT-tmpsnvdh.md).

## Limitations

- Greedy and one-step, with no non-myopic analysis.
- Eq. 5's equivalence with generalisation error holds under the model's own
  predictive, so it relies on the model being well specified.
- Evidence is classification only.
- The §4.1 reweighting uses the current model, so early errors enter the
  target estimate.
- That p* is fixed is never stated, only never varied.
