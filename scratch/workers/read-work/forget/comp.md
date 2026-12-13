# Findings: compiler literature for LEAD-tmp7hpp8 (shard "comp")

Reader's findings for the filer (read-and-file, ADR-068). In progress.

## Copies located (2026-12-13)

- Kildall 1973 (LIT-tmpr8yno):
  - https://dl.acm.org/doi/pdf/10.1145/512927.512945 (publisher's PDF; the
    ACM DL). Not fetched: this session's permission system refused the
    request (auto-mode classifier, "Unauthorized Access"). Not worked around.
  - https://calhoun.nps.edu/server/api/core/bitstreams/54e90734-ceb5-4f4f-94f6-83e51cd2da73/content
    (Calhoun, the Naval Postgraduate School's DSpace repository, item
    hdl:10945/42162, file Kildall_A_unified_approach_1973.pdf, 14 pages).
    Institutional repository of the author's employer, reached through its
    documented DSpace REST interface (ADR-101) because the item page is a
    script-only shell. Rights field: "This publication is a work of the U.S.
    Government as defined in Title 17, United States Code, Section 101.
    Copyright protection is not available for this work in the United
    States." Fetched.
- Kildall supplement (ADR-114), course notes on liveness and dead-code
  elimination: Frank Pfenning and André Platzer, 15-411 Compiler Design
  (CMU, Fall 2013), Lecture 4 "Liveness Analysis" (11 pp.,
  https://www.cs.cmu.edu/~fp/courses/15411-f13/lectures/04-liveness.pdf) and
  Lecture 5 "Dataflow Analysis" (10 pp.,
  https://www.cs.cmu.edu/~fp/courses/15411-f13/lectures/05-dataflow.pdf),
  linked from the course schedule
  https://www.cs.cmu.edu/~fp/courses/15411-f13/schedule.html. Course page,
  lawful (ADR-074, ADR-113). Fetched.
- Weiser 1984 (LIT-tmpq1jm6):
  - https://se421-fall2018.github.io/resources/readings/WeiserStaticSlicing.pdf
    (the IEEE TSE article, 6 pp., under a course's readings folder, SE421
    Fall 2018). Course page (ADR-074). Fetched.
  - https://courses.cs.washington.edu/courses/cse503/11au/readings/weiser-slicing-icse81.pdf
    (the 1981 ICSE first version, UW CSE 503 readings). Not fetched: the
    address answered 302 to the University of Washington's Shibboleth
    login (a sign-in gate on the course folder), 2026-12-13; not a lawful
    open copy, not pursued. The 1984 text was read.
  - The IEEE Xplore copy (doi 10.1109/TSE.1984.5010248) not tried; paywalled
    publisher.
- Chaitin 1982 (LIT-tmpf5bts):
  - https://web.eecs.umich.edu/~mahlke/courses/583f18/reading/chaitin82.pdf
    (the SIGPLAN '82 paper, 8 pp., EECS 583 course readings, Michigan).
    Course page (ADR-074). Fetched.
  - Also located, not fetched (a copy was already read):
    https://web.eecs.umich.edu/~mahlke/courses/583w23/reading/chaitin82.pdf
    and a Harvard CSCI E-95 copy of the 2004 SIGPLAN Notices reprint with
    Chaitin's retrospective,
    https://cscie95.dce.harvard.edu/fall2023/Register%20Allocation%20and%20Spilling%20via%20Graph%20Coloring%20by%20Gregory%20Chaitin%20989393.989403.pdf

---

## Work 1: Kildall, "A unified approach to global program optimization" (LIT-tmpr8yno)

### Provenance

- Read: the Calhoun (Naval Postgraduate School) PDF above, 14 pp.: a
  repository cover sheet and the paper, printed pages 194-206. Format:
  scanned PDF with a text layer; extracted with pdftotext. Read whole:
  sections 1-9, Appendix A (trace of Algorithm A) and Appendix B (proof of
  Theorem 2); the reference list skimmed. Some formulas are garbled by the
  scan's text layer (meet signs, subscripts); quotes below are from prose
  that extracted cleanly.
- Metadata: author Gary A. Kildall, Computer Science Group, Naval
  Postgraduate School, Monterey. Pages 194-206 (from the copy). The copy
  carries no venue header; venue (POPL 1973) and the month rest on Crossref
  and OpenAlex, which the copy does not contradict. OpenAlex gives
  1973-01-01, Crossref 1973-10-01; the LIT's `published: 1973-10-01` is
  Crossref's and is not checked by the text. Correct the LIT's metadata
  only by adding `pages: 194-206` if the scheme carries it.

### Summary

Kildall gives one algorithm for "global" (whole-procedure, across branches)
analysis, parameterized by an "optimizing function" f that says what a
single straight-line node does to a "pool" of facts. The answer wanted at
a node is the meet, over every path from the entry to it, of f composed
along the path: the facts that hold "no matter which flow of control
occurs". Since paths are unbounded, Algorithm A iterates instead: keep an
approximate pool per node, meet in what predecessors send, reprocess a
node only when its pool shrinks. Over a finite meet-semilattice, with f a
homomorphism (f(N, x meet y) = f(N,x) meet f(N,y)), A halts (Theorem 1),
its answer equals the all-paths meet (Theorem 2), and the order nodes are
taken in does not matter (Corollary 1). Instances: constant propagation,
common subexpression elimination by partitions of expressions, redundant
register loads, and live expression analysis, run backward on the reversed
graph with union as the meet, with a "minimum distance" refinement used to
choose which register to empty.

### Contribution

The separation of local from global: "the algorithm A allows one to ignore
the global analysis, and concentrate upon development of straight-line code
optimizing functions" (§3). Any analysis whose local step is a lattice
homomorphism gets the global answer, termination and order-independence
for free.

### Key results

- **What may be assumed is what holds on every path** (§2, p. 195): "The
  intersection of the propagated constants determined for each path to N is
  then the set of constants which can be assumed for optimization purposes,
  since it is not known which of the paths will be taken at
  execution-time." The all-paths procedure "is not effective since the
  number of such paths may have no finite bound".
- **Lattice frame** (§3, p. 196): the pools and the meet "define a finite
  meet-semilattice"; the optimizing function "must have the homomorphism
  property".
- **Termination** (Theorem 1, p. 197): each pool only shrinks, "the lattice
  is finite", so step A5 runs finitely often; at most n * h(P') times, h the
  longest chain; for constant propagation "no worse than n^2".
- **Correctness** (Theorem 2, p. 197, proof Appendix B): the final pool at
  every node equals the meet over all paths. **Order-free** (Corollary 1):
  the result is "uniquely determined, independent of the order of choice";
  hence elements of L "can be processed in parallel".
- **Liveness defined** (§6, p. 200): "A variable v is live at a node N if v
  could possibly be referenced in an expression subsequent to node N. The
  variable v is dead otherwise." Live expression analysis "requires the
  analysis to proceed from the end of the program toward the beginning";
  run on the reversed graph, with "the set union operation" as the meet
  (p. 201).
- **Kill on redefinition** (f3, p. 201): at an assignment to d, "d and all
  expressions containing d become dead expressions"; each computation used
  at the node "becomes a live expression".
- **Displacement by distance to next use** (§6, p. 201): with "minimum
  distance analysis", "whenever all registers are busy and contain live
  expressions, the register containing the live expression with the largest
  distance to its occurrence is displaced."
- **Unreachable code** (§7, p. 201): "Any nodes of N which do not appear in
  column N cannot be reached from an entry node, and can be eliminated from
  the program graph."
- **Pruning the analysis's own state by liveness** (§8, p. 202): "The
  expressions which appear in a partition are limited to the live
  expressions at the point the partition is generated. The use of live
  expression analysis before common subexpression elimination will
  generally reduce partition size and improve the convergence rate". Pool
  information "may be discarded" when a node is reprocessed; output pools
  "need not be maintained during analysis".
- **An open problem named** (§6, p. 200): "No complete solution to the
  global register allocation problem is known by the author at this time";
  live/dead analysis will "aid" it (the problem LIT-tmpf5bts takes up).

### Assumptions

A finite program graph with every node reachable from an entry; a finite
semilattice; f a homomorphism over the meet; branches treated as
uninterpreted (any successor may be taken), so the answer is the meet over
syntactic paths, including infeasible ones. The paper does not itself
prove the homomorphism property for its constant-propagation function f;
for f1 and f2 it refers to Kildall's 1972 technical report ([33]).

### Concepts

Program graph; optimizing pool; optimizing function; meet, meet-semilattice,
zero and unit elements; homomorphism property; Algorithm A (worklist L);
live and dead variable; live expression; minimum distance analysis; value
numbers; structured partition.

### Verdict on the LIT's registered summary

"global dataflow analysis as a fixed point over a lattice, the frame in
which liveness analysis and dead-code elimination are stated": broadly
right, with two corrections. (1) Kildall states the answer as a meet over
all paths and proves his iteration reaches it; the term "fixed point" is
not his, though Algorithm A's stopping state is one. (2) The paper treats
live expressions (for register use), not dead-code elimination; it removes
only unreachable nodes. Dead-code elimination by liveness, and its limit,
come from the supplement below. Suggested summary: "Kildall (POPL 1973):
one worklist algorithm for global program analysis, parameterized by a
local 'optimizing function'; over a finite meet-semilattice with a
homomorphic function it halts, in any order, at the meet over all paths of
the facts each path guarantees. Instances: constant propagation, common
subexpressions, redundant loads, and backward live-expression analysis,
which also chooses the register to displace by distance to next use."

### Bearing on the entries

- **QUESTION-552** (what to cool, condense, erase): background, and
  partly supplies. It gives the form an answer "the record can apply and
  check" could take: a local rule per kind of entry (the optimizing
  function) and a mechanical global closure with termination and
  order-independence guaranteed when the local rule is monotone (here, a
  homomorphism). It answers none of the four sub-questions itself.
- **CLAIM-1389** (requirements join over uses, to a fixed point):
  **supports** its mechanism and **qualifies** its wording. The claim's
  "propagated over the relation graph to a fixed point", the finite lattice
  and the independence from evaluation order are Kildall's Theorems 1-2 and
  Corollary 1 in another lattice; the claim's textbook note (finite lattice,
  monotone propagation, least fixed point) is consistent with them. The
  qualification: Kildall's guarantee is that the iteration equals the
  path-wise answer only under the homomorphism (distributivity) property,
  which is stronger than monotonicity. CLAIM-1389 needs only "the least
  requirement the declared organization obliges", which monotonicity gives;
  if it also wants the computed requirement to equal "the requirement
  carried along each chain of uses, joined", it needs each edge's rule to
  distribute over joins. Kildall's liveness (backward, union as the combine)
  is the closest instance: what any later use may need is joined, which is
  CLAIM-1389's join over uses. Direction also **parallels**: retention
  flows from uses back to what is used, as liveness flows from uses back to
  definitions.
- **CLAIM-1412** (liveness relative to roots; review candidate not
  disposal): **supports** (with the supplement) and **parallels**.
  Kildall's liveness is relative to declared entry/exit points and is
  conservative by construction: live means "could possibly be referenced"
  later on some path. Unreachable nodes "can be eliminated", the one
  outright deletion the paper licenses, and it is reachability from entries,
  CLAIM-1412's root-relative tracing. It does not bear on the claim's three
  graph-invisible livenesses.
- **CLAIM-1440** (retention costs retrieval): **parallels**, weakly. §8
  prunes the analysis's own working state (partitions) to live expressions
  because size slows convergence: keeping dead material costs the work of
  every later pass, not storage.
- **CLAIM-1403** (tier priced by noise and recovery; reconstruction over
  frequency): **parallels** in one point and **bounds**. Kildall's register
  displacement rule (largest distance to next use goes first) is a
  displacement criterion by when the item is next needed, not by how often;
  it ignores the cost of reloading (all reloads cost alike), so it is the
  case of CLAIM-1403 with constant recovery cost. Reported for the filer:
  the paper does not name Belady or cite any paging literature.
- **CLAIM-1365** (standing, availability, fidelity separate): **parallels**.
  The paper separates what is true at a point (the pool, a matter of
  analysis) from where a value is held (register versus memory, a matter of
  allocation): register displacement moves a live value to slower storage
  without changing what is computed, which is cooling without retiring.
- **TERM-186** (availability, hot/warm/cold/purged): **parallels**. Register
  versus memory is a two-tier availability for values that remain live;
  dead values are the analogue of purged. No more than that.
- **CLAIM-1427** (condensation correction-safe iff no correction separates
  what it merges): **parallels**. Kildall's common subexpression pools are
  partitions of expressions into classes "known to have equivalent values",
  and the meet intersects classes: two expressions stay merged only if they
  are equivalent on every path. That is merging up to an equivalence that
  every path (CLAIM-1427: every correction sequence) respects, and an
  assignment splits classes (f1 step 4). The analogy is structural only;
  Kildall states no minimality result.
- **LEAD-315** (dry-run retention diagnostic): **supports** design choices.
  Analysis separated from transformation is Kildall's frame (the analysis
  produces pools; optimization consumes them); a worklist algorithm, order
  free and parallelizable (Corollary 1), is a direct implementation pattern
  for `luria gc trace`; unreachable-from-entry is the paper's one deletion.
- **Crafting Interpreters reading (NOTE-tmp4rk7n, THEORY-tmpnar6x)**:
  **background** and **parallels**. Nystrom's "resolve once what does not
  depend on runtime" is the use of a static analysis whose results must hold
  on every path; Kildall supplies the general frame that guarantees it.
  Nystrom's "Reachability as a conservative stand-in for future use" (ch.
  26) is the heap counterpart of Kildall's "could possibly be referenced".

### Contribution to a theory of productive forgetting

- **Criterion**: an item may be dropped from a point when no path from that
  point can use it (dead: not live); a node may be removed when no path from
  an entry reaches it. Among live items competing for fast storage, displace
  the one whose next use is furthest.
- **Cost counted**: execution time of store-fetch sequences (register
  loads); for the analysis itself, pool size and convergence rate (§8).
- **Guarantee**: soundness over all paths: a fact kept is one that holds
  whichever branch runs; termination and order independence (Theorems 1-2,
  Corollary 1) under a finite lattice and homomorphic local rules.
- **Failure guarded against**: using a fact that some execution path
  falsifies (dropping a value something may still read).

### Limitations

- Conservative over syntactic paths: infeasible paths count, so some dead
  items are kept live (the supplement gives an example). The paper does not
  discuss this loss of precision.
- The homomorphism property is assumed, and asserted for its functions
  with proofs deferred to [33]; the paper gives no case where it fails.
- Register allocation is left open (§6); the distance rule is stated in one
  sentence, without evaluation.
- No cost model for the analysis's own expense beyond the n * h bound.

### Candidate THEORY

Sentence: "Kildall shows that a global program analysis can be built from a
local rule for what one straight-line block does to a set of facts: over a
finite meet-semilattice with a local rule that distributes over the meet, a
worklist iteration halts, in any order, at the facts guaranteed on every
path from the entry, which covers constant propagation, common
subexpressions and, run backward with union, the live expressions whose
absence licenses discarding a value."

promote_when: "A reading of a later treatment of dataflow analysis (a
textbook or survey) confirms that Kildall's Algorithm A, under a finite
semilattice and a distributive local function, computes the meet over all
paths in any order, and that live-expression analysis is an instance of it
run backward with union."

---

## Supplement to Work 1: Pfenning and Platzer, 15-411 Lectures 4 and 5 (ADR-114)

Needs its own LIT and NOTE (the readings below quote and rely on it). Not
held: `grep -ril "15-411\|neededness"` finds nothing; the record's Pfenning
hits are type-theory papers (NOTE-2351).

### Provenance

CMU 15-411 Compiler Design, Fall 2013, lecture notes by Frank Pfenning and
André Platzer: Lecture 4, "Liveness Analysis", September 5, 2013 (11 pp.);
Lecture 5, "Dataflow Analysis", September 10, 2013 (10 pp.). PDFs on the
course site, linked from its schedule page. Both read whole.

### Summary

Liveness, stated as inference rules saturated to a fixed point, is "a
necessary component of register allocation"; it is undecidable, so the
analysis approximates. Liveness is not enough for dead-code elimination:
a variable used only to compute itself stays live. Neededness, seeded by
variables "necessary" because an instruction may have an effect (return,
branch condition, memory access, a possibly-faulting operation), and
propagated backward only through assignments whose result is needed,
finds that code dead.

### Key results

- **Liveness and its undecidability** (L4 §1): "A variable is live at a
  given program point if it will be used during the remainder of the
  computation"; "liveness is undecidable if the language we are analyzing
  is Turing-complete. The approximation we describe here is standard".
- **Saturation** (L4 §3): rules applied "in an arbitrary order" until "the
  database is saturated"; complexity O(L·V).
- **Conservative** (L4 §4): "a variable is designated live at a given line
  only if we have definitive reason to believe it might be live"; and
  value-insensitive control flow keeps live what cannot be reached (L4 §6:
  "we deduce that both y and z may be live at l + 1 even though only
  return y can actually be reached").
- **Live but not needed** (L4 §4; L5 §3): with z ← z + 1 in a loop, "z is
  live in the loop (and before it) even though the value of z does not
  influence the final value returned"; "liveness is not precise enough to
  eliminate even simple redundant instructions".
- **Dead code needs more than non-use** (L5 §3): an unused assignment may
  still be required, "such as z ← p/x which is required to raise an
  exception if x = 0".
- **Neededness** (L5 §4): "some variables are needed because an
  instruction they are involved in may have an effect"; rule N3: in
  x ← y ⊕ z, "y and z are needed if x is needed in the remaining
  computation"; "Since the right-hand side of z ← z + 1 does not have an
  effect, and z is not needed at any successor line, this statement is dead
  code and can be optimized away."
- **Analyses go stale** (L5 §7): "dataflow analysis may have to be rerun
  after an optimization transformed the program", and adapting it in
  place is possible "but correctness is less obvious".
- **Optimizations enable one another** (L5 §5): constant propagation, copy
  propagation and dead-code elimination in turn, "many different kinds of
  optimizations have to work in concert".

### Bearing on the entries

- **CLAIM-1412**: **supports** its central argument at its source, and
  sharpens it. Liveness by use propagation keeps alive a self-feeding
  variable whose value reaches no effect, the analogue of the "cluster of
  obsolete claims [that] might cite one another" which CLAIM-1412 says
  reference counting keeps. The cure in the compiler literature is not
  tracing in place of counting but **seeding from effects**: neededness
  starts only from what has an effect (CLAIM-1412's roots) and propagates
  only through uses whose result is itself needed. This is a third account
  besides counting and tracing, and a sharper statement of CLAIM-1412's
  root relativity: use is not enough; use by something that is needed is.
  The undecidability remark supports CLAIM-1412's "conservative stand-in"
  point. The "effect" seed (an unused computation kept because it might
  fault) parallels CLAIM-1412's corrective and normative liveness: reasons
  to keep that no use edge carries.
- **CLAIM-1389**: **supports** (saturation in any order to the same
  result) and **qualifies**: the "needed" requirement propagates through an
  edge only if the edge's target is needed (N3), a conditional propagation
  that CLAIM-1389's per-relation requirement should be able to express
  (a `rests_on` from an entry that nothing needs imposes nothing).
- **LEAD-315**: **supports** "collect against a commit": analyses must be
  rerun after a transformation, and incremental update is error-prone.
  Suggests a `needed` mode beside `trace`, seeded from effects (manuscripts,
  open leads, held claims' corrections) and propagated only through uses by
  needed entries.
- **CLAIM-1403, CLAIM-1365, TERM-186, CLAIM-1427, CLAIM-1440, QUESTION-552**:
  none beyond background.
- **Crafting Interpreters (NOTE-tmp4rk7n)**: **parallels** Nystrom's
  "GC bugs are absences" (a root the collector cannot see): the effect seed
  is the compiler's version of a hidden root.

### Contribution to a theory of productive forgetting

Criterion: discard what reaches no effect (not merely what nothing uses);
cost: instructions executed and registers held; guarantee: removing
unneeded effect-free code leaves the program's observable behaviour
unchanged; failure guarded: removing something whose only consequence is
an effect (an exception) no use-chain shows.

### Limitations

Lecture notes, not a research result; no proof that neededness is sound
is given beyond the rules' motivation. Effects are enumerated per
instruction for this course's language.

### Candidate THEORY (only if the record uses its account)

"Pfenning and Platzer show that liveness, which keeps whatever a later
instruction uses, cannot find code whose results only feed themselves, and
that neededness, seeded from instructions with effects and propagated only
through uses whose result is needed, can, so that dead code is code that
reaches no effect, not code that nothing uses."
promote_when: "A compiler textbook or a second course's notes confirm the
liveness/neededness distinction: that liveness keeps a self-feeding
variable live and that effect-seeded neededness eliminates it."
