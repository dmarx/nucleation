---
number: 2548
status: Proposed
formerly:
- THEORY-tmpc3kyj
promote_when: >-
  A reading of the work confirms that Krier conditions instrumental
  convergence on a persistent utility-maximizing agent with an open-ended
  action space, treats coherence arguments as yielding only local task
  consistency, and recasts what remains as a principal-agent problem of
  incompletely specified objectives, managed by restricting an agent's
  allowable action space and partitioning tasks across roles under least
  authority rather than by encoding a complete utility function. Whether
  the account is right is not asserted.
title: 'Instrumental convergence needs a persistent utility maximizer with an open-ended action space, and what remains is a principal-agent problem met by limiting authority'
short_label: "When AI goals converge"
statement: >-
  Krier argues that classical analyses of instrumental convergence hold
  only for a persistent, utility-maximizing agent operating over an
  open-ended action space, and that coherence arguments establish at most
  local task consistency, not a unified utility function over the world;
  that the convergent behaviours are therefore conditional on how agency,
  objectives, incentives, authority and opportunities for action are
  structured; and that what remains is a principal-agent problem of
  objectives too complex to specify and monitor completely, to be managed
  as law and organizations manage it, by restricting an agent's allowable
  action space and partitioning tasks across specialized roles, as the
  Principle of Least Authority does against ambient authority, not by
  encoding a complete utility function into a model's weights
version: 1
warrant: interpretive
defeated_if: >-
  A formal or empirical showing that systems trained to complete bounded
  tasks, without persistence across tasks and with narrowly attenuated
  permissions, still acquire and act on convergent instrumental goals
  (resource acquisition, resisting correction) across tasks; or a showing
  that restricting an agent's action space leaves the harm an incompletely
  specified objective does unchanged.
tags:
- agency
- economics
- philosophy-of-technology
date: '2026-12-05'
source:
- LIT-3580
extends:
- THEORY-2549
corroborates:
- CLAIM-1620
- CLAIM-1400
summary: >-
  Krier (2026), §4, read in full ([NOTE-2450](../notes.d/NOTE-2450.md)). The account is the
  author's; the wording is the reader's and the assistant's (Claude, in
  this session). This reading meets the promote_when; whether the record
  holds it is the owner's call ([ADR-161](../decisions.d/ADR-161.md)). It corroborates [CLAIM-1620](../claims.d/CLAIM-1620.md) and
  [CLAIM-1400](../claims.d/CLAIM-1400.md) by independent argument. It engages no formal power-seeking
  result, and its case on coherence rests on two blog posts.
---

<!-- pattern-ok-file: retired-citations CLAIM-1620, THEORY-2407, THEORY-2419, THEORY-1978 — Proposed; the claims it corroborates and the readings it is set beside -->

# THEORY-2548: Instrumental convergence needs a persistent utility maximizer with an open-ended action space, and what remains is a principal-agent problem met by limiting authority

## Source

Krier (2026), [LIT-3580](../literature.d/LIT-3580.md), §4 (pp.14–19), read in full in [NOTE-2450](../notes.d/NOTE-2450.md).

## What was argued

- **Conditions** (p.14). "classical analyses of instrumental convergence
  hold only insofar as a stack of specific theoretical conditions are
  met—assuming a persistent, utility-maximizing agent operating over an
  open-ended action space." The behaviours "are conditional, not an
  inevitable property of intelligence: they depend on how agency,
  objectives, incentives, authority, and opportunities for action are
  structured." He quotes Bostrom (2012) for the thesis he qualifies.
- **Map and territory** (§4.1, p.15). Modelling a system as a utility
  maximizer is an analytical choice, not a claim about its nature.
  Avoiding self-defeating errors within a bounded task "is a far cry from
  holding a persistent overarching preference ordering over the future of
  the world and can better be described as 'local task consistency'",
  after Shah (2018) and Byrnes (2026).
- **Relativized commitment** (p.14). After Cohen and Levesque, today's
  agents scope a goal to a prompt or session and defer when re-prompted,
  and harnesses enforce interrupts and resets.
- **Unstable preferences** (§4.2, p.16). Models lack Gintis's "sticky
  rankings over outcomes", so incentive schemes aimed at runtime instances
  are "unlikely to be effective"; incentives belong "aimed at the human
  principals" (p.17).
- **Principal-agent harnesses** (§4.4, p.18). "What we do have,
  functionally, are principal-agent problems", because "complex human
  objectives are hard to specify and monitor completely" (Hadfield-Menell
  and Hadfield's incomplete contracts). They are met not "by encoding a
  mathematically complete utility function into model weights" but by
  "managing discretion structurally": after Holmström and Milgrom, "restrict
  the agent's allowable action space and partition tasks across specialized
  roles"; with Miller's POLA, "rather than broad 'ambient authority' (like
  unrestricted network access), agents should be designed with narrowly
  attenuated permissions for the exact set of tasks at hand."

## What this does not say

- **Not that task-bounded agents pursue no bad subgoals.** He grants they
  "might still pursue useful-but-undesirable 'subgoals' such as
  circumventing restrictions" (p.14).
- **Not shown that the architecture prevents power-seeking.** "The modular
  architecture described in this paper prevents the development of strong
  power-seeking drives" (p.16) is asserted.
- **Not an engagement with formal results** on power-seeking; the
  coherence case rests on blog posts.
- **Not a claim about persistent agents**, for which he grants that the
  game-theoretic logic of incentives "makes sense" (pp.16–17).

## Bearing on the record

- **Corroborates [CLAIM-1620](../claims.d/CLAIM-1620.md)**: incomplete specification is met by managing
  discretion, not by granting it unrestricted.
- **Corroborates [CLAIM-1400](../claims.d/CLAIM-1400.md)**: the harm depends on the authority and
  opportunities for action an agent has, and restricting them is the
  remedy; Krier keeps objectives in his list, so the support is for reach
  as the lever, not for reach alone.
- **Qualifies [THEORY-2407](THEORY-2407.md) and [THEORY-2419](THEORY-2419.md)**, by conditioning the thesis
  rather than denying it. [THEORY-2403](THEORY-2403.md)'s diagnosis it shares; its remedy it
  replaces with structural limits. [THEORY-1978](THEORY-1978.md)'s substitute instruments
  are the ones it uses.

## Note of 2026-12-05: Drexler (2025), "The Resource Frame", read

Parallel, no edge ([THEORY-2561](THEORY-2561.md)). Drexler states the condition this account develops: convergence arguments assume a system that acts on final goals, and "Without that condition, convergence arguments don't follow". He does not recast the remainder as a principal-agent problem; Krier does. The wording is the assistant's (Claude, in this session).

<!-- pattern-ok-file: retired-citations THEORY-2561 — Proposed or Deferred; the Drexler reading and the entries this note names -->
