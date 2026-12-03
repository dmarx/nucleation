---
status: Rejected
title: 'Richens and Everitt''s theorem, by analogy, does not show that predicting formative interventions requires a causal model of development'
statement: >-
  The synthesis offers predictive competence across formative
  interventions as "a developmental counterpart to the Richens results",
  so that, as robustness to every local intervention fixes a causal model
  from an agent's policy, accurate prediction of acquisitions would fix a
  causal model of development; the analogy fails, since the theorem
  covers only unmediated decisions and acquiring a capability is a
  mediated one, it concerns decisions, whose sufficing is the surprise,
  while predictions of interventional laws answer interventional queries
  directly, and it needs a complete family of interventions that the
  synthesis's tests are not declared to be
version: 1
form: analogy
grounds:
- THEORY-tmpzibgp
- THEORY-1249
concludes:
- CLAIM-tmplaotx
tags:
- causality
- cognition
- learning-theory
date: '2026-12-03'
line:
- learning-and-inquiry
summary: >-
  A support judgement on §2 and §13 of the synthesis the owner pasted on
  2026-12-03, from the reading of Richens & Everitt (2024) filed with it.
  Rejected as an analogy. The conclusion's standing lives in
  [CLAIM-tmplaotx](../claims.d/CLAIM-tmplaotx.md), which stands, as far as it does, by its own derivation:
  a separation inequality over a declared class, which is an inverse
  problem of system identification, not an instance of the Richens
  theorems. The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---
<!-- inactive-ok-file: CLAIM-tmplaotx THEORY-tmpzibgp — Proposed, Rejected or new; entries of the filing of 2026-12-03 and held entries cited as open -->

# ARG-tmpdrg67: Richens and Everitt's theorem, by analogy, does not show that predicting formative interventions requires a causal model of development

## The inference

Source domain: Richens and Everitt ([THEORY-tmpzibgp](../theory.d/THEORY-tmpzibgp.md)), and the 2025 result
([THEORY-1249](../theory.d/THEORY-1249.md)). Regret-bounded behaviour across a rich family of shifts or
goals fixes a model recoverable from the policy. Target domain: accurate
prediction of the consequences of acquisitions would fix a causal model
of learner–environment development (A's §2: "what causal model it must
encode to reliably anticipate the development of its own investigative
possibilities").

## Critical questions

- **Are the cases similar in the respect the conclusion needs?** No.
  Theorem 1 holds for unmediated decisions only (Assumption 1, p. 3), and
  the authors exclude "most control and reinforcement learning tasks".
  An acquisition is the learner acting on itself. It changes the state
  that determines what it will later reach, which is mediation.
- **Is the quantity the same?** No. The theorem's input is a policy, its
  bound a regret. Its point is that decisions alone, which do not report
  probabilities, fix a causal model. The synthesis's input is predictions
  of interventional laws, P(O | h, do(τ)). These are causal queries
  already. That they constrain a causal model is not a surprise of the
  Richens kind; how much they constrain it is an identifiability
  question.
- **Is the family comparable?** The theorem needs every mixture of local
  interventions on every variable. The synthesis's family T is declared
  case by case, and A says the separation it needs "is likely to be highly
  dependent on the intervention repertoire and the observables".
- **Is there a counter-analogy?** Yes, a better one: system identification
  under persistent excitation ([CASE-tmpgb2lj](../cases.d/CASE-tmpgb2lj.md)), which is what A's own
  worked example is.

## Verdict

Rejected as an argument from the Richens results. [CLAIM-tmplaotx](../claims.d/CLAIM-tmplaotx.md) keeps
its own derivation, as A gives it and with the assistant's correction.
What the precedent does carry over is [THEORY-1260](../theory.d/THEORY-1260.md)'s point: whatever is
recovered is recovered from the input–output map, a lookup table
included.
