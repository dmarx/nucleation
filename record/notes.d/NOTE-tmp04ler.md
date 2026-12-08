---
status: Read
paper: LIT-3538
title: 'Brown and Vittadello (2025) — Studying organisational closure in biological systems with process-enablement graphs'
version: 1
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Read in full on 2026-12-08 for LEAD-393, from arXiv 2411.17012v2
    (14 March 2025, 25 pp.), https://arxiv.org/pdf/2411.17012, licence CC
    BY-SA, HTTP 200, no bot page. The arXiv version is titled "Studying
    self-organisation across the biosphere with process-enablement
    graphs"; it thanks two reviewers, so it is the revised text, but the
    BioSystems version of record (CC BY at Elsevier) was not seen and its
    wording may differ; the PubMed abstract (PMID 40935010, read through
    NCBI efetch) matches this text's content. Pages cited are the arXiv
    PDF's. Read §§1–5 and Appendix A (Theorems A.1–A.10) in full;
    figures read from their captions and the text that describes them.
date: '2026-12-08'
summary: >-
  Brown and Vittadello recast organisational closure as a property of a
  directed graph of processes and direct enablements: a graph is closed
  when every process is enabled by one and enables one, and strictly
  closed exactly when it is a cycle, a single self-loop included. Graph
  maps that carry cycles to cycles compare models of one system at
  different grains, and whether an autocatalytic set realises closure
  turns out to depend on the grain.
---
<!-- inactive-ok-file: THEORY-2471 THEORY-221 THEORY-2443 — Proposed readings this note sets the work against -->

# NOTE-tmp04ler: Brown and Vittadello (2025) — Studying organisational closure in biological systems with process-enablement graphs

## Contribution

A graph-theoretic formalism for organisational closure, built on
processes rather than constraints: the process-enablement graph
(pe-graph). It defines closure on the graph, classifies the strictly
closed graphs as the cycles, and introduces maps between graphs
(pe-graph homomorphisms and "homorheisms") that compare two models of
one system, such as an autopoietic and an (F, A)-system model of the
cell, by how their cycles correspond.

## Key insight

Closure is read off a directed graph, and a coarser model of the same
system is a graph map that may merge processes. A map that sends every
cycle to a cycle preserves closure; one that also lets every cycle of the
target be traced back reflects it. Whether a system "has closure" is
then a fact about a description at a grain, and the interesting object is
the family of descriptions and the maps between them.

## Assumptions

- **Processes and enablement.** A process is "an organised sequence of
  consecutive physicochemical changes" (Definition 2.1, p. 3). p enables q
  in a system S when "if p had not happened, then q would not be
  happening" (Definition 2.5, p. 4), a counterfactual relative to S;
  enablement is direct when the two interact over a common time interval
  (Definition 2.6, p. 4).
- **Static graphs.** A pe-graph is a connected directed graph of
  processes "occurring contemporaneously in a particular system S over a
  particular time interval τ" (Definition 3.1, p. 5). Loops are allowed,
  parallel edges are not. The paper says "the formalism presented in
  this paper is static, not dynamic" (p. 3).
- **No time scales and no constraints as a separate kind.** "constraints
  are themselves processes and therefore, systems that realise a closure
  of constraints can be considered as a special case of the more general
  set of systems that realise a closure of processes" (p. 2); "We also
  avoid the problem of constraints at one time scale becoming processes at
  another" (p. 2).

## Key results

- **Definition 3.2 (p. 6).** G "realises organisational closure if for
  each process p ∈ V(G) there exist processes q, r ∈ V(G) such that qp,
  pr ∈ E(G)"; G is strictly closed if closed and "no proper subgraph of G
  is closed". The definition is "modified from Definition 4 in Montévil
  and Mossio (2015)". Unlike that definition, q and r need not differ
  from p.
- **Theorem 3.3 (p. 6).** "If G is a closed pe-graph then it must contain
  a cycle." Proof: take a longest path; the in-neighbour of its first
  vertex must lie on it, closing a cycle.
- **Theorem 3.4 (p. 6).** "A pe-graph G is strictly closed if and only if
  it is a cycle." Since "a cycle of length 1 is a loop" (p. 5), a single
  process with a loop is strictly closed.
- **Theorem A.1 (p. 21).** G is closed iff every vertex lies on a cycle
  or on a directed path between two distinct cycles.
- **Loops are shorthand (§3.4, p. 9).** "we do not want a loop in a
  pe-graph to indicate that a process is directly enabling itself";
  a loop "should always indicate to the reader that the loop in question
  is really a finer-grained network of processes containing at least one
  cycle."
- **Preservation and reflection (Definitions 3.5–3.8, pp. 7–8; Theorems
  A.2–A.8).** A weak homomorphism preserves closure iff no cycle is sent
  to a single vertex without a loop (Theorem A.7); preserving and
  reflecting maps compose. A homorheism is a pe-graph homomorphism that
  also reflects closure; homorheisms are not symmetric.
- **Autopoiesis and (F, A)-systems (§§4.1–4.2, pp. 10–15).** There is no
  pe-graph homomorphism between the two cell models, since they partition
  the cell's processes differently; an intermediate five-process graph
  I_P has homorheisms onto both, so "FA and A3 model the same
  self-organising processes in the cell, but they each have a different
  focus" (p. 15).
- **Autocatalytic sets (§4.3, pp. 15–17).** Whether one reaction directly
  enables another "depends on the nature of molecule degradation and the
  rate constants": if an intermediate "degrades rapidly", the producing
  reaction enables the consuming one; if it "has been stockpiled", the
  enablement "could be undermined" (p. 15). Under high degradation, the
  RAF set's graph at the grain of single reactions, R1, "does not have a
  cycle, whilst R2 does" when two reactions are merged, which "demonstrates
  that organisational closure is partially perspective dependent" (p.
  16).

## Claims

| id | claim | strength | support |
|---|---|---|---|
| C1 | Every closed pe-graph contains a cycle, and the strictly closed ones are exactly the cycles | strong | Theorems 3.3, 3.4, proofs on p. 6 |
| C2 | Cycle-preserving and cycle-reflecting maps compose, so comparisons of models chain | strong | Theorems A.2–A.6 |
| C3 | Autopoiesis and (F, A)-systems describe the same cycles of the cell | moderate | an intermediate graph whose edges are argued one by one (pp. 23–25) |
| C4 | Whether an autocatalytic set realises closure depends on the grain of description | moderate | one RAF example under a high-degradation assumption (pp. 15–16) |

## Concepts

- **pe-graph** — a connected directed graph of contemporaneous processes
  in a system over an interval, with direct enablements as edges.
- **closed, strictly closed** — every vertex has an in-edge and an
  out-edge; and no proper subgraph is closed.
- **homorheism** — a pe-graph homomorphism (each process happens within
  its image) that preserves and reflects closure.

## Connections

It takes Montévil and Mossio's Definition 4 ([LIT-582](../literature.d/LIT-582.md)) as its model and
relaxes it, in two ways the authors name (processes for constraints, no
time scales) and one they do not (a vertex may enable itself, so the
"other" of Definition 4 is dropped). It uses Vittadello and Stumpf's
model-comparison programme and Hofmeyr's (F, A)-systems ([LIT-3577](../literature.d/LIT-3577.md)),
which the record holds Deferred. It cites Cusimano and Sterner (2020) for
perspective dependence, which it reads as an advantage rather than a
failure of objectivity.

## Bearing on the record

- **[CLAIM-516](../claims.d/CLAIM-516.md) (production-cycle result).** Theorem 3.3 is the static,
  combinatorial core of the claim's induction: a finite graph in which
  every vertex has a parent contains a cycle, equivalently an acyclic
  graph has a vertex without parents. The paper has no dynamics, no
  turnover and no decay, so it neither proves nor generalizes
  [CLAIM-516](../claims.d/CLAIM-516.md)'s dynamical result, which is what the claim adds. Its RAF
  example does make the claim's turnover hypothesis visible from the
  other side: a reaction enables another only if the intermediate
  degrades, as d₀ > 0 requires, and a stockpiled intermediate removes the
  edge.
- **[CLAIM-395](../claims.d/CLAIM-395.md) (two members, one slow and one fast dependence).** The
  paper's closure is weaker in exactly the respects [CLAIM-395](../claims.d/CLAIM-395.md) uses. It
  admits a one-vertex loop as strictly closed (Theorem 3.4) and has no
  time scales, so neither part 1 nor part 2 of [CLAIM-395](../claims.d/CLAIM-395.md) holds for it.
  That is not a contradiction: [CLAIM-395](../claims.d/CLAIM-395.md) is stated for Montévil and
  Mossio's definition, and the paper reads a loop as shorthand for an
  unpacked graph with a cycle (p. 9), which under Montévil and Mossio's
  definition would have at least two members. The step in [CLAIM-395](../claims.d/CLAIM-395.md)'s
  proof that iterating a generator map on a finite set returns to a cycle
  is Theorem 3.3's argument in another form.
- **[QUESTION-580](../questions.d/QUESTION-580.md) (catalytic and organizational closure).** The RAF
  example is a collectively autocatalytic set whose graph, at the grain of
  single reactions, has no cycle and so fails the paper's closure, while a
  coarser graph has one. It answers the question only for closure of
  processes and only relative to a grain; it does not test Montévil and
  Mossio's closure of constraints.
- **[QUESTION-086](../questions.d/QUESTION-086.md) (telling self-maintained from externally maintained).**
  The paper's edge test is the counterfactual removal of a process (p. 4),
  the intervention [QUESTION-086](../questions.d/QUESTION-086.md) asks to go beyond. Two models of one system
  can differ in their cycles (R1 and R2), which makes a verdict of closure
  relative to the model, as Segura's viability modality does ([THEORY-2443](../theory.d/THEORY-2443.md)).
- **[THEORY-221](../theory.d/THEORY-221.md) and [THEORY-2471](../theory.d/THEORY-2471.md).** The perspective dependence sits between
  them: a RAF set's loops need not show at every grain.

## Limitations

- Static: no account of how a cycle maintains anything over time, which is
  what [CLAIM-516](../claims.d/CLAIM-516.md) and Montévil and Mossio's time scales are about.
- Every edge rests on a counterfactual ("if p had not happened") that the
  paper asserts case by case from biological knowledge (pp. 23–25) and
  never tests.
- The relaxation that lets a single process close by a loop is made by
  stipulation of what a loop means (p. 9), not derived; read literally,
  Definition 3.2 counts any self-enabling process as closed.
- The perspective-dependence result rests on one example and on the
  high-degradation assumption of its footnote 1.
- The authors say it "does not demarcate living systems from non-living
  ones" (abstract).

## Open questions

A dynamic version, which the authors promise: how pe-graphs change, and
whether closure in a sequence of graphs tracks the emergence of life. For
the record, whether a pe-graph homomorphism can carry Montévil and
Mossio's time scales, so that a coarse-graining preserves both the cycle
and its slow and fast dependences.
