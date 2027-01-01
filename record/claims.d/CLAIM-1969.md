---
number: 1969
status: Proposed
formerly:
- CLAIM-tmpq6a70
title: 'Written as a reaction network, the production-cycle condition is the self-replicable siphon and the RAF condition, and neither persistence theorem applies'
short_label: "Production cycle as RAF"
statement: >-
  Write the production model of the production-cycle result as a reaction
  network, each production edge a catalytic reaction and each capacity
  decaying: then the siphons are exactly the nonempty ancestor-closed sets
  of capacities when production vanishes only as every producer does (with
  production needing every producer, ancestor-closed sets are siphons and
  not conversely); every set is critical and drainable, since decay
  conserves nothing and can lower anything, so Angeli, De Leenheer and
  Sontag's and Deshpande and Gopalkrishnan's persistence conditions never
  hold; a minimal siphon is self-replicable exactly when it contains a
  production cycle; and the maximal RAF of the system that makes each
  capacity from food under its producers' catalysis is exactly the set of
  capacities with a cycle among their ancestors. The production-cycle
  result's necessary condition is thus the structural condition of both
  literatures, its extinction of acyclic architectures is a dynamic result
  neither proves, and its insufficiency of a cycle is the competition
  between draining and self-replication that Deshpande and Gopalkrishnan
  leave open
version: 1
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the proofs below: under "or" production, a siphon that is
  not ancestor-closed or an ancestor-closed set that is not a siphon; a
  minimal siphon containing a cycle that is not self-replicable, or one
  without a cycle that is; a translated system whose maximal RAF differs
  from the set of capacities with a cycle among their ancestors; or a
  network of this form with a positive conservation law. Not defeated by a
  different translation (production by consumption of the producer,
  separate catalyst species), which would be a different claim.
tags:
- mathematics
- complex-systems
- philosophy-of-biology
date: '2026-12-08'
line:
- formal-apparatus
- distributed-agency
complements:
- CLAIM-516
grounds:
- THEORY-2587
- THEORY-2617
- THEORY-2612
- CASE-476
bears_on:
- QUESTION-580
summary: >-
  Filed from [LEAD-399](../leads.d/LEAD-399.md)'s readings of Angeli, De Leenheer and Sontag
  ([LIT-3567](../literature.d/LIT-3567.md)), Deshpande and Gopalkrishnan ([LIT-3575](../literature.d/LIT-3575.md)) and Hordijk's
  restatement of the RAF algorithm ([LIT-3862](../literature.d/LIT-3862.md)), checking the
  correspondence the lead proposed (a siphon is an ancestor-closed set),
  which holds for "or" production and only one way for "and" production.
  It answers the lead's question for the two persistence papers: neither
  proves nor contradicts [CLAIM-516](CLAIM-516.md); both meet it at its necessary
  condition. Proofs below; checked numerically in [CASE-476](../cases.d/CASE-476.md). The
  wording is the assistant's (Claude, in this session); adopting it is the
  owner's call.
---
<!-- pattern-ok-file: retired-citations THEORY-2587, THEORY-2617, THEORY-2612 — Proposed; the readings whose definitions the claim applies -->

# CLAIM-1969: Written as a reaction network, the production-cycle condition is the self-replicable siphon and the RAF condition, and neither persistence theorem applies

## The translation

[CLAIM-516](CLAIM-516.md)'s capacities c₁, …, cₙ become species C₁, …, Cₙ. Production of
cᵢ by its parents j becomes, under **"or" production**, one catalytic
reaction C_j → C_j + C_i per edge, so that Pᵢ = Σⱼ kⱼᵢcⱼ vanishes only when
every parent does, which is [CLAIM-516](CLAIM-516.md)'s hypothesis read literally; under
**"and" production**, one reaction Σⱼ C_j → Σⱼ C_j + C_i, vanishing when
any parent does, which also meets it. Each capacity decays, C_i → 0. A
catalyst appears as both reactant and product, as in both papers'
formalisms.

## The results, with proofs

1. **Siphons are ancestor-closed sets ("or").** The reactions that produce
   Cᵢ are its production reactions, one per parent, each consuming (and
   returning) that parent; decay produces nothing. A set Z is a siphon
   ([THEORY-2587](../theory.d/THEORY-2587.md)) iff every reaction producing a member consumes a
   member, iff every parent of every member is in Z. Under "and"
   production the single reaction producing Cᵢ consumes all its parents, so
   Z is a siphon iff every member with a parent has some parent in Z;
   ancestor-closed sets qualify, and others may.
2. **No conservation law; everything critical and drainable.** A positive
   conservation law c needs cΓ = 0; the decay column of Cᵢ is −eᵢ, forcing
   cᵢ = 0 for every i. So the network is not conservative, every set is
   critical, and Angeli, De Leenheer and Sontag's Theorems 1 and 2 never
   apply. Decay reactions lower any chosen set, so every set is drainable,
   and Deshpande and Gopalkrishnan's Theorem 6.2 never applies
   ([THEORY-2617](../theory.d/THEORY-2617.md)).
3. **A minimal siphon is self-replicable iff it holds a cycle ("or").** With
   dilution, the production reaction of Cᵢ can fire whenever Cᵢ has a parent,
   adding eᵢ and returning the catalyst; nothing else raises Cᵢ. So a set is
   self-replicable iff every member has a parent. A minimal nonempty
   ancestor-closed set is a source strongly connected component; every
   member of it has a parent exactly when the component is not a single
   capacity without a self-loop, that is, when it contains a cycle.
4. **The maxRAF is the cycle-ancestry set.** Translate each capacity into a
   reaction f → cᵢ from the food f, catalysed by cᵢ's parents. The food's
   closure contains every cᵢ whatever the catalysis ([THEORY-2612](../theory.d/THEORY-2612.md)), so
   the RAF algorithm removes rᵢ exactly when none of cᵢ's parents' reactions
   remains, and returns the largest set in which every member has a parent
   in the set. Every capacity with a cycle among its ancestors has a parent
   with the same property (its cycle predecessor, or the next capacity back
   on a path from the cycle), so that set is never removed; and following
   parents backward inside any set where every member has one must, in a
   finite graph, close a cycle among each member's ancestors. So the maxRAF
   is exactly that set.
5. **What follows for [CLAIM-516](CLAIM-516.md).** [CLAIM-516](CLAIM-516.md)'s necessary condition, a cycle
   among the ancestors, is the RAF condition and, for minimal siphons,
   self-replicability. Its extinction of everything else is proved by
   [CLAIM-516](CLAIM-516.md) and by neither literature: Angeli, De Leenheer and Sontag prove
   only the converse direction (what vanishes is a siphon, so takes its
   producers along), and Deshpande and Gopalkrishnan prove no extinction
   at all. Its "a cycle is necessary and not sufficient" is their Remark
   6.4's open "competition between extinction and autocatalytic growth",
   settled in [CLAIM-516](CLAIM-516.md)'s class by a rate threshold ([CASE-189](../cases.d/CASE-189.md); the
   two-cycle of [CASE-476](../cases.d/CASE-476.md)).

## What it does not say

- That the translation is the only one. Production that consumes its
  producer, or catalysts written as separate species with bound
  intermediates (Blokhuis, Lacoste and Nghe's convention, [LIT-3570](../literature.d/LIT-3570.md)), gives
  other networks; and the record's open choice between mapping capacities
  onto species or onto catalysts ([LEAD-399](../leads.d/LEAD-399.md)) is not settled here.
- Anything about time-varying decay rates, which [CLAIM-516](CLAIM-516.md) allows and the
  reaction-network results do not.
- That RAF theory or siphon theory "proves" [CLAIM-516](CLAIM-516.md): they share its
  structure, not its dynamics.
