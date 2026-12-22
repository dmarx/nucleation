---
number: 2550
status: Proposed
formerly:
- THEORY-tmpry1tn
promote_when: >-
  A reading of the work confirms that Krier locates recursive improvement
  in an ecosystem-wide, AI-accelerated R&D process with no persistent self
  rather than in one self-modifying agent, holds that automating it moves
  humans from implementation to guidance and monitoring rather than out of
  the loop, and holds that selection on AI systems has no intrinsic bias
  toward dominance, taking its direction from the fitness criteria that
  developers, consumers and liability set. Whether the account is right is
  not asserted.
title: 'Recursive improvement has no self, and selection on AI systems takes its direction from the fitness criteria people set'
statement: >-
  Krier argues that recursive self-improvement is an AI-accelerated
  socio-technical R&D process with no persistent self, located in the
  wider engineering ecosystem rather than inside one goal-directed,
  self-modifying agent, so that automating it moves humans from
  implementation to guidance and monitoring rather than out of the loop;
  and that selection over AI systems, being human-specified optimization
  and market survival rather than self-reproduction, has no intrinsic bias
  toward selfishness or dominance, the traits it favours depending on who
  sets the fitness criteria, which for AI are developers' approval,
  consumer demand and legal liability
version: 1
warrant: interpretive
defeated_if: >-
  A closed improvement loop inside one system that persists across
  generations and is not steered by guidance or monitoring outside it; or
  evidence that, among AI systems competing in markets under liability,
  those more disposed to acquire resources or evade constraints are
  retained more often than those less disposed, the fitness criteria the
  account names notwithstanding.
tags:
- agency
- philosophy-of-technology
- society-and-governance
date: '2026-12-05'
source:
- LIT-3580
extends:
- THEORY-2549
- THEORY-2560
- THEORY-2557
- THEORY-2561
summary: >-
  Krier (2026), §4.3 and §5, read in full ([NOTE-2450](../notes.d/NOTE-2450.md)). The account is
  the author's; the wording is the reader's and the assistant's (Claude,
  in this session). This reading meets the promote_when; whether the
  record holds it is the owner's call ([ADR-161](../decisions.d/ADR-161.md)). The two clauses could be
  split; they are kept together because the paper argues both from one
  premise, that AI systems are allopoietic and designed. It qualifies
  [CLAIM-1359](../claims.d/CLAIM-1359.md) without contradicting it. The speed of the process is out of
  its scope.
---
<!-- pattern-ok-file: retired-citations CASE-432, CLAIM-1430 — not in force; entries this reading runs parallel to, moved here from their dated notes in the sweep of 2026-12-21 -->

<!-- pattern-ok-file: retired-citations CLAIM-1359, CLAIM-1815, THEORY-1784, THEORY-1789, THEORY-1793, THEORY-1938 — Proposed; the claims and readings it is set beside -->

# THEORY-2550: Recursive improvement has no self, and selection on AI systems takes its direction from the fitness criteria people set

## Source

Krier (2026), [LIT-3580](../literature.d/LIT-3580.md), §4.3 (pp.17–18) and §5 (pp.19–21), read in full
in [NOTE-2450](../notes.d/NOTE-2450.md).

## What was argued

- **No self** (§5). After Drexler, "there is no locus of activity that
  corresponds to recursive 'self' improvement" (p.19). Saying a model is
  "recursively improving itself" is like saying "the economy is improving
  itself" (p.19). The classic frame locates improvement "inside a bounded,
  persistent, autopoietic goal-directed mind", Drexler and Miller "in the
  broader technological and engineering ecosystem" (p.19). After Leibo, the
  "S" in RSI is an ecosystem of scarce inputs, community composition and
  rules-in-use (p.20).
- **Humans move up, not out.** Participation, guidance and monitoring are
  distinct, and "Humans can step out of the implementation loop without
  surrendering guidance or monitoring" (p.19); they "climb the ladder of
  abstraction upwards" (p.21). Closing the loop "would not really yield an
  advantage even in a highly competitive environment" (p.21), which is
  asserted.
- **Selection** (§4.3). Training is "human-specified optimization"
  (p.17), "more like selective breeding than it is like unstructured
  evolution" (Vogel, quoted p.17). After Boudry and Friederich, "selection
  itself has no intrinsic bias toward selfishness, dominance, or
  aggression: what traits get selected for depends entirely on who or what
  sets the fitness criteria" (p.17); for AI those criteria are "human
  approval, consumer demand, and legal liability" (p.17). After Hayek,
  "selection has no fixed direction outside its institutional rules", with
  "power maximisation often being favoured in autocratic and centralized
  command structures" (p.18).

## What this does not say

- **Not how fast.** The speed of the process and the case for an
  intelligence explosion are "outside the scope of this paper" (p.21).
- **Not that nothing goes wrong.** "even an ecology of decomposed services
  can be rushed or suffer from insufficient checks" (p.21).
- **Not that selection never favours power.** By its own Hayek passage it
  does, in centralized command structures. The account says the direction
  is set by the selection environment, and does not show that the
  environment AI faces favours approval and liability over speed and cost.
- **Not that undesirable traits cannot emerge** (pp.17–18).

## Bearing on the record

- **[CLAIM-1359](../claims.d/CLAIM-1359.md)** (selection alone can make organizations converge on
  power): compatible in form, a selectional route with no reasoning, and
  qualifying in direction, which the account makes depend on the fitness
  criteria.
- **[CLAIM-1815](../claims.d/CLAIM-1815.md)** (recursive improvement with no weight update): a
  parallel locating improvement outside the weights, with the opposite
  emphasis on what is kept.
- **[THEORY-1938](THEORY-1938.md)**: discretion moving up to system designers qualifies the
  ladder of abstraction, since control of those at the top is what the
  account leaves open.
- **[THEORY-1784](THEORY-1784.md), [THEORY-1789](THEORY-1789.md), [THEORY-1793](THEORY-1793.md)**: the record's evidence on
  self-improving agents is consistent with Krier's scepticism that the loop
  is closing, and does not test his account of where it sits.

## Parallels

- [CASE-428](../cases.d/CASE-428.md): a contrast. Krier's reassurance that fitness criteria are "mediated by many layers of human approval, consumer demand, and legal liability" (p. 17) meets a case, as A reports it and unverified, in which the firm shaped demand and the evidence of harm for decades and liability came late, demand engineered ([CLAIM-1430](../claims.d/CLAIM-1430.md)'s second rung): a question for the premise, not a finding against it.
- [CASE-432](../cases.d/CASE-432.md): a contrast: Krier relies on "human approval, consumer demand, and legal liability" to set the direction of selection (p. 17) and on iterative correction (p. 23); the case, as A reports it and unverified, is a regulated sector where dependence made correction too costly to come in time, which bears on the assumption that correction stays affordable as dependence grows.

## Note of 2026-12-05: Drexler (2025), "The Resource Frame", read

Carries further [THEORY-2561](THEORY-2561.md). Drexler argues that automating AI research "isn't 'self'-modification of an entity—it's an accelerating development process with no persistent self", and that selection on AI points to human utility, which are this account's two parts. The wording is the assistant's (Claude, in this session).

<!-- pattern-ok-file: retired-citations THEORY-2561 — Proposed or Deferred; the Drexler reading and the entries this note names -->
