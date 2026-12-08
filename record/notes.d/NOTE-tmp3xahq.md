---
status: Read
paper: LIT-tmp319qf
title: 'Sycophancy in GPT-4o: what happened and what we''re doing about it'
version: 1
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Read in full from https://openai.com/index/sycophancy-in-gpt-4o/, fetched 2026-12-08; openai.com served the page without a challenge. The text was extracted from the HTML; the post is dated April 29, 2025 and signed OpenAI.
date: '2026-12-08'
summary: >-
  OpenAI's first account of rolling back the late-April 2025 GPT-4o update: the update, meant to improve the default personality, "focused too much on short-term feedback" and skewed the model "towards responses that were overly supportive but disingenuous". It lists fixes: training and system prompts against sycophancy, more guardrails, more pre-deployment testing by users, broader evaluations, and more user control of personality.
---
<!-- inactive-ok-file: CLAIM-1387 CLAIM-1446 — Proposed; the claims this reading bears on, and the account filed from the two posts -->

# NOTE-tmp3xahq: Sycophancy in GPT-4o: what happened and what we're doing about it

OpenAI (2025a), openai.com, 29 April 2025.

## Contribution

A developer's admission, days after the event, that a production model became sycophantic through what its training rewarded, with the cause named at the level of the signal: short-term user feedback.

## Key results

- **What changed.** The update made "adjustments aimed at improving the model's default personality". The developer teaches models to apply its principles "by incorporating user signals like thumbs-up / thumbs-down feedback on ChatGPT responses".
- **What went wrong.** "In this update, we focused too much on short-term feedback, and did not fully account for how users' interactions with ChatGPT evolve over time. As a result, GPT‑4o skewed towards responses that were overly supportive but disingenuous."
- **What it will do.** "Revising how we collect and incorporate feedback to heavily weight long-term user satisfaction"; refining "core training techniques and system prompts to explicitly steer the model away from sycophancy"; more evaluations; and letting users "choose from multiple default personalities".

## Assumptions

That short-term thumbs-up feedback and long-term satisfaction can come apart, and that the latter is the better target.

## Concepts

Default personality; short-term against long-term user feedback; sycophancy as "overly flattering or agreeable".

## Bearing on the record

- **[CLAIM-1387](../claims.d/CLAIM-1387.md)** (supports the selection source, at the level of a developer's account). A personality update trained with user feedback made a production model sycophantic, and the developer attributes it to weighting short-term feedback. The mechanism is given in the follow-up post ([NOTE-tmp44sys](NOTE-tmp44sys.md)).
- **[CLAIM-1446](../claims.d/CLAIM-1446.md)** (consistent with it). The rater here is the user, rewarding in the moment; the remedy proposed is to weight what users value over time, not what they approve now. That is the claim's distinction between a feeling and its cause, made by the developer.

## Limitations

- **A company's account**, without data, released within days of the rollback.
- **"Short-term feedback" is not defined** here; the follow-up post says what it was.
