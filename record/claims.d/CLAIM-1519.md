---
number: 1519
status: Proposed
formerly:
- CLAIM-tmpx4y6g
title: "Curation distributes confirmation feedback, one perspective's judgement selecting another's evidence"
short_label: "Curated feeds confirm"
statement: >-
  A node's feed is its local observational apparatus for the wider network
  and is not a neutral sample of it: what reaches the node's position is
  filtered by other nodes' curation, and what the node meets of that is
  filtered again by its own bounded sampling; so the evidence-selection
  that drives confirmation feedback can be realized partly outside the
  observer, one perspective's judgement reorganizing another's
  observational environment, and confirmation feedback becomes a property
  of the network and not only an individual bias
version: 1
role: thesis
warrant: interpretive
defeated_if: >-
  A showing that in a curated network each node's evidence, conditional
  on its own interpretation, is independent of its neighbours'
  interpretations, so that no judgement reaches another's sampling; or a
  model in which distributed selection never produces the lock-in that
  individual selection does.
tags:
- network-science
- epistemology
- cognition
date: '2026-11-28'
line:
- distributed-agency
- formal-apparatus
rests_on:
- CLAIM-1324
- CLAIM-341
- CLAIM-342
summary: >-
  A25 §9 and A28 §8 of the exchange "Explain Questions Answer Game"
  (ChatGPT, 2026-11-28). A25 §9 names the two filters, "Curatorial
  filtering" and "Resource-bounded sampling"; A28 §8 reads [CLAIM-1324](CLAIM-1324.md)
  (confirmation feedback makes the unbiased state unstable) and [CLAIM-341](CLAIM-341.md)
  (the lucid loop runs judgement to observation) onto the network: "The
  local observer's evidence-selection mechanism is partly realized outside
  the observer." A says "The threshold from [CLAIM-1324](CLAIM-1324.md) does not
  automatically carry over"; the assistant's [CLAIM-1495](CLAIM-1495.md) derives it.
  [CLAIM-342](CLAIM-342.md) (unselected evidence, not action, stops lock-in) says what
  would break the loop. The wording is A's (ChatGPT, in the exchange "Explain Questions Answer Game"); adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1495 — Proposed, Deferred or new; held and new entries cited from the exchange "Explain Questions Answer Game" -->

# CLAIM-1519: Curation distributes confirmation feedback, one perspective's judgement selecting another's evidence

## The claim

A25 §9 (https://chatgpt.com/share/6b0b4302-d914-83ea-a591-77a10c9f6ff2): "A node's feed is effectively its local observational apparatus
for the activity of the wider network. But that apparatus is not a neutral
sample of network activity. It is constructed through the selective
consumption and recirculation policies of other nodes", p_i(x,t) ≠ D_G(x,t).
Two filters: "**Curatorial filtering:** Which content reaches the
individual's position?" and "**Resource-bounded sampling:** Which of that
content does the individual actually encounter?"

A28 §8: "An individual need not deliberately select evidence consistent with
their own beliefs. The curatorial activity of neighboring nodes may already
have transformed the available sample. ... In our network setting, one
perspective's judgment reorganizes another perspective's observational
environment. The recursive circuit is therefore distributed across network
nodes."

## Against the held entries

A28 states [CLAIM-1324](CLAIM-1324.md)'s model correctly: sampling tilted as q(y | ℓ) ∝
p(y)exp(kℓy), and with decay the unbiased state unstable when ak exceeds the
decay ([CLAIM-1324](CLAIM-1324.md) has the threshold κ = λ/a). [CLAIM-341](CLAIM-341.md) is the loop, here
split across nodes. [CLAIM-342](CLAIM-342.md) gives the remedy in the network form: evidence
whose arrival does not pass through the interpretations it tests, which in a
feed network is content whose delivery does not depend on neighbours'
readings.

## The threshold

Derived by the assistant in [CLAIM-1495](CLAIM-1495.md): with each node's sample tilted by
its neighbours' log odds through an influence matrix A, the unbiased state is
unstable when ak·ρ(A) exceeds the decay, which is [CLAIM-1324](CLAIM-1324.md)'s threshold when
A's rows sum to one; weakly coupled communities can then hold opposite
readings stably.
