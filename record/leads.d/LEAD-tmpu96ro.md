---
status: Open
title: 'Build the minimal feed model and probe it by intervention, holding response functions fixed before letting taste develop'
version: 1
stage: idea
method:
- formal
- empirical
tags:
- network-science
- emotion-and-affect
- complex-systems
date: '2026-11-28'
line:
- organizational-affect
- distributed-agency
advances:
- CLAIM-tmppiv05
- CLAIM-tmpwrata
- CLAIM-tmpdfttz
- CLAIM-tmpfk3w1
- CLAIM-tmpkgpxo
- QUESTION-063
- QUESTION-053
summary: >-
  The research programme A proposes four times in the exchange "Explain
  Questions Answer Game" (ChatGPT, 2026-11-28): A22 §17's agent-based
  regimes and interventions, A24 §12's counterfactual probes, A25 §5's
  "particularly good first experiment" (hold the receivers' response
  functions fixed and see what the network alone does to affect), and A28
  §13's ladder of extensions, each tied to held entries. A gives regimes,
  interventions and a ladder but no design; the assistant's first design
  below fixes the order and the comparisons. Stage idea. The programme's
  wording is A's (ChatGPT, in the exchange "Explain Questions Answer
  Game"), the design's the assistant's (Claude, in this session); adopting
  either is the owner's call.
---
<!-- inactive-ok-file: CLAIM-tmp6svtt CLAIM-tmpdfttz CLAIM-tmpfk3w1 CLAIM-tmpgu4gz CLAIM-tmpkgomx CLAIM-tmpkgpxo CLAIM-tmppiv05 CLAIM-tmpwrata — Proposed, Deferred or new; held and new entries cited from the exchange "Explain Questions Answer Game" -->

# LEAD-tmpu96ro: Build the minimal feed model and probe it by intervention, holding response functions fixed before letting taste develop

## What A proposes

- A22 §17 (https://chatgpt.com/share/6b0b4302-d914-83ea-a591-77a10c9f6ff2): regimes "Broadcast", "Reciprocal", "Developmental",
  "Engagement-optimized", "Appraisal-responsive", "Polycentric"; interventions
  "Withdraw the dominant hub", "Introduce a novel output class", "Perturb one
  community's ordering", "Equalize exposure", "Remove recommendation signals",
  "Change the reward metric", "Enable peripheral challenges"; and "compare
  networks that exhibit nearly identical consumption distributions before
  intervention".
- A24 §12: "Vary the communication while preserving the object", "Vary the
  object while preserving the recommendation", "Withdraw the curator's
  authority while preserving exposure", "Suppress communication between local
  communities". "A hub withdrawal experiment alone is insufficient."
- A25 §5: "we can hold the receiver's affective response function fixed and
  investigate how the network alone reorganizes affect."
- A28 §13: extensions in order (finite cache and sampling; selective
  recirculation; content-dependent response profiles; persistent updates to
  them; adaptive influence; self-maintaining community organization;
  platform-level optimization; provenance-preserving feeds), each mapped to
  held entries.

## A first design (the assistant)

1. **Stage 0, ecology only.** The owner's model ([CLAIM-tmppiv05](../claims.d/CLAIM-tmppiv05.md)) with A25's
   equations: fixed W, r, T, q_i(x) = Q(f(x)), K_i fixed. Measure the
   feed-conditioned profiles A_i(a) ([CLAIM-tmpwrata](../claims.d/CLAIM-tmpwrata.md)) under the four weightings
   of A25 §6. Check [CLAIM-tmp6svtt](../claims.d/CLAIM-tmp6svtt.md)'s skew and [CLAIM-tmpkgomx](../claims.d/CLAIM-tmpkgomx.md)'s bound against
   simulation, and the threshold ρ(M) of [CLAIM-tmpgu4gz](../claims.d/CLAIM-tmpgu4gz.md).
2. **Stage 1, matched pairs.** Generate pairs of networks with matched
   consumption distributions and different architectures (common drive only;
   reciprocal coupling; a maintained governance relation). Apply the
   interventions one at a time. The discriminating result for
   [CLAIM-tmpdfttz](../claims.d/CLAIM-tmpdfttz.md) is a difference after withdrawal, novelty or peripheral
   challenge that consumption did not predict; for [CLAIM-tmpfk3w1](../claims.d/CLAIM-tmpfk3w1.md), that
   suppressing between-community coupling separates what withdrawal does not.
3. **Stage 2, development.** Let q and K learn from encounters
   (A22's θ update), and probe each node's q across transformed content
   ([CLAIM-tmpkgpxo](../claims.d/CLAIM-tmpkgpxo.md)) before and after, to tell exposure change from taste
   change.

[THEORY-329](../theory.d/THEORY-329.md)'s anger-retweet association supplies one empirically grounded
Q(f(x)) for stage 0. Field data would replace simulation only at stage 1's
interventions, which platforms alone can run.
