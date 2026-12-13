---
status: Read
paper: LIT-tmpf5bts
title: 'Chaitin — Register allocation and spilling via graph coloring'
version: 1
history:
- version: 1
  date: '2026-12-13'
  note: >-
    Read in full by a delegated reader for LEAD-tmp7hpp8: sections 1-6,
    the SETL appendix, and the PL/I appendix skimmed for structure. Copy:
    https://web.eecs.umich.edu/~mahlke/courses/583f18/reading/chaitin82.pdf,
    EECS 583 course readings at the University of Michigan (ADR-074), 8
    pp., printed pages 98-105, with the ACM permission notice. Also
    located and not read, a copy having been read: the same course's
    Winter 2023 folder (.../583w23/reading/chaitin82.pdf) and a Harvard
    CSCI E-95 copy of the 2004 SIGPLAN Notices reprint with Chaitin's
    retrospective. The copy names "G. J. Chaitin, IBM Research" and does
    not settle whether he is the Chaitin cited elsewhere in the record on
    randomness; no link is made.
date: '2026-12-13'
summary: >-
  Chaitin's graph-coloring register allocator with spilling: what leaves
  fast storage under a capacity limit, chosen by frequency-weighted
  recovery cost divided by the number of conflicts relieved, while every
  value stays correct. Read for [LEAD-tmp7hpp8](../leads.d/LEAD-tmp7hpp8.md) on the forgetting line
  ([QUESTION-552](../questions.d/QUESTION-552.md)).
---
<!-- inactive-ok-file: ARG-tmpx66c2 — Proposed; readings and arguments of the forgetting lead (LEAD-tmp7hpp8), cited with their standing -->

<!-- inactive-ok-file: CLAIM-1403 CLAIM-1365 CLAIM-1395 TERM-186 ARG-262 CLAIM-1389 CLAIM-1412 — Proposed; the forgetting line's entries this reading bears on -->

# NOTE-tmp7jf4l: Chaitin — Register allocation and spilling via graph coloring

## Contribution

Spilling (what to demote from registers to storage) is decided inside the
pass that decides register assignment, from the same graph, with a price
per item that combines what demoting it costs with how much demoting it
relieves.

## Key results

- **Interference from liveness** (§2, p. 99): "We must know which symbolic
  registers are live at each point in the IL program"; two registers
  "conflict or interfere, if they are ever live simultaneously, more
  precisely, if one of them is live at a definition point of the other.
  Thus a 32-coloring of the interference graph corresponds to a
  permissible register allocation".
- **Safe simplification** (§2, p. 99): "G is 32-colorable if and only if
  the reduced graph G' from which N and all its edges have been omitted is
  32-colorable. So our algorithm reduces the interference graph by
  throwing away all nodes of degree less than 32. This often cascades
  until the entire graph is thrown away"; its running time is "linear in
  the size of the graph; a full NP-complete algorithm for obtaining
  32-colorings is of course out of the question."
- **Spill when blocked** (§2, p. 99): "If the algorithm is blocked because
  all nodes are of high degree, it will pick a node to delete from the
  graph in order to unblock things"; "Deleting the node from the graph
  corresponds to making the decision that the computation which it
  represents will be spilled, that is, kept in storage rather than in a
  register."
- **Demotion is not deletion** (§5, p. 100): "Spilling a computation is
  not the same as eliminating its node from the graph, for it is still
  necessary to reload it at each use and to store it away at each
  definition point." After spill code is inserted the graph is rebuilt
  and coloring retried; "Convergence is usually quite rapid".
- **What to spill** (§5, p. 100): "we attempt to increase the execution
  time of the object program as little as possible"; when blocked, "it
  decides to spill that node, among those remaining, for which the cost of
  spilling it divided by its current degree is as small as possible."
- **The cost** (§5, p. 100): "the increase in execution time if it is
  spilled, which is approximately equal to the number of definition points
  plus the number of uses of that computation, where each definition and
  use is weighted by its estimated execution frequency"; it counts that
  "some computations can be redone instead of spilling and reloading
  them", and that spilling the source or target of a copy removes the
  copy: "In fact spilling a computation that can be recomputed and which
  is used as the source of a register copy operation can have negative
  cost!"
- **Spilling that cannot help** (§5, pp. 100-101): if a computation is
  local to a block "and if nothing goes dead between its definition and
  its last use, then spilling the computation cannot help to make the
  program colorable. We therefore set the cost of spilling this node to
  infinity."
- **Coalescing** (§2, p. 99): copy source and target are merged "only if
  these nodes do not interfere with each other".
- **Outcome** (§6, p. 101): "thousands of programs have been run through
  the compiler, and it is regularly bootstrapped through itself";
  allocation with spilling takes compile time "comparable with the more
  traditional optimization algorithms".

## Assumptions

32 uniform registers; one-cycle instructions; loop bodies weighted ten
times; a spilled value stored at every definition and reloaded at every
use; the graph after spilling approximated, not exact; liveness from
standard dataflow.

## Concepts

- **interference (conflict) graph**: symbolic registers, adjacent when
  live at once.
- **simplification**: removing nodes of degree below the register count.
- **spill / spill code**: keeping a computation in storage, with stores
  and reloads.
- **spill cost** and the **cost/degree** rule.
- **coalescing** (subsumption): merging non-interfering copy source and
  target.

## Bearing on the record

- **[CLAIM-1403](../claims.d/CLAIM-1403.md)** (tier priced by recovery): supports and qualifies. The
  demotion cost is frequency-weighted recovery work, lowered when the
  value "can be redone", the claim's reactivation term with reconstruction
  priced in; spill code is its transition term. But the rule divides by
  degree: what is demoted is the item whose demotion relieves the most
  contention per unit of recovery cost, a relational price, where the
  claim's J_e(k) prices each entry alone. Argued in [ARG-tmpx66c2](../arguments.d/ARG-tmpx66c2.md). Two cases
  the claim's sum lacks: never demote what cannot help (infinite cost),
  and demotion at negative cost. [THEORY-375](../theory.d/THEORY-375.md) (Dar et al.) found that none
  of the cache replacement values it compared "weighs what a region would
  cost to fetch again"; Chaitin's does.
- **[ARG-262](../arguments.d/ARG-262.md)** (pricing over the working corpus, not entry by entry):
  supports by analogy; cost/degree is a greedy rule for choosing the hot
  set, not each entry's tier. A dated note there.
- **[CLAIM-1365](../claims.d/CLAIM-1365.md)** (standing, availability, fidelity separate): supports.
  Spilling changes where a live value is kept, not whether it is computed
  or correct: "kept in storage rather than in a register", and "not the
  same as eliminating its node".
- **[TERM-186](../terms.d/TERM-186.md)** (availability tiers): parallel, two tiers, with a third
  option the term lacks: recompute instead of store.
- **[CLAIM-1395](../claims.d/CLAIM-1395.md)** (cooling leaves dependencies visible): parallel. A spilled
  value keeps a store at every definition and a reload at every use; the
  demoted item stays wired to everything that uses it.
- **[CLAIM-1594](../claims.d/CLAIM-1594.md)** (four grounds for keeping): parallel. Frequency-weighted
  reload cost prices the first ground, recurring economy; recomputation is
  the reconstruction the other grounds are priced against.
- **[CLAIM-1427](../claims.d/CLAIM-1427.md)**: parallel. Coalescing merges two registers only if they
  never interfere, a merge safe because no use tells them apart.
- **[CLAIM-1440](../claims.d/CLAIM-1440.md)**: a weak parallel. Keeping too much in the fast tier costs
  conflict, not bytes.
- **[QUESTION-552](../questions.d/QUESTION-552.md)**: the closest literal case of "what to cool" under a
  capacity limit; a dated note there.
- **[LEAD-315](../leads.d/LEAD-315.md)**: supports iterating analysis and transformation until
  stable, rebuilding after each change, and a cheap safe pass before any
  judgement; adds a `cool` ranking by recovery cost per conflict relieved,
  with "cannot help" entries excluded.
- **Crafting Interpreters** ([NOTE-tmp4rk7n](NOTE-tmp4rk7n.md)): parallel. Nystrom's upvalues
  move a live local from stack to heap behind one indirection, a demotion
  that keeps the value correct.
- Left out: [CLAIM-1389](../claims.d/CLAIM-1389.md) and [CLAIM-1412](../claims.d/CLAIM-1412.md). The paper takes liveness as input
  and never decides what may go; nothing to say beyond background.

## Limitations

- A progress report: no measurements beyond "thousands of programs" and
  compile time; no comparison of spill heuristics.
- The cost/degree rule is stated without argument.
- The rebuild loop has no stated bound.
- The SETL appendix's `decide_spills` (p. 103) picks the node of least
  cost, `cost(x) = min/{cost(y) : y ∈ n}`, not least cost divided by
  degree, and its `estimate_spill_costs` sums frequencies without the
  recomputation or copy adjustments; the text's rule is the paper's
  stated one.
- Frequency estimates are static (loop depth, times ten).
