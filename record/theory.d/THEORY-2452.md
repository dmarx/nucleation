---
number: 2452
status: Proposed
formerly:
- THEORY-tmpnepsm
promote_when: >-
  A derivation, the record's own or a primary source's (for instance Huan
  2015, Appendix B), that in such a linear-Gaussian model no adaptive
  policy beats the best fixed design, and a primary source stating the
  belief-MDP formulation with lookahead and feedback (for instance Huan
  and Marzouk 2016 or Shen and Huan 2023). THEORY-956's derivation already
  meets the first half for the D and A utilities.
title: 'Sequential experimental design combines lookahead with feedback, and in linear-Gaussian models feedback adds nothing, so sequential and batch design coincide'
short_label: "Sequential design's gain"
statement: >-
  Huan, Jagalur and Marzouk argue that sequential optimal experimental
  design, posed as a finite-horizon belief-state MDP whose state is the
  posterior over fixed parameters plus a physical state, combines the
  lookahead of batch design with the feedback of greedy design, and show
  that in linear-Gaussian models, where the posterior covariance does not
  depend on the observed data, feedback adds no expected utility, so
  sequential and batch design coincide
version: 1
warrant: demonstrated
defeated_if: >-
  A linear-Gaussian model with a design-independent prior and a utility
  depending on the data only through the posterior covariance in which an
  adaptive policy has higher expected utility than the best fixed design.
tags:
- mathematical-statistics
- probabilistic-modeling
date: '2026-12-04'
source:
- LIT-3514
bears_on:
- QUESTION-495
summary: >-
  Huan, Jagalur and Marzouk (2024), [LIT-3514](../literature.d/LIT-3514.md), read in part in NOTE-2438. Demonstrated where it restates derivations; its sequential-
  design generalization is cited. Its linear-Gaussian result agrees with
  [THEORY-956](THEORY-956.md) and limits the linear example in the exchange on
  developmental active learning the owner pasted on 2026-12-04.
---

# THEORY-2452: Sequential experimental design combines lookahead with feedback, and in linear-Gaussian models feedback adds nothing, so sequential and batch design coincide

## Source

Huan, X., Jagalur, J., & Marzouk, Y. (2024). Optimal experimental design: formulations and computations. Acta Numerica, 33, 715–840. doi:10.1017/S0962492924000023. arXiv:2407.16212. Read in [NOTE-2438](../notes.d/NOTE-2438.md).

## What was shown

The criteria and their linear-Gaussian closed forms. The three design
regimes in one belief-MDP formulation. The equivalence of sequential and
batch design when the posterior covariance is data-free.

## What it does not show

- When lookahead or feedback pays in general, which it poses as open.
- Anything about design that changes the parameter space or the learner's
  update rule.
