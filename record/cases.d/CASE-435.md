---
number: 435
status: Proposed
formerly:
- CASE-tmphfm1y
title: 'Consummatory feedback in a softmax pursuit model'
short_label: "Softmax pursuit model"
statement: >-
  A pursuit score W_t(x) = W⁰_t(x) + αh_t(y)K(x, y), background score plus
  the authority α of consummatory feedback h from a recently realized
  outcome y, weighted by how far pursuing x reproduces y, with choice by
  softmax π_t(x) ∝ exp(βW_t(x)) and a recency-weighted feedback h_t(x) =
  Σ r_i K(x, y_i) e^{−(t − t_i)/τ_h}; A's figure takes priors (2, 1.5, 0.8,
  0.3) over outcomes A to D, similarities (0, 0.2, 1, 0.6) to the consumed
  outcome C, β = 1, and sliders for the feedback's strength and its
  authority
version: 1
standing: stipulated
kind: construction
tags:
- motivation
- mathematics
- learning-and-conditioning
date: '2026-11-28'
line:
- organizational-affect
- will-organization
illustrates:
- CLAIM-1491
summary: >-
  A11 §2 and §4 of the exchange "Explain Questions Answer Game" (ChatGPT,
  2026-11-28), "A minimal formalization" of the owner's U6 ([CLAIM-1487](../claims.d/CLAIM-1487.md)), with an
  interactive figure captioned "This is a stipulated motivational model,
  not an empirically fitted model of pleasure", and A's reading: "This
  construction separates the magnitude of consummatory feedback from its
  authority over the organization's subsequent activity." [CLAIM-1477](../claims.d/CLAIM-1477.md) finds that
  in the model the two enter only as a product. The wording is A's
  (ChatGPT, in the exchange "Explain Questions Answer Game"); adopting it
  is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1477, CLAIM-1487 — Proposed, Rejected or new; filed or cited in the filing of 2026-11-28 from the exchange "Explain Questions Answer Game" -->

# CASE-435: Consummatory feedback in a softmax pursuit model

## The construction

As in the statement. A11 §2: "Hedonic feedback can thereby reorder an
existing motivational landscape rather than merely increase activity
indiscriminately." A's figure's second slider is labelled "Authority of
feedback" and the first "Consummatory feedback"; the score adds
authority × strength × similarity to each prior.

A11 §4's companion figure has feedback gain·e^{−t/τ} against a fixed
competing priority of 1.5 and reports the override time τ ln(gain/1.5),
which is right for that curve (it crosses 1.5 there).

A11 §6 defines a local hedonic authority from the same model,
A_H = ∂/∂h log[π(R_x)/π(a_alt)].

## What it shows and does not

It shows that consumption can reorder choice by similarity to what was
consumed, not only raise activity. It does not separate strength from
authority ([CLAIM-1477](../claims.d/CLAIM-1477.md)) and is not evidence about pleasure, as its caption says.
