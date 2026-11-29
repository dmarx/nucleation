---
status: Proposed
title: 'Curatorial favour compounds across scales and generations with no taste changing'
statement: >-
  When each curator an item passes through multiplies the relative odds of
  encountering it by its own favour, the odds compound as the product of
  the favours across the curators in sequence, and when content of one
  class is reshared more often after an encounter than another the odds
  for a cohort of that content grow by the ratio of resharing
  probabilities at every generation; so several modest curatorial biases,
  or one persistent resharing bias, can produce extreme skews of exposure
  while nobody's consummatory preferences change
version: 1
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the computation; or a showing that the multiplicative model
  misdescribes sequential curation in a way that removes the compounding,
  as when later curators renormalize against what earlier ones favoured.
  That fresh supply bounds the odds in a feed's stationary composition
  narrows the second clause and does not defeat it (CLAIM-tmpkgomx).
tags:
- network-science
- probabilistic-modeling
- emotion-and-affect
date: '2026-11-28'
line:
- organizational-affect
- distributed-agency
complements:
- CLAIM-655
- CLAIM-658
summary: >-
  A22 §5, A25 §7 and A26 §9 of the exchange "Explain Questions Answer Game"
  (ChatGPT, 2026-11-28): "extremely skewed exposure distributions can
  emerge without any corresponding change in the consummatory preferences
  of the population", and in the owner's feed model of U14 "every
  generation of recirculation doubles the odds of encountering X relative
  to Y" when X is twice as likely to be reshared. The record held the same
  result for measured demand ([CLAIM-655](CLAIM-655.md), [CLAIM-658](CLAIM-658.md): demand moves with no
  taste changing); not for curation across scales or recirculation. The
  arithmetic was checked by the assistant (Claude, in this session). The wording is A's (ChatGPT, in the exchange "Explain Questions Answer Game"); adopting it is the owner's call.
---
<!-- inactive-ok-file: CLAIM-655 CLAIM-658 CLAIM-tmpkgomx CLAIM-tmppiv05 — Proposed, Deferred or new; held and new entries cited from the exchange "Explain Questions Answer Game" -->

# CLAIM-tmp6svtt: Curatorial favour compounds across scales and generations with no taste changing

## The claim

A22 §5 (https://chatgpt.com/share/6b0b4302-d914-83ea-a591-77a10c9f6ff2): with p(x) the chance of selecting x and w_i(x) curator i's
preferential weight, p_i(x) = w_i(x)p(x)/Σ_y w_i(y)p(y), and through k curators
in sequence, "under a simplified multiplicative model", p_{1:k}(x) ∝
p(x)∏_ℓ w_ℓ(x). "Several modest curatorial biases can compound into
overwhelming cultural visibility." A26 §9, in the owner's feed model
([CLAIM-tmppiv05](CLAIM-tmppiv05.md)): p_t(X)/p_t(Y) = (p_0(X)/p_0(Y))(q_X/q_Y)^t. "There is no
requirement that anybody's preference changes during this process" (A25 §7).

## The check

The assistant recomputed A22's widget: from even odds, favours 3, 2 and 2 give
shares of encountering X of 0.75, 0.857 and 0.923, a combined odds multiplier
of 12, as A22 shows. With two classes, reweighting by w multiplies the odds by
w exactly, so the product rule is exact for the odds and not an
approximation.

## What it adds to the held entries

[CLAIM-655](CLAIM-655.md) and [CLAIM-658](CLAIM-658.md) move a measured preference by reweighting who is
counted. Here the population and its tastes are fixed and what moves is
which items reach them, by curation and recirculation. The two are the same
lesson on different weights: an aggregate read off activity can change with
no member changing.

## Where it stops

The geometric law is for a cohort of content followed through t generations
of resharing. A feed that keeps receiving fresh content settles at a bounded
ratio unless a class is supercritical ([CLAIM-tmpkgomx](CLAIM-tmpkgomx.md), the assistant's).

## Note of 2026-11-29: filed with its concessions

<!-- inactive-ok-file: CLAIM-tmpkgomx — Proposed, Open or new; cited in the note of 2026-11-29 -->

Filed with CLAIM-tmpkgomx's objection already in its text: the geometric
growth of the odds is stated for a cohort of content followed through t
generations, and its defeat condition records that fresh supply bounds the
stationary odds, which narrows the second clause without defeating it.
