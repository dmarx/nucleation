---
number: 1512
status: Proposed
status_note: >-
  On 2026-11-29: <!-- pattern-ok-file: retired-citations TERM-177 — Proposed, Open or
  new; cited in the note of 2026-11-29 -->

  It uses TERM-197, whose rivalry with TERM-177 is unruled. Its last
  clause stands against CLAIM-1518's objection, which the owner has not
  answered: whether "the affect of this network" meant the affective
  environment or affect in the action-readiness sense.
formerly:
- CLAIM-tmppiv05
title: 'In a network of feeds, curation is resharing, a curator is a node with more influence, and affect follows the content likely to be met'
short_label: "Curation is resharing"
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
- TERM-197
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
  gave curators a role of their own. A25 formalized it ([CLAIM-1517](CLAIM-1517.md))
  and qualified its last clause ([CLAIM-1518](CLAIM-1518.md)). Filed in the owner's
  voice; adopting it is the owner's call.
complements:
- CLAIM-1532
---

<!-- pattern-ok-file: retired-citations CLAIM-1497, CLAIM-1517, CLAIM-1518 — Proposed, Deferred or new; held and new entries cited from the exchange "Explain Questions Answer Game" -->

# CLAIM-1512: In a network of feeds, curation is resharing, a curator is a node with more influence, and affect follows the content likely to be met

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

- Coverage and churn: [CLAIM-1517](CLAIM-1517.md).
- Exposure skew with no taste changing: [CLAIM-1497](CLAIM-1497.md), bounded under fresh
  supply by [CLAIM-1508](CLAIM-1508.md).
- The last clause, qualified: [CLAIM-1518](CLAIM-1518.md).
- The feed is the owner's cache, [TERM-197](../terms.d/TERM-197.md), as U17 later made explicit.
