---
number: 2429
status: Proposed
formerly:
- THEORY-tmp854r5
promote_when: >-
  A reading of the work confirms that Silver and colleagues show that a
  single self-play algorithm, in which search-improved move distributions
  and game outcomes train the next network, reaches superhuman play in
  chess, shogi and Go from the rules alone. Whether the account is right
  is not asserted.
title: 'One self-play algorithm, with search and a learned policy and value, reaches superhuman play in chess, shogi and Go from the rules alone'
short_label: "Superhuman by self-play"
statement: >-
  Silver and colleagues show that a single algorithm, AlphaZero, learning
  only from games against itself, reaches superhuman strength in chess,
  shogi and Go given only the rules: a network outputs move probabilities
  and a value, Monte Carlo tree search guided by it produces improved move
  distributions, and the search's move distributions and the games'
  outcomes become the network's next training targets
version: 1
tags:
- learning-theory
- game-theory
date: '2026-12-04'
source:
- LIT-3487
corroborates:
- CLAIM-1751
summary: >-
  Silver et al., AlphaZero (2018). The account the record expects to draw
  from the work, attributed at the owner's direction of 2026-12-04 ("file
  anticipated readings from here forward. register the LITs deferred. full
  readings takes too long with me copypasting like this."). It is stated
  from the assistant's prior knowledge of the work. The work is unread, so
  the statement is unverified until read, and the record may build on it
  meanwhile: a claim resting on it carries its Proposed standing, and is a
  reason to read the work sooner (the owner, 2026-12-02). The wording is
  the assistant's (Claude, in this session); adopting it is the owner's
  call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1751 — Proposed, Rejected or new; entries this filing cites as open -->

# THEORY-2429: One self-play algorithm, with search and a learned policy and value, reaches superhuman play in chess, shogi and Go from the rules alone

Silver et al., AlphaZero (2018).

## The account, as expected

Silver and colleagues show that a single algorithm, AlphaZero, learning only from games against itself, reaches superhuman strength in chess, shogi and Go given only the rules: a network outputs move probabilities and a value, Monte Carlo tree search guided by it produces improved move distributions, and the search's move distributions and the games' outcomes become the network's next training targets.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

It is the type of the endogenous curriculum in [CLAIM-1751](../claims.d/CLAIM-1751.md): the network that is learning plays the games it learns from, so what it has acquired fixes the positions it next meets. It is the setting of [LEAD-359](../leads.d/LEAD-359.md) and [LEAD-358](../leads.d/LEAD-358.md). Search improving on the raw policy is the trade between search and training compute in [THEORY-342](THEORY-342.md).

## What it does not show

That the work states it, until the work is read; whatever rests on it is as provisional as it is. It shows that the loop works, not that the learner models its own development. Its value head predicts game outcomes, not the consequences of training.
