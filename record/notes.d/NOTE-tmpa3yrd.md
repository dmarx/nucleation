---
status: Read
paper: LIT-tmpr8yno
title: 'Kildall — A unified approach to global program optimization'
version: 1
history:
- version: 1
  date: '2026-12-13'
  note: >-
    Read in full by a delegated reader for LEAD-tmp7hpp8: sections 1-9,
    Appendix A (a trace of Algorithm A) and Appendix B (the proof of
    Theorem 2); the reference list skimmed. Copy: Calhoun, the Naval
    Postgraduate School's DSpace repository, item hdl:10945/42162, file
    Kildall_A_unified_approach_1973.pdf (14 pp.: a cover sheet and printed
    pages 194-206), fetched from
    https://calhoun.nps.edu/server/api/core/bitstreams/54e90734-ceb5-4f4f-94f6-83e51cd2da73/content.
    The item page is a script-only shell, so the repository's documented
    DSpace REST interface was the route (ADR-101): pid/find on the handle,
    then the item's bundles, then the bitstream. Rights, from the item
    record: "This publication is a work of the U.S. Government as defined
    in Title 17, United States Code, Section 101. Copyright protection is
    not available for this work in the United States." The publisher's
    PDF at https://dl.acm.org/doi/pdf/10.1145/512927.512945 was not
    fetched: this session's permission system refused the request
    ("Unauthorized Access") on 2026-12-13, and it was not worked around.
    The scan's text layer garbles some formulas (meet signs, subscripts);
    the quotes below are from prose that extracted cleanly. Liveness and
    dead-code elimination were read beside it in Pfenning and Platzer's
    course notes (LIT-tmpqzqcl, NOTE-tmp2lth6; ADR-114).
date: '2026-12-13'
summary: >-
  Kildall's general frame for global program analysis: a local
  "optimizing function" per straight-line block, a finite meet-semilattice
  of facts, and a worklist iteration proved to halt, in any order, at the
  meet over all paths when the local function distributes over the meet.
  Read for [LEAD-tmp7hpp8](../leads.d/LEAD-tmp7hpp8.md) on the record's forgetting line ([QUESTION-552](../questions.d/QUESTION-552.md)):
  the closure [CLAIM-1389](../claims.d/CLAIM-1389.md) proposes, and liveness as what licenses
  discarding a value.
---
<!-- inactive-ok-file: ARG-tmpxrbrr — Proposed; readings and arguments of the forgetting lead (LEAD-tmp7hpp8), cited with their standing -->

<!-- inactive-ok-file: CLAIM-1389 CLAIM-1412 CLAIM-1403 CLAIM-1365 TERM-186 — Proposed; the forgetting line's claims and term this reading bears on -->

# NOTE-tmpa3yrd: Kildall — A unified approach to global program optimization

## Contribution

The separation of local from global: "the algorithm A allows one to
ignore the global analysis, and concentrate upon development of
straight-line code optimizing functions" (§3, p. 197). Any analysis whose
local step is a homomorphism over a finite meet-semilattice gets the
global answer, termination and independence from processing order.

## Key results

- **What may be assumed is what holds on every path** (§2, p. 195): "The
  intersection of the propagated constants determined for each path to N
  is then the set of constants which can be assumed for optimization
  purposes, since it is not known which of the paths will be taken at
  execution-time." The path-by-path procedure "is not effective since the
  number of such paths may have no finite bound".
- **The frame** (§3, p. 196): the pools and the meet "define a finite
  meet-semilattice"; the optimizing function "must have the homomorphism
  property", f(N, x ∧ y) = f(N, x) ∧ f(N, y).
- **Termination** (Theorem 1, p. 197): pools only shrink and "the lattice
  is finite", so step A5 runs at most n · h(P') times, h the longest chain;
  for constant propagation "no worse than n²".
- **Correctness** (Theorem 2, p. 197; proof, Appendix B): the final pool
  at each node equals the meet over all paths from the entry.
- **Order-free** (Corollary 1, p. 197): the final pool is "uniquely
  determined, independent of the order of choice"; so elements of the
  worklist "can be processed in parallel".
- **Liveness** (§6, p. 200): "A variable v is live at a node N if v could
  possibly be referenced in an expression subsequent to node N. The
  variable v is dead otherwise." Live-expression analysis "requires the
  analysis to proceed from the end of the program toward the beginning",
  on the reversed graph, with "the set union operation" as the meet (p.
  201). At an assignment to d, "d and all expressions containing d become
  dead expressions" (f3, p. 201).
- **Displacement by distance to next use** (§6, p. 201): "whenever all
  registers are busy and contain live expressions, the register containing
  the live expression with the largest distance to its occurrence is
  displaced."
- **Unreachable code** (§7, p. 201): "Any nodes of N which do not appear
  in column N cannot be reached from an entry node, and can be eliminated
  from the program graph."
- **The analysis prunes its own state by liveness** (§8, p. 202): "The
  expressions which appear in a partition are limited to the live
  expressions at the point the partition is generated. The use of live
  expression analysis before common subexpression elimination will
  generally reduce partition size and improve the convergence rate".
- **An open problem** (§6, p. 200): "No complete solution to the global
  register allocation problem is known by the author at this time"
  (Chaitin's paper, [LIT-tmpf5bts](../literature.d/LIT-tmpf5bts.md), takes it up).

## Assumptions

A finite program graph with every node reachable from an entry; a finite
semilattice; a local function with the homomorphism property; branches
uninterpreted, so the answer is the meet over syntactic paths, infeasible
ones included.

## Concepts

- **optimizing pool**: the set of facts assumed at a node.
- **optimizing function**: what one node does to a pool.
- **meet-semilattice**, with a zero and an added unit element.
- **Algorithm A**: the worklist iteration.
- **live / dead**: could or could not be referenced later on some path.
- **minimum distance analysis**: live expressions with their distance to
  the next occurrence.

## Bearing on the record

- **[CLAIM-1389](../claims.d/CLAIM-1389.md)** (requirements join over uses, to a fixed point):
  supports and qualifies. Theorems 1-2 and Corollary 1 are the
  propagation the claim proposes, in another lattice: finite, terminating,
  order-free. But equality with the requirement carried along each chain
  of uses needs the local rule to distribute over the join, which is more
  than the monotonicity [CLAIM-1389](../claims.d/CLAIM-1389.md)'s body relies on (monotonicity gives a
  least fixed point, not equality with the path-wise answer). Argued in
  [ARG-tmpxrbrr](../arguments.d/ARG-tmpxrbrr.md).
- **[CLAIM-1412](../claims.d/CLAIM-1412.md)** (liveness relative to roots): supports. Liveness here is
  relative to declared entries and exits and conservative by
  construction ("could possibly be referenced"); the one deletion the
  paper licenses is what no entry reaches. It says nothing of the claim's
  graph-invisible livenesses. The self-feeding case is the supplement's
  ([NOTE-tmp2lth6](NOTE-tmp2lth6.md)).
- **[CLAIM-1403](../claims.d/CLAIM-1403.md)** (tier priced by recovery, not frequency): parallel. The
  register-displacement rule chooses by when an item is next needed, not
  how often, and counts every reload alike: the case of the claim with
  constant recovery cost. The record holds the paging literature this
  rule belongs to: [THEORY-338](../theory.d/THEORY-338.md) (Sleator and Tarjan) states the bound for
  online rules against the offline optimum MIN; Kildall's distance is
  static, computed before execution, which is how a compiler can use an
  offline rule. The paper cites no paging work.
- **[CLAIM-1365](../claims.d/CLAIM-1365.md)** and **[TERM-186](../terms.d/TERM-186.md)**: parallel. A displaced register's value
  stays live and correct in memory: availability changed, standing not.
- **[CLAIM-1427](../claims.d/CLAIM-1427.md)** (correction-safe condensation): parallel. Common
  subexpression pools are partitions into classes "known to have
  equivalent values"; the meet intersects classes, so two expressions stay
  merged only if equivalent on every path. No minimality result is
  stated.
- **[CLAIM-1440](../claims.d/CLAIM-1440.md)** (keeping costs retrieval): a weak parallel. §8 prunes the
  analysis's own working state to live expressions because size slows
  every later pass.
- **[LEAD-315](../leads.d/LEAD-315.md)** (dry-run retention diagnostic): supports its design.
  Analysis kept apart from transformation, a worklist that may run in any
  order and in parallel, and unreachability from declared entries as the
  one outright candidate.
- **[QUESTION-552](../questions.d/QUESTION-552.md)**: background; a dated note there.
- **Crafting Interpreters** ([NOTE-tmp4rk7n](NOTE-tmp4rk7n.md)): parallel. Nystrom's
  resolving once what does not depend on runtime is a static analysis
  that must hold on every path; his reachability as "a conservative
  stand-in for future use" is the heap's version of "could possibly be
  referenced".

## Limitations

- The answer is conservative over syntactic paths; the paper does not
  discuss the precision lost to infeasible paths.
- The homomorphism property is assumed and asserted for the paper's
  functions, with proofs for f1 and f2 deferred to Kildall's 1972
  technical report; no case where it fails is given.
- Register allocation is left open; the distance rule is one sentence,
  not evaluated.
- No cost of the analysis itself beyond the n · h bound.
