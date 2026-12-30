---
number: 1477
status: Proposed
formerly:
- CLAIM-tmpa97fi
title: 'In the softmax pursuit model, feedback strength and its authority enter only as a product'
short_label: "Choices hide authority"
statement: >-
  In the pursuit model W(x) = W⁰(x) + αhK(x, y) with softmax choice, the
  strength h of consummatory feedback and its authority α enter every
  choice probability only through their product αh, so no record of
  choices tells them apart; and the local hedonic authority A_H = ∂/∂h
  log[π(R)/π(alt)] equals βα[K(R, y) − K(alt, y)], which mixes the
  authority α with the policy's sensitivity β and the similarity of the
  options to what was consumed; separating strength from authority needs a
  measure of h that does not use choice, and separating α from β needs a
  further intervention
version: 1
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the derivation: two settings of (α, h) with equal product
  giving different choice probabilities in the model, or a value of A_H
  in the model that differs from βα[K(R, y) − K(alt, y)].
tags:
- mathematics
- motivation
date: '2026-11-28'
line:
- formal-apparatus
- organizational-affect
grounds:
- CASE-435
summary: >-
  A gap fill ([ADR-137](../decisions.d/ADR-137.md), the model's reading) for A11 §2 and §6 of the
  exchange "Explain Questions Answer Game" (ChatGPT, 2026-11-28), which
  says of its model ([CASE-435](../cases.d/CASE-435.md)): "This construction separates the magnitude of
  consummatory feedback from its authority over the organization's
  subsequent activity." Checked with `python3 -I`. The wording is the
  assistant's (Claude, in this session); adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations ARG-273, CASE-435, CLAIM-1491 — Proposed, Rejected or new; filed or cited in the filing of 2026-11-28 from the exchange "Explain Questions Answer Game" -->

# CLAIM-1477: In the softmax pursuit model, feedback strength and its authority enter only as a product

## The derivation

W(x) = W⁰(x) + (αh)K(x, y), so π(x) = exp(βW(x)) / Σ_z exp(βW(z)) depends
on α and h only through αh. A's figure confirms it: with its priors and
similarities, (α, h) = (0.8, 1.5), (1.5, 0.8) and (0.4, 3.0) all give the
choice probabilities (0.318, 0.245, 0.318, 0.119) for outcomes A to D
(computed with `python3 -I`).

log[π(R)/π(alt)] = β[W(R) − W(alt)] = β[W⁰(R) − W⁰(alt)] + βαh[K(R, y) −
K(alt, y)], so ∂/∂h of it is βα[K(R, y) − K(alt, y)]. With β = 1, α = 0.8,
K(C, C) = 1 and K(A, C) = 0, a numerical derivative gives 0.8, as the
formula does.

## What it changes

- A11's figure shows the product's effect; its two sliders are one
  parameter. The separation A claims holds only once h is measured apart
  from choice, which is what A11 §6 then proposes ("Suppose we
  independently manipulate or measure consummatory appraisal h"), and
  what [QUESTION-266](../questions.d/QUESTION-266.md)'s choice-independent hedonic marker would supply.
- Even then A_H is not the authority α: it scales with β, how sharply the
  organization chooses at all, and with how differently the two options
  resemble what was consumed. Comparing A_H across organizations or
  regimes compares βα only when the options' similarities are matched, and
  α alone only when β is estimated separately, say from choices among
  options the feedback does not touch (K equal), where β alone sets how
  far choice follows W⁰.
- [ARG-273](../arguments.d/ARG-273.md) records the support judgement on [CLAIM-1491](CLAIM-1491.md).
