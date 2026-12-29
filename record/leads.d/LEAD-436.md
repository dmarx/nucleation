---
number: 436
status: Open
formerly:
- LEAD-tmpzb3td
title: 'Compare generated dependency graphs under controlled commercial objectives'
short_label: "Test AI code for ad bias"
stage: idea
delegation: human
method:
- empirical
tags:
- software-engineering
- persuasion-and-influence
date: '2026-12-06'
line:
- dependence-and-domination
advances:
- CLAIM-1882
- CLAIM-1925
summary: >-
  The second and fifth rows of A23 §XVII ("Discriminating empirical
  tests") of the exchange "Contemporary Advertising Ecosystem" (ChatGPT,
  2026-12-06). Hypothesis: "Commercial incentives distort technical
  selection". Test: "Compare generated dependency graphs under controlled
  commercial objectives, holding user requirements and technical adequacy
  fixed". The longitudinal row would "Measure migration costs and retained
  architectural understanding across longitudinal development projects".
  It would test [CLAIM-1882](../claims.d/CLAIM-1882.md) (dependency placement) and its premise
  [CLAIM-1925](../claims.d/CLAIM-1925.md). Stage idea. The wording is A's (ChatGPT, at A23 of the
  exchange "Contemporary Advertising Ecosystem"); adopting it is the
  owner's call.
---

# LEAD-436: Compare generated dependency graphs under controlled commercial objectives

## The tests A proposed (A23 §XVII)

| Hypothesis | Potential test |
|---|---|
| Commercial incentives distort technical selection | Compare generated dependency graphs under controlled commercial objectives, holding user requirements and technical adequacy fixed. |
| Generated dependencies increase lock-in | Measure migration costs and retained architectural understanding across longitudinal development projects. |

A names the confounds: "noncommercial causes of model bias, including
training distributions, popularity, technical compatibility, retrieval
limitations and ordinary errors in reasoning".

## What is missing

A design. The first test needs a model whose objective can be varied, for
example with a system prompt that names a sponsored provider. It would
compare the dependencies chosen across matched specifications, against a
baseline with no sponsor. The measure is the share of sponsored
dependencies and of provider-specific assumptions in the code. A
difference shows that steering is possible. It does not show that any
deployed product steers, which would need audits of deployed assistants
on matched tasks. This paragraph is the assistant's (Claude, in this
session).
