---
number: 344
status: Open
formerly:
- LEAD-tmpw557e
title: "Test what an organization's governing capability inherits across model replacement, in a two-by-two of model and developed organization under disturbance"
version: 2
history:
- version: 2
  date: '2026-12-05'
  note: >-
    Flagged in the sweep of the Open leads of 2026-12-05
    (ADR-tmp9ies6): novelty-unchecked, since nothing the record
    holds says what others have done on it. No other change.
stage: idea
delegation: agent
method:
- empirical
- operationalization
tags:
- design-rationale
- society-and-governance
- philosophy-of-technology
- novelty-unchecked
date: '2026-12-02'
line:
- record-as-apparatus
- distributed-agency
advances:
- CLAIM-1595
- CLAIM-1390
summary: >-
  A81 §12 of the exchange "Branch · Branch · Propose Executive Summaries"
  (ChatGPT, 2026-11-30 to 2026-12-01): inheritance as a capability profile
  r_{O,m}(q; B, H), and a two-by-two of two models and a minimal or
  developed organization, tested "under disturbances as well as ordinary
  tasks". A69 §12.15.7 proposes replacing the model family as well as the
  session. No lead holds the model factor. The estimand and the budget,
  which A81 does not give, are the assistant's. The design is A's (ChatGPT,
  at A81 of the exchange "Branch · Branch · Propose Executive Summaries");
  adopting it is the owner's call.
---
<!-- inactive-ok-file: CLAIM-1390 CASE-255 CASE-348 — Proposed; a claim it would test and the design and run it extends -->

# LEAD-344: Test what an organization's governing capability inherits across model replacement, in a two-by-two of model and developed organization under disturbance

## What it would do

A81 §12.2: let r_{O,m}(q; B, H) be "the readiness of the resulting
organization for responding to question or contingency q within budget B
and horizon H", for organization O with model participant m. "We should not
assess continuity solely through whether the same records remain stored.
The relevant comparison concerns whether appropriate operational and
governing capabilities survive the substitution."

§12.3's design:

| | Minimal persistent organization | Developed governing organization |
|---|---|---|
| Model A | A₀ | A₁ |
| Model B | B₀ | B₁ |

"A₀ versus B₀ primarily investigates model differences under a matched
minimal environment. A₀ versus A₁ investigates the contribution of acquired
organization under a matched model. A₁ versus B₁ investigates the extent to
which the developed organization supports continuity across model
substitution." The interaction asks "whether the organization's benefits
depend upon particular model capabilities".

§12.4: test "under disturbances as well as ordinary tasks. A strong
experiment would change a premise, withdraw an authorization, introduce an
unfamiliar requirement or replace a governing representation." A69
§12.15.7: "Replacing the model family or capability level supplies another"
intervention than fresh sessions of one model, and failures "of
interpretation, procedure execution and constitutional inquiry" should be
reported separately.

## What A81 leaves out, filled in

These are the assistant's (Claude, in this session).

- **The developed organization.** It is grown with model A and handed to
  model B unchanged. Growing it with B as well, and crossing, separates the
  organization's portability from its fit to the model that built it.
- **The estimand.** For each disturbance class q, the share of seeded
  disturbances handled correctly within the horizon at a fixed budget
  (tokens and wall time per task, the same in every cell): the affected
  commitments found, the independently supported material kept, and the
  revision made and authorized as the organization's rules require. The
  inheritance contrast is the share of A's organizational gain that
  survives replacement, (B₁ − B₀)/(A₁ − A₀), with the interaction
  (A₁ − A₀) − (B₁ − B₀) beside it and the same contrasts on ordinary tasks,
  since an organization can transfer answers and not correctability (A69
  §12.15.4).
- **What would count.** [CLAIM-1595](../claims.d/CLAIM-1595.md) predicts A₁ > A₀ on disturbance
  tasks with the model fixed. [CLAIM-1390](../claims.d/CLAIM-1390.md)'s distribution of alignment
  functions predicts B₁ > B₀ on the same tasks, with a ratio well above
  zero. A ratio near zero, with A₁ > A₀, would say the gain belonged to
  model and apparatus together and does not survive replacement, as
  [CLAIM-1595](../claims.d/CLAIM-1595.md)'s last clause allows.

A positive result "would not establish that all alignment-relevant
capabilities have become externalized. It would establish that some
specified capabilities remain effectively available through the developed
organization" (§12.3).

## Against the record

- [CASE-255](../cases.d/CASE-255.md)'s inheritance arms (knowledge only, organization only, both,
  neither) replace agents with fresh instances of the same model, and
  [CASE-348](../cases.d/CASE-348.md) ran them in simulation with a hill-climbing improver. This lead
  adds the model as a factor.
- [LEAD-316](LEAD-316.md)'s "organizational continuity" row compares a governed record
  with conversational memory across agent replacement; [LEAD-227](LEAD-227.md) compares
  memory architectures across sessions. Neither varies the model.
- [LEAD-339](LEAD-339.md) asks whether a governed record widens the tasks an agent
  can complete under a fixed context budget, model fixed. It is A₀ against
  A₁ on ordinary tasks.
- [LEAD-085](LEAD-085.md)'s governed schema adaptation is one way to grow the developed
  organization.
- [QUESTION-361](../questions.d/QUESTION-361.md) asks what makes a successor a good student of its
  predecessor's organization; this lead measures one answer.
