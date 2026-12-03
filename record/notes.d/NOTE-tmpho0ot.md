---
status: Read
paper: 'LIT-tmpdabcb'
title: 'Littman, Sutton & Singh — state as predictions of action-conditional tests'
version: 1
history:
- version: 1
  date: '2026-12-03'
  note: >-
    Read in full by a delegated reader from the authors' copy linked on
    Sutton's publications page, http://incompleteideas.net/papers/LSS-02.pdf
    (7 pp.), and cross-checked against the publisher's 14-page scan at
    proceedings.neurips.cc; Figures 1–2 seen through captions and labels
    only. dblp's API stopped at a bot check and was not retried. The filer
    rechecked every quotation below against the extracted text.
date: '2026-12-03'
summary: >-
  A test is an action–observation sequence; a set of tests is a predictive
  state representation iff its predictions are a sufficient statistic for
  every test's. Any finite-POMDP environment has a linear PSR with at most
  as many tests as states, built from the POMDP and updated recursively.
  The paper has no quotient of histories, no minimality result, no
  approximation and no learning; the synthesis's "coarsest sufficient
  representation" comes from the causal-state results, not from here.
---
<!-- inactive-ok-file: CLAIM-tmp80rky THEORY-tmpazhd8 — Proposed, Rejected or new; entries of the filing of 2026-12-03 and held entries cited as open -->

# NOTE-tmpho0ot: Littman, Sutton & Singh — state as predictions of action-conditional tests

## Contribution

Represents the state of a controlled stochastic system as a vector of
predictions of tests instead of a belief over latent states, and shows
that this costs no more dimensions than a finite POMDP.

## Key results

- **Definition (§1, p. 1557).** A set of tests is a PSR "if and only if it
  forms a sufficient statistic for the environment, i.e., if and only if
  P(t|h) = f_t(p(h))" for every test t.
- **Linear PSR (§2).** P(t|h) = p(h) m_tᵀ, with a recursive update after
  each action and observation (Eq. 3).
- **Theorem 1 (p. 1558).** "For any environment that can be represented
  by a finite POMDP model, there exists a linear PSR with number of tests
  no larger than the number of states in the minimal POMDP model." The
  proof searches for at most n tests whose outcome vectors are linearly
  independent and builds projections with a pseudoinverse.
- **Float/reset (§3).** No k-order Markov model is exact; a two-test PSR
  would suffice, but "it would require a nonlinear updating process"; the
  linear construction finds five.
- **Left open.** Whether a PSR can be "considerably smaller" ("we have not
  ruled out the possibility"), and learning PSRs from data whose outcomes
  "are conditioned on behavior".

## Assumptions

Discrete actions and observations; a known finite POMDP for the
construction; tests conditioned on actions taken, not on actions chosen
by a policy.

## Concepts

Test; prediction of a test; predictive state representation; linear PSR;
history versus generative-model state.

## Bearing on the record

- **[TERM-062](../terms.d/TERM-062.md) and [THEORY-756](../theory.d/THEORY-756.md).** The PSR is the action-conditional analogue
  of a causal state. This paper bounds PSR size from above; the
  coarsest-partition property is the causal-state result, which the
  record holds for uncontrolled processes ([THEORY-756](../theory.d/THEORY-756.md)) and, for channels,
  in [THEORY-tmpazhd8](../theory.d/THEORY-tmpazhd8.md).
- **[CLAIM-152](../claims.d/CLAIM-152.md).** Corroborated: sufficiency is "for the environment", that
  is, for all tests; a smaller test family gives a different partition.
- **[CLAIM-401](../claims.d/CLAIM-401.md).** Fits it: the target is named (all tests, every
  horizon), and linearity is a separate restriction on the representation.
- **[QUESTION-517](../questions.d/QUESTION-517.md).** Adds the linear PSR dimension as a further predictive
  dimension, bounded by POMDP states.
- **[THEORY-256](../theory.d/THEORY-256.md).** An empirical counterpart to the paper's conjecture that
  factored systems have additively sized PSRs.
- **[CLAIM-tmp80rky](../claims.d/CLAIM-tmp80rky.md).** The synthesis's developmental predictive state is
  this construction with acquisitions as actions. Its Proposition uses
  none of the paper's substance (finite dimension, linearity, update), and
  with a restricted family it is a target-relative partition ([CLAIM-152](../claims.d/CLAIM-152.md)),
  not a PSR; with every test it is the set of distinct PSR states. The
  2ε bound has no counterpart here.
- **[LIT-2056](../literature.d/LIT-2056.md).** Cited (p. 1558) for the POMDP; the PSR is offered as the
  alternative to its belief state ([THEORY-1395](../theory.d/THEORY-1395.md)).

## Limitations

- Eqs. 1 and 3 divide by probabilities that can be zero.
- The two-test nonlinear float/reset PSR is asserted, not shown.
- Theorem 1 holds for any n-state POMDP; no minimal linear PSR, lower
  bound or uniqueness is given.
- The construction needs the true model; the advantages claimed in the
  conclusion are not demonstrated.
- Folding a learner's organization into the state, as the synthesis
  proposes, needs the joint process to be a fixed action-conditional law;
  the paper says nothing of a predictor that is part of the system it
  predicts.
