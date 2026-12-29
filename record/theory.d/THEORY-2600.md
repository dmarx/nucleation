---
number: 2600
status: Proposed
formerly:
- THEORY-tmpc3uo3
promote_when: >-
  An independent author uses process-enablement graphs, or graph maps that
  preserve and reflect cycles, to compare two models of one biological
  system and reaches a verdict on where closure is realised that the
  comparison could have reversed. The theorems themselves are proved in the
  source; what is unsettled is whether the formalism does the comparative
  work the title assigns it.
warrant: demonstrated
defeated_if: >-
  An error in Theorems 3.3 or 3.4 as stated (a closed pe-graph without a
  cycle, or a strictly closed pe-graph that is not a cycle), or a showing
  that the graph maps the paper defines do not compose. A result that
  closure of processes is the wrong notion of closure for organisms does
  not defeat the reading; it would bound it.
title: 'Organisational closure of processes is a property of process-enablement graphs, whose strictly closed subgraphs are their cycles'
short_label: "Closure as graph cycles"
statement: >-
  Brown and Vittadello define a process-enablement graph as a connected
  directed graph of contemporaneous processes in a system, with direct
  counterfactual enablements as edges; the graph is closed when every
  process is enabled by one and enables one, and strictly closed iff it is
  a cycle, a single loop included; graph maps that preserve and reflect
  cycles compose, compare models of one system at different grains, and
  show that whether an autocatalytic set realises closure depends on the
  grain
version: 1
tags:
- philosophy-of-biology
- mathematics
- complex-systems
date: '2026-12-08'
source:
- LIT-3538
bears_on:
- QUESTION-580
- QUESTION-086
summary: >-
  Brown and Vittadello (2025), read in [NOTE-2465](../notes.d/NOTE-2465.md) from the arXiv
  version. The graph theorems are proved; the comparative claims rest on
  edges argued case by case. It is weaker than Montévil and Mossio's
  closure in three ways: processes for constraints, no time scales, and a
  self-loop counts as closed. Filed by [LEAD-393](../leads.d/LEAD-393.md)'s run of 2026-12-08.
---

# THEORY-2600: Organisational closure of processes is a property of process-enablement graphs, whose strictly closed subgraphs are their cycles

## Source

Emmy Brown and Sean T. Vittadello (2025), "Studying organisational closure
in biological systems with process-enablement graphs", *BioSystems* 257,
105567, [LIT-3538](../literature.d/LIT-3538.md), read in [NOTE-2465](../notes.d/NOTE-2465.md).

## What was actually shown

Closure is defined on a directed graph of processes: every process has an
enabler and an enabled process in the graph (Definition 3.2). Every closed
graph contains a cycle (Theorem 3.3), and the strictly closed graphs, those
with no closed proper subgraph, are exactly the cycles (Theorem 3.4). A
cycle of length one, a loop, counts; the authors read a loop as shorthand
for an unpacked graph containing a cycle (§3.4). Maps that merge processes
and send each cycle to a cycle preserve closure; maps that also let every
target cycle be traced back reflect it; both compose. With them, an
autopoietic and an (F, A)-system model of the cell are shown to share their
cycles through an intermediate model, and a RAF autocatalytic set is shown
to have no cycle at the grain of single reactions and a cycle once two
reactions are merged.

What could have come out otherwise: the RAF graph at the finer grain could
have had a cycle, and the two cell models could have had no common
refinement.

## What this does not say

- **Nothing about persistence or time.** The graphs are static. That a
  cycle is necessary for closure here is a fact about graphs, not the
  dynamical result of [CLAIM-516](../claims.d/CLAIM-516.md), that capacities without a productive cycle
  among their ancestors decay.
- **Not Montévil and Mossio's closure.** It drops constraints as a separate
  kind, time scales, and the requirement that the enabler be another member,
  so the two-member and slow-and-fast results of [CLAIM-395](../claims.d/CLAIM-395.md) do not hold in
  it.
- **Not that closure is subjective.** The perspective dependence is
  dependence on the grain of a model; each edge still claims "a genuine
  lawlike dependency that could be investigated" (p. 7).
