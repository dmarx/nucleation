---
status: Proposed
title: 'In a network of feeds, curation is resharing, a curator is a node with more influence, and affect follows the content likely to be met'
statement: >-
  In a network whose members meet content through a feed, a cache of what
  their position has received over a window of time, the chance that a
  node interacts with an item depends on the feed's state and on the rate
  at which the node samples it, so a node can sit where content churns
  fast and engage with little of it; curation is then simply which of the
  content it met a node chooses to reshare, a curator is distinguished
  from other nodes only by having more influence, and the network's
  affect can be characterized as a function of the properties of the
  content likely to be encountered at a given time
version: 1
role: thesis
warrant: interpretive
defeated_if: >-
  A showing that the network's affective dynamics cannot be reproduced by
  such a model without giving curators a resharing rule or kind of
  communication that ordinary nodes lack; or, for the last clause, two
  positions with the same distribution of likely content whose
  occupants' affect differs systematically for reasons of position alone.
tags:
- network-science
- emotion-and-affect
- information-retrieval
date: '2026-11-28'
line:
- organizational-affect
- distributed-agency
uses:
- TERM-tmpe1umo
summary: >-
  The owner's, at U14 of the exchange "Explain Questions Answer Game"
  (ChatGPT, 2026-11-28): "let's simplify our model slightly ...
  members of the network encounter content through their "feed", which is
  effectively a cache ... The curatorial activity is then simply what
  content they choose to reshare ... What distinguishes a curator from any
  other node is just that they have more influence in the network than
  most other nodes. the affect of this network then can probably be
  characterized as a function of the properties of the content that we are
  likely to encounter at any given time." It replaces A22's model, which
  gave curators a role of their own. A25 formalized it ([CLAIM-tmptpeh3](CLAIM-tmptpeh3.md))
  and qualified its last clause ([CLAIM-tmpwrata](CLAIM-tmpwrata.md)). Filed in the owner's
  voice; adopting it is the owner's call.
complements:
- CLAIM-tmpg35rg
---

<!-- inactive-ok-file: CLAIM-tmp6svtt CLAIM-tmpkgomx CLAIM-tmptpeh3 CLAIM-tmpwrata TERM-tmpe1umo — Proposed, Deferred or new; held and new entries cited from the exchange "Explain Questions Answer Game" -->

# CLAIM-tmppiv05: In a network of feeds, curation is resharing, a curator is a node with more influence, and affect follows the content likely to be met

## The claim

The owner, U14 (https://chatgpt.com/share/6b0b4302-d914-83ea-a591-77a10c9f6ff2), verbatim: "consider any abstract item of content.
members of the network encounter content through their "feed", which is
effectively a cache of information their position in the network has
encountered over some time window. the likelihood of a particular node to
interact with content is conditioned on the state of their feed and the rate
at which that node interacts with their feed, so a node can occupy a position
in the network where content churns rapidly while only engaging with a small
fraction of the content that passes through that position of the network
because of the rate at which they interact with their feed. The curatorial
activity is then simply what content they choose to reshare from the content
they have observed. What distinguishes a curator from any other node is just
that they have more influence in the network than most other nodes. the
affect of this network then can probably be characterized as a function of
the properties of the content that we are likely to encounter at any given
time"

## A's formalization (A25 §3, A's)

s_i(x,t) = r_i p_i(x,t) q_i(x,t) is node i's rate of resharing x (sampling
rate, chance of meeting x per sample, chance of resharing on meeting it), and
λ_i(x,t) = u_i(x,t) + Σ_j W_ij s_j(x,t) its incoming rate. "This is
essentially the entire curatorial policy in your simplified model." A25:
"Curation is an ordinary activity of network participation; curatorial
authority is a consequence of the distribution of influence", and, in the
record's vocabulary, "this establishes influence or potentially conferral,
but not necessarily granted authority" ([TERM-103](../terms.d/TERM-103.md), [TERM-101](../terms.d/TERM-101.md)).

## What follows from it on the record

- Coverage and churn: [CLAIM-tmptpeh3](CLAIM-tmptpeh3.md).
- Exposure skew with no taste changing: [CLAIM-tmp6svtt](CLAIM-tmp6svtt.md), bounded under fresh
  supply by [CLAIM-tmpkgomx](CLAIM-tmpkgomx.md).
- The last clause, qualified: [CLAIM-tmpwrata](CLAIM-tmpwrata.md).
- The feed is the owner's cache, [TERM-tmpe1umo](../terms.d/TERM-tmpe1umo.md), as U17 later made explicit.

## Note of 2026-11-29: what holds it back

<!-- inactive-ok-file: TERM-177 — Proposed, Open or new; cited in the note of 2026-11-29 -->

It uses [TERM-tmpe1umo](../terms.d/TERM-tmpe1umo.md), whose rivalry with [TERM-177](../terms.d/TERM-177.md) is unruled. Its last
clause stands against [CLAIM-tmpwrata](CLAIM-tmpwrata.md)'s objection, which the owner has not
answered: whether "the affect of this network" meant the affective
environment or affect in the action-readiness sense.
