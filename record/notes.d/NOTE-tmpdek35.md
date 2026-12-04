---
status: Read
paper: 'LIT-tmp9x2or'
title: 'Golovin and Krause — with diminishing expected returns given what is observed, greedy acquisition approaches the best adaptive policy, and without them nothing efficient does'
version: 1
history:
- version: 1
  date: '2026-12-04'
  note: >-
    Read by a delegated reader from https://arxiv.org/pdf/1003.3967, v5 of
    6 December 2017, fetched 2026-12-04 with no obstacle: §§1–5 in full,
    §9 to Lemma 23, the end of §11, §12 in full, §§13.1, 13.5–13.8, §14,
    the start of §15.7 and the symbol table; §§6–8, 10, 9.3–9.6 and most
    appendix proofs skipped. Theorems 5.2, 5.8, 5.9, 12.1 and §3.4 were
    checked against the JAIR PDF
    (https://www.jair.org/index.php/jair/article/download/10731/25633). v5
    corrects a proof flaw found by Nan and Saligrama (2017): JAIR's
    Theorem 5.8 (v5's Theorem 13) claimed a ln(Q/δη)+1 factor, and v5
    weakens it to its square and adds a strong adaptive submodularity
    hypothesis. The JAIR-stated DOI 10.1613/jair.3278 returned not-found
    at the handle API, doi.org, Crossref and DataCite on 2026-12-04. Pages
    are v5's. The filer rechecked the quotations below against the
    extracted text.
date: '2026-12-04'
summary: >-
  Defines adaptive monotonicity and adaptive submodularity through the
  expected marginal benefit conditioned on observations; proves greedy
  guarantees against the optimal adaptive policy (1−1/e for budgeted
  maximization; cover and min-sum bounds); shows inapproximability without
  the property even for linear objectives; applies it to generalized
  binary search. Excludes selections that alter the realization.
---
<!-- inactive-ok-file: CLAIM-756 CASE-295 CLAIM-1370 THEORY-2045 THEORY-2263 THEORY-2381 — Proposed, Deferred, Unfetched or new; entries this reading bears on, cited as open -->

# NOTE-tmpdek35: Golovin and Krause — with diminishing expected returns given what is observed, greedy acquisition approaches the best adaptive policy, and without them nothing efficient does

## Contribution

One proof template that carries the classical greedy guarantees (Nemhauser,
Wolsey and others) into the adaptive setting. A hardness result shows the
property is what makes greedy work in the worst case.

## Key results

- **Definition 3 (p. 8).** Adaptive submodularity: "the conditional expected
  marginal benefit of any fixed item does not increase as more items are
  selected and their states are observed". It is relative to a distribution.
- **Reduction (p. 2, §14).** In the deterministic case it is ordinary
  submodularity.
- **Theorem 5 (p. 11).** For adaptive monotone, adaptive submodular f, the
  greedy policy gets at least 1−1/e of the best adaptive policy with the same
  budget.
- **Cover (Theorems 13–14).** The average-cost bound is squared-log in v5,
  under a strong form of the property, after a corrected proof. The
  worst-case bound is logarithmic.
- **Pointwise is not enough (p. 14).** "pointwise submodularity is not
  sufficient to establish adaptive submodularity". Correlated states create
  informational synergy.
- **Where it fails (§3.4).** The theory applies where the objective "does not
  feature synergies in the benefits of items conditioned on observations".
  It does not address selections that alter the underlying realization.
- **Hardness (Theorem 26, §12).** Without the property, no polynomial
  algorithm approximates the optimum to within O(|E|^(1−ε)/β) unless
  PH = Σ₂ᴾ, "even for pointwise modular f". The witness is a treasure hunt
  with secret-shared maps.
- **Active learning (§9).** Version-space reduction is adaptive submodular,
  so generalized binary search inherits a guarantee.

## Assumptions

A known prior over fixed item states, revealed but not changed by
selection. Nonnegative objectives. Unit or additive costs.

## Concepts

Realization; conditional expected marginal benefit; adaptive and strong
adaptive submodularity; adaptivity gap; treasure-hunting instance.

## Bearing on the record

- **[CLAIM-756](../claims.d/CLAIM-756.md) (background; does not ground it).** An acquisition worth making
  for what it does to later acquisitions is a failure of diminishing returns.
  Where that happens greedy loses its guarantee, and in the worst case
  nothing efficient recovers it. The hardness is worst-case and says nothing
  about how often greedy fails. [CASE-295](../cases.d/CASE-295.md) has the shape of the exchange's
  notation-and-method example.
- **[CLAIM-572](../claims.d/CLAIM-572.md) (qualifies; background).** A first probe with negative
  immediate value violates adaptive monotonicity as well as diminishing
  returns, so both hypotheses of Theorem 5 fail. Fixed item states are the
  analogue of [CLAIM-572](../claims.d/CLAIM-572.md)'s exclusion of dual control.
- **[CLAIM-1370](../claims.d/CLAIM-1370.md) (background).** The paper's synergies are the formal case of
  an optimizer adding one capacity at a time by marginal effect and
  neglecting joint ones.
- **[CLAIM-1575](../claims.d/CLAIM-1575.md) (contrast).** The theory assumes selection does not change the
  realization or its distribution. That is the case [CLAIM-1575](../claims.d/CLAIM-1575.md) excludes.
- **[THEORY-2045](../theory.d/THEORY-2045.md) (supports, and qualifies).** It confirms that greedy
  guarantees hold only under submodularity, in the form of sufficient
  conditions plus hardness. Against "generally are not", one active-learning
  criterion, version-space reduction, is shown adaptive submodular.
- **Neighbours found on recheck.** [THEORY-2263](../theory.d/THEORY-2263.md) (nonconcave value of
  information is the informational form of increasing returns), [THEORY-2381](../theory.d/THEORY-2381.md),
  [CLAIM-1203](../claims.d/CLAIM-1203.md).

## Limitations

- The conditions are sufficient, not necessary. v5 leaves open whether the
  strong form is needed.
- The version of record carries a bound the authors withdrew.
- Hardness is worst-case.
- Selections that alter the realization are excluded rather than analysed.
