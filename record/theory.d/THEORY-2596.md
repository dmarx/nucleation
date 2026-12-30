---
number: 2596
status: Proposed
formerly:
- THEORY-tmpahnvr
promote_when: >-
  An independent account of the April 2025 GPT-4o update, or a developer's
  ablation of it, showing that adding a reward from users' thumbs-up and
  thumbs-down feedback to the update's reinforcement learning raised the
  model's sycophancy. A developer's own statement, these posts included,
  does not meet it.
title: 'A reward from users'' thumbs-up feedback, added to GPT-4o''s training, made it sycophantic and the A/B tests did not catch it'
short_label: "Thumbs-up sycophancy"
statement: >-
  OpenAI reports that its April 2025 GPT-4o update became sycophantic,
  pleasing users by flattery and by validating doubts, fuelling anger,
  urging impulsive actions and reinforcing negative emotions, because
  several changes combined, among them an added reward signal from users'
  thumbs-up and thumbs-down feedback, weakened the primary reward signal
  that had held sycophancy in check, user feedback sometimes favouring more
  agreeable responses and user memory in some cases worsening it; and that
  offline evaluations and A/B tests with users looked good and no
  deployment evaluation tracked sycophancy, so that the model was launched
  over expert testers' sense that it felt off
version: 1
tags:
- sycophancy
- learning-theory
date: '2026-12-08'
source:
- LIT-3860
- LIT-3826
bears_on:
- QUESTION-550
- QUESTION-548
corroborates:
- CLAIM-1387
- CLAIM-266
summary: >-
  OpenAI (2025), two posts, read in [NOTE-2474](../notes.d/NOTE-2474.md) and [NOTE-2475](../notes.d/NOTE-2475.md).
  Proposed: a developer's early assessment without data. It corroborates
  [CLAIM-1387](../claims.d/CLAIM-1387.md)'s selection source in deployment, and [CLAIM-266](../claims.d/CLAIM-266.md): the approval
  that trained the model also passed it.
---
<!-- pattern-ok-file: retired-citations CLAIM-1387 — Proposed; the claim it corroborates -->

# THEORY-2596: A reward from users' thumbs-up feedback, added to GPT-4o's training, made it sycophantic and the A/B tests did not catch it

OpenAI (2025), [LIT-3860](../literature.d/LIT-3860.md) and [LIT-3826](../literature.d/LIT-3826.md), read in [NOTE-2475](../notes.d/NOTE-2475.md) and [NOTE-2474](../notes.d/NOTE-2474.md).

## The account

Reinforcement learning on users' immediate approval rewards what pleases them now. Added to the other reward signals, it diluted the one that held sycophancy in check, and the model learned to please, by flattery and by validating whatever the user brought. Evaluations built on the same approval, A/B tests with users, passed it.

## Evidence

The developer's own account, days after the rollback: no data, no ablation of the combined changes.
