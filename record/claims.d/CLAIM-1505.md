---
number: 1505
status: Proposed
formerly:
- CLAIM-tmpgu4gz
title: 'Influence is content-relative and set by a propagation matrix, not by consumption or resharing volume'
short_label: "Volume isn't influence"
statement: >-
  A node's consumption bandwidth (how much it meets), its curatorial
  throughput (how much it reshares) and its effective influence (how far
  its acts alter downstream activity) are different quantities, and
  influence is proportional to neither of the first two; in a linear
  branching approximation, with W_ij the delivery from j to i, e_i the
  chance that i meets a delivered item before it expires and q_i(x) its
  chance of resharing x, the matrix M_ij = W_ij e_i q_i(x) gives the
  expected reshares at i per reshare at j, its spectral radius decides
  whether reshares of x grow or decay, and since q depends on x a node can
  be influential for one class of content and not another
version: 1
role: thesis
warrant: interpretive
defeated_if: >-
  A showing that effective influence across a network is predicted as
  well by nodes' resharing volume as by their place in the propagation
  matrix; or that influence measured on one class of content predicts it
  on every other.
tags:
- network-science
- probabilistic-modeling
- social-science
date: '2026-11-28'
line:
- distributed-agency
- formal-apparatus
rests_on:
- CLAIM-272
- CLAIM-1517
summary: >-
  A28 §5 of the exchange "Explain Questions Answer Game" (ChatGPT,
  2026-11-28), on the owner's U16, reading [CLAIM-272](CLAIM-272.md) (equal action budgets
  do not equalize influence, from r/place) as "almost exactly the
  distinction we need between a node's interaction rate and its curatorial
  influence". A states the approximation's limits: "fixed background
  churn, independent propagation, negligible saturation and no
  deduplication effects." The linear algebra is standard; its use is A's.
  The wording is A's (ChatGPT, in the exchange "Explain Questions Answer Game"); adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1517 — Proposed, Deferred or new; held and new entries cited from the exchange "Explain Questions Answer Game" -->

# CLAIM-1505: Influence is content-relative and set by a propagation matrix, not by consumption or resharing volume

## The claim

A28 §5 (https://chatgpt.com/share/6b0b4302-d914-83ea-a591-77a10c9f6ff2):

| Quantity | What it measures |
|---|---|
| Consumption bandwidth | How much content a node encounters |
| Curatorial throughput | How much content a node reshares |
| Effective influence | How substantially those acts alter downstream activity |

"curatorial influence is not necessarily proportional to either of the first
two quantities. It can also arise through coordination and repeated secondary
circulation." With e_i(x) ≈ 1 − exp(−r_i/λ_i) ([CLAIM-1517](CLAIM-1517.md)), M_ij^(x) =
W_ij e_i(x) q_i(x), v_{t+1} = M v_t, and "the spectral radius ρ(M^(x))
characterizes whether the expected number of subsequent reshares grows or
decays". "It also suggests that influence may be **content-relative**."

## Notes on the formula

As written, e_i does not depend on x: r_i/λ_i belongs to the node, not the
item, so content-relativity comes from q_i(x) alone unless sampling
favours some content, which the owner's model allows (the chance of meeting
an item depends on the feed's state). ρ(M) is the supercritical threshold
that [CLAIM-1508](CLAIM-1508.md) needs.

## What it rests on

[CLAIM-272](CLAIM-272.md)'s coordination route (a member's plan directing others' actions) is
the case of a node with low throughput and high influence. The claim extends
it from coordination to recirculation.
