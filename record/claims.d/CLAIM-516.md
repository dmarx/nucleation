---
number: 516
status: Active
formerly:
- CLAIM-tmpczfpk
title: 'Persistent capacities need a production cycle'
statement: >-
  Where every constraint capacity turns over at a positive rate and is
  produced only by others, with no basal production and production vanishing
  as its producers do, capacities whose production graph is acyclic all
  decay to zero: a capacity that persists needs a productive cycle among its
  ancestors, and removing a feedback edge set extinguishes every capacity; a
  cycle is necessary and not sufficient, and a one-member cycle is not
  closure
version: 1
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the induction, or a system meeting the stated hypotheses
  (continuous production that vanishes uniformly as its producers go to
  zero, no basal production, turnover rates bounded below by d₀ > 0) whose
  production graph is acyclic and in which some capacity does not tend to
  zero.
tags:
- philosophy-of-biology
- mathematics
- complex-systems
date: '2026-10-31'
line:
- distributed-agency
- formal-apparatus
works:
- governance-of-becoming
- from-obstruction-to-reorganization
uses:
- TERM-070
complements:
- CLAIM-395
- CLAIM-566
- CLAIM-597
- CLAIM-604
grounds:
- 'CASE-189'
summary: >-
  From A10 §1 and §5A of the exchange "Analyze nucleation concepts"
  (2026-10-31), after the owner's "try to progress the theoretical
  program". The proof was rechecked by the reader of U7–U10. It is known in
  substance from autocatalytic-set theory, as A10 said. What it adds to the
  record is the boundary with closure: the necessary cycle may be a
  self-loop, and a self-loop is not closure in [TERM-070](../terms.d/TERM-070.md)'s sense or
  [CLAIM-395](CLAIM-395.md)'s, which need two or more constraints.
---

# CLAIM-516: Persistent capacities need a production cycle

## The claim

Let constraint capacities cᵢ ≥ 0 evolve as ċᵢ = Pᵢ(c) − dᵢ(t)cᵢ, with
dᵢ(t) ≥ d₀ > 0, Pᵢ continuous, depending only on the capacities that
produce cᵢ (its parents in the production graph), and Pᵢ → 0 uniformly
as those parents go to zero. There is no basal production.

**Acyclic graphs go extinct.** Order the capacities topologically. A
capacity with no parents has ċᵢ ≤ −d₀cᵢ and decays exponentially. If all
of cᵢ's parents tend to zero, Pᵢ eventually falls below any ε, so
lim sup cᵢ ≤ ε/d₀ for every ε, and cᵢ → 0. By induction every capacity
tends to zero.

**Ancestry.** A capacity's ancestors form a forward-closed set, so the
same argument applied to them shows: if none of a capacity's ancestors
lies on a cycle, it tends to zero. A capacity that does not decay has a
productive cycle among its ancestors. Removing a feedback edge set, so
that the graph becomes acyclic, extinguishes every capacity, provided
the knockout leaves each Pᵢ vanishing as its remaining parents do.

## What it does not say

- **That a cycle suffices.** The two-constraint model of [CASE-189](../cases.d/CASE-189.md) has a
  cycle and goes extinct from small seeds and above a damage threshold.
- **That the cycle is closure.** A self-loop, a capacity producing itself,
  satisfies the necessary condition. Closure in [TERM-070](../terms.d/TERM-070.md)'s sense, and in
  [CLAIM-395](CLAIM-395.md)'s, needs at least two mutually dependent constraints, and
  [CASE-161](../cases.d/CASE-161.md) shows a self-dependent production rule does not regenerate a
  zeroed rule. The theorem's necessary condition is weaker than closure.
- **Anything about systems with basal production or an outside supply.**
  An exogenous source keeps an acyclic graph alive; that is the
  externally maintained case.
- **That real chemistry decays to zero.** The hypothesis of no basal
  production and decay to zero is the limit of infinite affinity, with
  irreversible decay. Under local detailed balance the decay c ⇌ W has a
  back reaction, and with any waste present the capacities of an acyclic
  graph relax to (d′/d)[W], not to zero. The proof and the warrant stand
  for the stated hypotheses.
- **That the production cycle is a stoichiometric cycle.** The graph is one
  of catalytic influence. Catalysts cancel out of the stoichiometric
  matrix, so a cycle of mutual catalytic production is not a cycle in the
  reaction network's kernel; steady currents run on fuel-to-waste cycles
  ([THEORY-1248](../theory.d/THEORY-1248.md)). Mossio, Montévil and Longo's closure likewise needs
  another member, and their hydrological cycle is a cycle of processes that
  is not closure ([LIT-1888](../literature.d/LIT-1888.md)).

## Note of 2026-12-08: the reaction-network persistence and autocatalysis literature, read for [LEAD-399](../leads.d/LEAD-399.md)

[LEAD-399](../leads.d/LEAD-399.md) read Angeli, De Leenheer and Sontag ([LIT-3567](../literature.d/LIT-3567.md), [NOTE-tmpy5u9i](../notes.d/NOTE-tmpy5u9i.md)),
Deshpande and Gopalkrishnan ([LIT-3575](../literature.d/LIT-3575.md), [NOTE-tmp20goq](../notes.d/NOTE-tmp20goq.md)), Blokhuis, Lacoste and
Nghe ([LIT-3570](../literature.d/LIT-3570.md), [NOTE-tmp7mn5f](../notes.d/NOTE-tmp7mn5f.md)) and, for Hordijk and Steel ([LIT-3552](../literature.d/LIT-3552.md),
Unfetched), Hordijk's 2023 restatement of the RAF algorithm ([LIT-tmprh06x](../literature.d/LIT-tmprh06x.md),
[NOTE-tmpqhuwn](../notes.d/NOTE-tmpqhuwn.md)). None proves this claim, and none contradicts it.

- **Structure, not dynamics.** Written as a reaction network (one catalytic
  reaction per production edge, decay per capacity), the claim's
  ancestor-closed sets are exactly the siphons, its necessary cycle is
  exactly a self-replicable minimal siphon and exactly the maximal RAF of
  the translated system ([CLAIM-tmpq6a70](CLAIM-tmpq6a70.md), proved there and checked in
  [CASE-tmpo6hrx](../cases.d/CASE-tmpo6hrx.md)). Neither persistence theorem applies, since decay
  conserves nothing and drains everything; and no paper proves the
  extinction of what has no cycle among its ancestors. Angeli, De Leenheer
  and Sontag prove the converse direction: what vanishes at a limit point
  is a siphon, so takes its producers with it. [ARG-tmpm6r3x](../arguments.d/ARG-tmpm6r3x.md), Rejected,
  records that the literature does not prove the claim. The summary's
  "known in substance from autocatalytic-set theory" is right about the
  structure, not the dynamics.
- **"Necessary and not sufficient"** is Deshpande and Gopalkrishnan's open
  "competition between extinction and autocatalytic growth" (Remark 6.4),
  and is corroborated from a stochastic model by Blokhuis, Lacoste and
  Nghe, whose cores all contain a cycle and survive only when production
  beats degradation ([THEORY-tmpxaahf](../theory.d/THEORY-tmpxaahf.md), [ARG-tmpby9ai](../arguments.d/ARG-tmpby9ai.md)).
- **The last clause** (a one-member cycle is not closure) is not tested by
  the five autocatalytic core types, as [LEAD-399](../leads.d/LEAD-399.md) hoped: under their
  convention no core has a self-loop, a self-catalysing species being a
  two-species cycle with its bound intermediate, which is not a second
  constraint. On the RAF side, a reaction catalysed by its own product is a
  RAF, so catalytic closure admits the one-member cycle the clause excludes
  ([CLAIM-tmptl3mq](CLAIM-tmptl3mq.md)).

No status change.
