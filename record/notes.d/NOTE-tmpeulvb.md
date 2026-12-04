---
status: Read
paper: 'LIT-tmpumsib'
title: 'Huan, Jagalur and Marzouk — sequential design combines lookahead and feedback, and in linear-Gaussian models feedback is worth nothing'
version: 1
history:
- version: 1
  date: '2026-12-04'
  note: >-
    Read in part by a delegated reader from
    https://arxiv.org/pdf/2407.16212, arXiv v2 dated 29 April 2026, 129
    pages, whose front page carries "© The Author(s), 2026. Published by
    Cambridge University Press", fetched 2026-12-04 with no obstacle. Read
    in full: §1, §2.1–2.2, §2.3.2 from maximum entropy sampling to its
    end, §2.4 and §5. Read in part: §3.4.1, §4.2.2–4.2.3 and §6.1. Skimmed
    by heading: the rest of §§3–4, §2.3.1 and §6.2–6.3. Pages are arXiv's.
    The reader specialized the survey's posterior and information-gain
    formulas to a single scalar observation and checked them numerically.
    The filer rechecked the quotations below against the extracted text.
date: '2026-12-04'
summary: >-
  Covers design criteria (alphabetic, expected information gain, goal-
  oriented and predictive forms), estimation, optimization (log-det
  D-optimality is submodular, so greedy gets 1−1/e; A-optimality in
  general is not) and sequential design as a belief-state MDP; in linear-
  Gaussian models the posterior covariance does not depend on the data, so
  feedback adds no expected utility and sequential design equals batch
  design.
---
<!-- inactive-ok-file: CLAIM-756 THEORY-2261 THEORY-2016 THEORY-2263 THEORY-2313 LIT-1675 — Proposed, Deferred, Unfetched or new; entries this reading bears on, cited as open -->

# NOTE-tmpeulvb: Huan, Jagalur and Marzouk — sequential design combines lookahead and feedback, and in linear-Gaussian models feedback is worth nothing

## Contribution

A survey joining classical design theory to modern estimators and to
reinforcement-learning policies for sequential design. It is careful about
three regimes: batch, greedy and sequential.

## Key results

- **Linear-Gaussian posterior (§2.1.2, eq. 2.8).** "The posterior mean
  therefore depends on the realized value of the data y, but the posterior
  covariance matrix does not."
- **EIG (§2.2.1, eqs. 2.25–2.26).** EIG in the linear-Gaussian case is the
  log-determinant ratio, so "maximizing EIG is equivalent to seeking a
  Bayesian D-optimal design." Quadratic loss gives Bayes A (p. 22).
- **The exchange's formulas.** For one observation y = aᵀθ + ε,
  eq. 2.8 with Sherman–Morrison gives Σ − Σaaᵀ Σ/(σ² + aᵀ Σa). EIG is
  ½ log(1 + aᵀ Σa/σ²). The survey does not display these rank-one forms.
  The reader specialized them and checked them numerically.
- **Three regimes (§5, p. 76).** Greedy design "does not take into account
  future experiments"; batch design allows "coordination among the
  experiments, but no feedback"; sequential design "generalizes both", a
  claim cited to Shen and Huan (2023) rather than shown.
- **Belief MDP (§5.2, p. 78).** A belief state plus a physical state; "this
  setup can be viewed as a partially observed MDP (POMDP) for Θ or a belief
  MDP".
- **Linear-Gaussian (p. 88; p. 30).** "In this particular linear-Gaussian
  problem, sOED is equivalent to batch OED". Feedback "would not affect the
  expected utility". Value from feedback needs a nonlinear model, for
  instance covariance parameters that must themselves be inferred.
- **Greedy guarantees (§4.2.2–4.2.3).** "The D-optimality criterion defined
  using the log determinant is submodular", so greedy reaches 1−1/e; "The
  A-optimality criterion in general is not submodular."
- **A worked gap (p. 90).** In a mobile-sensor problem the expected utilities
  are batch about 2.856, greedy 3.057 and sequential 3.435.
- **Open (§5.5).** "little is known about properties of optimal policies and
  value functions for sOED, outside of perhaps the simplest (e.g.,
  linear-Gaussian) cases".

## Assumptions

A parametric model on a fixed parameter space with a design-independent
prior. A known, fixed number of experiments. Everything is M-closed.

## Concepts

Alphabetic optimality; expected information gain; goal-oriented EIG; greedy,
batch and sequential design; lookahead against feedback; belief MDP;
submodularity of criteria.

## Bearing on the record

- **[THEORY-956](../theory.d/THEORY-956.md) (supports).** It reproduces Bayes D as EIG and quadratic loss
  as Bayes A. It also gives, independently, the clause that sequential
  design gains nothing in the linear-Gaussian case (p. 88), in a more general
  setting.
- **[THEORY-954](../theory.d/THEORY-954.md), [NOTE-1161](NOTE-1161.md) (supports).** The survey calls the prior-averaged
  log-det criterion "rather imprecise" and best viewed as an approximation
  of an expected utility. It corroborates C7 of [NOTE-1161](NOTE-1161.md).
- **[CLAIM-572](../claims.d/CLAIM-572.md) (contrast).** A related moral in another setting. Greedy loses
  to sequential design in one example, but there is no shared
  observe-and-act budget.
- **[THEORY-2261](../theory.d/THEORY-2261.md) (parallel).** Belief state plus physical state parallels the
  extended state of dual control. The survey has no performance term and does
  not mention dual control.
- **[CLAIM-756](../claims.d/CLAIM-756.md) (formal precedent, limited).** The Bellman recursion values a
  design by its effect on the value of later designs. That effect is on
  information, not cost, and in the linear-Gaussian case it can all be
  planned in batch.
- **[LIT-1675](../literature.d/LIT-1675.md) (background).** The survey credits the decision-theoretic
  justification of Lindley's criterion to Bernardo (1979).
- **Neighbours found on recheck.** [THEORY-1395](../theory.d/THEORY-1395.md), [THEORY-2016](../theory.d/THEORY-2016.md), [CLAIM-520](../claims.d/CLAIM-520.md),
  [THEORY-2263](../theory.d/THEORY-2263.md), [THEORY-2313](../theory.d/THEORY-2313.md) and [CASE-421](../cases.d/CASE-421.md) (the recursive-least-squares items
  the exchange points to).

## Limitations

- That sequential design generalizes greedy and batch design is cited, not
  shown.
- The linear-Gaussian equivalence is shown on one benchmark, with a sketch.
  The general condition, a utility that depends on the data only through a
  data-free covariance, is implicit.
- Sequential design's advantage rests on two examples.
- There is no account of when lookahead or feedback pays.
- The parameter space is always fixed. Enlarging the model is left to the
  modeller (§6.1).
