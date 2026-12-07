---
number: 2512
status: Proposed
formerly:
- THEORY-tmpxbtw0
promote_when: >-
  A reading of the work confirms that Dijkstra defines
  self-stabilization as convergence from any state to, and closure
  within, legitimate states under distributed control, and gives ring
  constructions with local rules that achieve it. Whether the account is
  right is not asserted.
title: 'A distributed system can return to legitimate states from any state by local rules alone'
statement: >-
  Dijkstra defines a distributed system as self-stabilizing when, from
  any initial state and whatever order its machines move in, it reaches
  a legitimate state in finitely many moves and stays among legitimate
  states thereafter, and shows by rings of machines each reading only
  its neighbour that such systems exist under purely local rules
version: 1
tags:
- software-engineering
- complex-systems
- control-theory
date: '2026-12-05'
source:
- LIT-3564
summary: >-
  Dijkstra, Self-stabilizing systems in spite of distributed control
  (1974). The account the record expects to draw from the work,
  attributed at the owner's direction of 2026-12-04 ("file anticipated
  readings from here forward. register the LITs deferred."). It is
  stated from the assistant's prior knowledge of the work. The work is
  unread, so the statement is unverified until read, and the record may
  build on it meanwhile: a claim resting on it carries its Proposed
  standing, and is a reason to read the work sooner (the owner,
  2026-12-02). The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---
<!-- inactive-ok-file: LIT-3564 — Deferred or Proposed; the unread source and the entries the expected account is read against -->

# THEORY-2512: A distributed system can return to legitimate states from any state by local rules alone

Dijkstra (1974), Communications of the ACM 17(11), 643-644, [LIT-3564](../literature.d/LIT-3564.md).

## The account, as expected

Dijkstra considers a ring of finite-state machines, each of which can see
only its own state and its neighbours', with a privilege that should
circulate so that exactly one machine holds it at a time. A system is
self-stabilizing if, started in any state, including states with many
privileges or none, it reaches a legitimate state in a finite number of
moves, and every move from a legitimate state leads to another. He shows
that this is achievable without any central controller, giving solutions
such as the ring in which each machine holds one of K states with K at least
the number of machines. The rules of each machine are fixed by the designer
and do not change; what recovers is the system's configuration. This is the
account the record expects to find. It is not quoted from the work, which is
unread.

## Bearing on the record

It gives independent support to [CLAIM-566](../claims.d/CLAIM-566.md): a self-stabilizing ring
regenerates its legitimate configuration after any disturbance of state, yet
produces none of the rules that make it do so, which are fixed from outside
by design; regeneration is achieved without closure. It is A's negative
control for organizational autonomy in the exchange.

It is also an instance of the construction behind [CLAIM-522](../claims.d/CLAIM-522.md): recovery from
every perturbation of state, with the maintaining law supplied rather than
produced, so that recovery alone does not locate where maintenance is
realized.

The lead removed this reading's `corroborates` edge to [CLAIM-566](../claims.d/CLAIM-566.md) on 2026-12-05: self-stabilization regenerates a legitimate state under rules fixed from outside, which is [CLAIM-566](../claims.d/CLAIM-566.md)'s regeneration without closure in another medium, so it is an analogy, and under the read-and-file skill an analogy gets a note and no edge (as [CLAIM-566](../claims.d/CLAIM-566.md)'s own dated note of 2026-12-05 says).

## What it does not show

That the work states it, until the work is read; whatever rests on it is as
provisional as it is.

Self-stabilization concerns the convergence of a configuration under fixed
transition rules; it says nothing about systems whose rules turn over, so it
supports [CLAIM-566](../claims.d/CLAIM-566.md) only on its side of regeneration without closure.
