---
number: 1517
status: Proposed
formerly:
- CLAIM-tmptpeh3
title: "A feed's coverage is its sampling rate over its arrival rate, so a better-connected position can see less of what reaches it"
short_label: "Central nodes see less"
statement: >-
  If content arrives in a node's feed at rate λ, each item stays for a
  time T, and the node samples the feed at Poisson rate r taking one item
  uniformly from the about λT present, an item is met before it expires
  with probability about 1 − exp(−r/λ); the coverage ρ = r/λ, consumption
  relative to churn, does not depend on T, so a node whose connections
  raise λ while r stays fixed meets a smaller share of the content
  reaching its position, and occupying a central position does not make a
  node well informed about what passes through it
version: 1
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the derivation or the simulation; or a showing that in the
  stated model the probability depends on the retention time T.
  Sampling that is not uniform, or a feed that grows without bound,
  changes the formula and does not defeat it under its assumptions.
tags:
- probabilistic-modeling
- network-science
- information-retrieval
date: '2026-11-28'
line:
- organizational-affect
- formal-apparatus
rests_on:
- CLAIM-1512
summary: >-
  A25 §2 of the exchange "Explain Questions Answer Game" (ChatGPT,
  2026-11-28), formalizing the owner's U14 ("a node can occupy a position
  in the network where content churns rapidly while only engaging with a
  small fraction of the content"): "a node's connectivity could increase
  while the fraction of available content it encounters decreases. That
  is already an interesting resource-bounded result." Checked by the
  assistant (Claude, in this session), by derivation and simulation. The wording is A's (ChatGPT, in the exchange "Explain Questions Answer Game"); adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1498, CLAIM-1505 — Proposed, Deferred or new; held and new entries cited from the exchange "Explain Questions Answer Game" -->

# CLAIM-1517: A feed's coverage is its sampling rate over its arrival rate, so a better-connected position can see less of what reaches it

## The claim

A25 §2 (https://chatgpt.com/share/6b0b4302-d914-83ea-a591-77a10c9f6ff2): N_i = λ_i T_i items in a stationary feed; "Suppose the node
samples its feed at Poisson-distributed times and selects one item uniformly
at each interaction. Approximating the feed size as constant, the probability
that a particular item is encountered before expiring is P_i ≈ 1 −
exp(−r_i/λ_i)", with ρ_i = r_i/λ_i "the node's consumption rate relative to
its feed's churn rate".

## The check

Derivation: over an item's life T the node takes about rT samples, each
picking the item with chance 1/N = 1/(λT), so the expected number of times it
is picked is r/λ, and with Poisson sampling the chance of none is
exp(−r/λ). T cancels. Simulation (the assistant, python3 -I; arrivals and
samples Poisson, uniform choice among items present, items followed only well
inside the horizon): λ = 1, r = 0.5 gives 0.395 against 0.393; λ = 4, r =
0.5 gives 0.113 against 0.118; λ = 1, r = 2 gives 0.851 against 0.865. The
small excess of the formula at high r comes from sampling with replacement
of items already met.

## Its use

It is the owner's U14 point in a number: position fixes λ, attention fixes r.
A28 §5 builds on it the propagation matrix ([CLAIM-1505](CLAIM-1505.md)), and A28 §6 the
pressure toward cheap signals on nodes with small ρ ([CLAIM-1498](CLAIM-1498.md)).
