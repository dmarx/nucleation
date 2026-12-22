---
number: 2678
status: Proposed
formerly:
- THEORY-tmpyuype
promote_when: >-
  A reading of a later treatment of dataflow analysis (a textbook chapter
  or survey) confirms that Kildall's worklist algorithm, over a finite
  meet-semilattice with a local function that distributes over the meet,
  halts in any processing order at the meet over all paths, and that
  live-expression analysis is an instance of it run backward with union.
  Whether distributivity holds for any particular analysis is not asked.
title: 'A global program analysis is a local rule closed over all paths, exact when the rule distributes over the meet'
statement: >-
  Kildall builds global program analysis from a local function giving
  what one straight-line block does to a set of facts: over a finite
  meet-semilattice, with a local function that distributes over the meet,
  a worklist iteration halts, in any processing order, at the meet over
  every path from the entry of the facts each path guarantees, which
  covers constant propagation, common subexpressions and, run backward
  with union, the live expressions whose absence licenses discarding a
  value
version: 1
warrant: demonstrated
defeated_if: >-
  A counterexample within the paper's own conditions (a finite
  semilattice and a local function with the homomorphism property) on
  which Algorithm A halts at pools other than the meet over all paths, or
  at different pools for different processing orders; or a showing that
  the paper's proof of Theorem 2 uses a premise it does not state.
tags:
- software-engineering
- mathematics
date: '2026-12-13'
source:
- LIT-4189
bears_on:
- QUESTION-552
corroborates:
- CLAIM-1389
summary: >-
  Kildall (POPL 1973; [NOTE-2573](../notes.d/NOTE-2573.md)): the dataflow frame, local rule plus
  global closure, with termination, correctness against all paths and
  order independence proved. Read for the forgetting line: the closure
  [CLAIM-1389](../claims.d/CLAIM-1389.md) proposes, exact only under distributivity ([ARG-338](../arguments.d/ARG-338.md)),
  and liveness as what licenses discarding a value.
---
<!-- pattern-ok-file: retired-citations ARG-338 — Proposed; readings and arguments of the forgetting lead, cited with their standing -->
<!-- pattern-ok-file: retired-citations CLAIM-1365, CLAIM-1403, CLAIM-1412 — not in force; entries this reading runs parallel to, moved here from their dated notes in the sweep of 2026-12-21 -->

<!-- pattern-ok-file: retired-citations CLAIM-1389 — Proposed; the claim this reading corroborates and qualifies -->

# THEORY-2678: A global program analysis is a local rule closed over all paths, exact when the rule distributes over the meet

## The account

Kildall ([LIT-4189](../literature.d/LIT-4189.md)). The facts that may be assumed at a point are
those that hold "no matter which flow of control occurs" (§2): the meet
over every path from the entry. Paths are unbounded, so Algorithm A keeps
an approximate pool per node and reprocesses a node only when its pool
shrinks. Over a finite meet-semilattice with a homomorphic local function
it halts (Theorem 1), equals the all-paths meet (Theorem 2), and does not
depend on processing order (Corollary 1). Live expressions are the same
algorithm on the reversed graph with union: "A variable v is live at a
node N if v could possibly be referenced in an expression subsequent to
node N. The variable v is dead otherwise" (§6, p. 200).

## Evidence

Proofs in the paper (Theorems 1-2, Appendix B) and worked tables (Tables
I-III, Appendix A). Read in [NOTE-2573](../notes.d/NOTE-2573.md).

## What it bears on

[QUESTION-552](../questions.d/QUESTION-552.md): the form a checkable rule could take, a local rule with a
mechanical closure. [CLAIM-1389](../claims.d/CLAIM-1389.md): corroborates the propagation to a fixed
point, and qualifies what it computes ([ARG-338](../arguments.d/ARG-338.md)).

## Parallels

- [CLAIM-1412](../claims.d/CLAIM-1412.md): liveness is relative to declared entries and exits and conservative by construction: "A variable v is live at a node N if v could possibly be referenced in an expression subsequent to node N" (§6, p. 200). The only deletion the paper licenses is of a node that no entry reaches. Background.
- [CLAIM-1403](../claims.d/CLAIM-1403.md): Kildall displaces "the register containing the live expression with the largest distance to its occurrence" (§6, p. 201), a rule by when an item is next needed, not how often, with every reload costing the same: the claim's case with constant recovery cost. The record's paging readings ([THEORY-338](THEORY-338.md)) hold the bound such rules are measured against.
- [CLAIM-1427](../claims.d/CLAIM-1427.md): common-subexpression pools are partitions into classes "known to have equivalent values" (§4, p. 198), and the meet keeps two expressions merged only if they agree on every path; no minimality result is stated.
- [CLAIM-1365](../claims.d/CLAIM-1365.md): a parallel: a displaced register's value stays live and correct in memory, its availability changed and its standing not.
