# Findings: compiler literature for LEAD-tmp7hpp8 (shard "comp")

Reader's findings for the filer (read-and-file, ADR-068), LEAD-tmp7hpp8.
All three works read in full from lawful copies; one supplement read
(ADR-114). Reader: a delegated worker, 2026-12-13.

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

---

## Work 2: Weiser, "Program Slicing" (LIT-tmpq1jm6)

### Provenance

- Read: the course copy above (se421-fall2018.github.io), the IEEE TSE
  article, vol. SE-10, no. 4, July 1984, pp. 352-357, 6 pp.; an IEEE Xplore
  download stamped for a university licence. Scanned PDF with a text
  layer, extracted twice (layout and reading order). Read whole. The text
  layer garbles the formulas for B_C and S_C^i (p. 354), Fig. 5 and parts
  of Table I; what is quoted below extracted cleanly, and Table I figures
  marked "scan" are read from a damaged layer.
- Metadata confirmed from the copy: Mark Weiser, Department of Computer
  Science, University of Maryland, College Park; manuscript received
  August 27, 1982, revised June 28, 1983. The footnote on p. 352 says "A
  previous version of this paper was presented at the 5th International
  Conference on Software [Engineering]"; reference [21] gives it as "Proc.
  Fifth Int. Conf Software Eng., San Diego, CA, Mar. 1981". The formal
  definitions derive from Weiser's 1979 Michigan PhD thesis ([20]). The
  1981 ICSE text was not read (copy behind a sign-in, above). The LIT's
  `published: 1984-07-01` agrees with the issue date.

### Summary

A slice of a program on a criterion (a statement i and a set of variables
V) is any executable program obtained by deleting zero or more statements
which, on every input where the original halts, gives the same values of V
at i (at the nearest surviving successor of i) as the original. The
definition is behavioural: a slice preserves a projection of the
state trajectory. Finding statement-minimal slices is undecidable (a
reduction from halting), and minimal slices are not unique; dataflow
analysis yields conservative slices, "guaranteed to have the slice
properties but with possibly too many statements". The algorithm
propagates "relevant variables" backward from the criterion, adds the
statements that define them, then adds branches that control included
statements (via INFL, the statements between a branch and its nearest
inverse dominator), and iterates to a least fixed point. It extends across
procedures by generating new criteria for callers and callees until none
are new, and handles separately compiled code by worst-case assumptions.
Applied to 19 student compilers (500-900 statements), slicing on every
output statement found statements in no slice ("Useless") and heavy
overlap between slices.

### Contribution

A criterion-relative, behaviour-preserving notion of what in a program can
be deleted, with a proof that the least such deletion cannot be computed
and a sound over-approximation that can.

### Key results

- **Slice defined by projection** (p. 352-353): the criterion's projection
  "throws out of the state trajectory all ordered pairs except those
  starting with i, and from the remaining pairs throws out everything
  except values of variables in V". "A slice is now defined behaviorally
  as any subset of a program which preserves a specified projection of its
  behavior." Abstract: slicing "reduces that program to a minimal form
  which still produces that behavior"; a slice "is an independent program
  guaranteed to represent faithfully the original program within the
  domain of the specified subset of behavior."
- **Only halting runs are covered** (footnote 1, p. 353): "there is no way
  to guarantee that a slice will fail to halt whenever the original
  program fails to halt."
- **The program is always a slice** (p. 353): "There is always at least
  one slice for a given slicing criterion-the program itself."
- **Minimality undecidable, and not unique** (Theorem, p. 353): "There does
  not exist an algorithm to find statement-minimal slices for arbitrary
  programs"; "A similar argument demonstrates that statement-minimal slices
  are not unique."
- **Conservative slices by dataflow** (p. 353): "Data flow analysis can be
  used to construct conservative slices, guaranteed to have the slice
  properties but with possibly too many statements."
- **Two kinds of relevance** (p. 353-354): data (relevant variables,
  propagated backward: if w is relevant after n and defined at n, "then w
  is no longer relevant and all the variables used to define w's value are
  relevant") and control: "any branch statement which can choose to execute
  or not execute some statement in S_C should also be in the slice". S_C^0
  "does not include indirect effects on the slicing criterion and therefore
  is a sufficient but not necessary condition for including statements in
  the slice."
- **Least fixed point** (p. 354): R_C^i and S_C^i are "nondecreasing
  subsets and are bounded above by the set of variables and set of program
  statements, respectively. Therefore, each has a least fixed point".
- **Slices combine by union** (p. 354): S(i,A) ∪ S(i,B) = S(i, A ∪ B), and
  likewise for R. (Extracted cleanly as "5(IA) U (i,B> = 5(i,A U B)";
  the operator is union.)
- **Dataflow-smallest is not the smallest** (p. 354-355, Fig. 3): an
  example where a statement is in S_C "but cannot affect the values of Z";
  "only anomolous cases like Fig. 3" do this.
- **Interprocedural closure** (p. 355): new criteria for callers and
  callees; "The process stops when no new slicing criteria are seen";
  "(UP ∪ DOWN)* will map any set of criteria into all those criteria
  necessary".
- **Remember or recompute** (p. 355): "Other improvements in speed at the
  expense of accuracy and memory might make use of the value of R from
  previous slices to avoid recomputing slices. This seems to have the
  potential for eliminating quite a bit of slicing work, at the expense of
  remembering the value of R for all slices."
- **Unknown code forces worst-case retention** (p. 355-356): for external
  procedures "worst case assumptions must be made": calls "must be assumed
  to both reference and change any external variables", making slices "at
  least as large as necessary".
- **Empirical** (p. 356, Table I): per program, Useless (statements in no
  slice) mean 9.16, median 6; Common (in all slices) mean 14.32, median 0;
  Slices mean 37.26, median 32; Clusters mean 9.74, median 7; per cluster,
  Contig mean 11.78 (the text: "The average of 11.8"); % Size and %
  Overlap read from the scan as 44.6/40.1 and 52/51 (decimal points lost;
  scan). "The useless statements were usually either subroutine stubs
  which immediately returned or loops which computed statistics never
  written out." "The low uniqueness of slices reflects the high degree of
  interrelatedness of compilers, as does the pairwise overlap." Slices
  differing by fewer than 30 statements were merged into clusters.
  The whole run "took approximately 36 hours of CPU time on a VAX-11/780".
- **Strengths and problems** (p. 357): slices "can be found automatically",
  are "generally smaller", "execute independently", and each "reproduces
  exactly a projection of the original program's behavior"; problems: "1)
  they can be expensive to find, 2) a program may have no significant
  slices, and 3) their total independence may cause additional complexity
  in each slice that could be cleaned up if simple dependencies could be
  represented."
- **Neighbour idea** (p. 357): King's input-domain reduction "is close in
  spirit to slicing, which uses projections from the output domain to
  eliminate statements."

### Assumptions

Single-entry single-exit (hammock) flowgraphs; REF and DEF sets known per
statement; only halting executions; variables, not heap or pointers;
dataflow treats branches as uninterpreted.

### Concepts

Slicing criterion; projection of a state trajectory; slice;
statement-minimal slice; relevant variables (R_C); directly and indirectly
relevant statements; INFL (range of influence of a branch, via nearest
inverse dominator); branch statement criterion; UP, DOWN, ENT criterion
maps; useless statements; clusters; splicing.

### Verdict on the LIT's registered summary

"a slice keeps only the statements that can affect a chosen variable at a
chosen point, computed from data and control dependence": right in
substance, with three corrections. (1) The definition is behavioural
(preserves a projection of the trajectory on halting inputs), and what is
computed is a conservative superset of the statements that can affect the
criterion; "keeps only" overstates the algorithm. (2) The minimal slice is
uncomputable and not unique; that is a central result the summary omits.
(3) The paper speaks of relevant variables and branch influence, not of
"control dependence" by that name. Suggested summary: "Weiser (IEEE TSE
1984; first at ICSE 1981): a slice on a criterion (a point and some
variables) is any deletion of statements that preserves the values of
those variables at that point on every halting run; minimal slices are
uncomputable and not unique, so dataflow computes conservative ones, by
propagating relevance back from the criterion and adding the branches
that govern relevant statements. Slicing 19 compilers on every output
found statements in no slice and heavy overlap between slices."

### Bearing on the entries

- **QUESTION-552**: **supplies** a criterion for "what to erase": relative
  to a declared set of observations (criteria), an item may go when it is
  in no slice; Table I's "Useless" (in no slice of any output) is exactly
  the record's "entries no root reaches" measured on real programs, and
  the paper's account of them ("stubs", "statistics never written out")
  is the record's "idle" entries. It also **bounds** the question: the
  least deletion is uncomputable, so any rule the record checks will be an
  over-approximation of what it may keep.
- **CLAIM-1389**: **supports** and **qualifies**. Support: slicing is a
  backward propagation from uses to a least fixed point, and the
  combining property S(i,A) ∪ S(i,B) = S(i, A ∪ B) is the distributivity
  that lets per-criterion requirements be joined (the union of what each
  use needs is what the joined use needs). Qualification: Weiser's
  propagation is relevance-conditional (a statement's operands become
  relevant only if what it defines is relevant), like neededness in the
  supplement, and has a second channel, control: a branch is kept because
  it governs whether a kept statement runs, though it defines nothing
  used. CLAIM-1389's per-relation requirements carry only the first kind;
  the record's analogue of control relevance (an entry kept because it
  decides whether another is in force, such as a superseding decision or a
  `defeated_if`) has no relation type listed in its table.
- **CLAIM-1412**: **supports** and **qualifies**. Liveness relative to a
  declared set: a slice is relative to a criterion, and what is useless is
  relative to the chosen outputs; change the criteria and a different set
  is useless. "A review candidate, not disposal": Weiser's slice is a
  separate program; the original is kept, and slicing deletes nothing from
  it. Its guarantee also covers only the projection and only halting runs,
  which supports CLAIM-1412's point that tracing establishes only what the
  declared relations see. Qualification: Weiser shows the dataflow answer
  can keep what provably cannot affect the criterion (Fig. 3), so
  reachability over-keeps even for referential liveness.
- **CLAIM-1440**: **supports** the redundancy clause empirically for
  programs: per program a median of 6 statements were in no output slice
  and clusters overlapped about half; the useless were stubs and computed
  but unreported statistics.
- **CLAIM-1403**: **parallels**, directly: "remembering the value of R for
  all slices" against recomputing slices is the retention-versus-
  reconstruction trade, stated in the source with memory as its cost. It
  is not priced.
- **CLAIM-1365**: **parallels**. Slicing changes neither the original nor
  its meaning; a slice is a view for a purpose (debugging, parallel
  execution), which is availability by criterion separate from standing.
- **TERM-186**: none, beyond the parallel above.
- **CLAIM-1427**: **parallels** and **supports** by analogy. A slice is a
  condensation (deleted statements) that is exact for one declared family
  of observations (the criterion's projection) and nothing else: it may
  halt where the original loops (footnote 1). CLAIM-1427's "safe for a
  declared family of queries and of corrections" is the same shape:
  safety is relative to the declared family. Weiser's merging of slices
  "differing by less than 30 statements" is a lossy condensation without a
  safety condition, an example of what CLAIM-1427 would flag. The paper's
  third problem (independence duplicates shared parts that "simple
  dependencies" would factor out) is the cost of condensing per query
  rather than once.
- **LEAD-315**: **supports**. `luria gc explain CODE` is a backward slice
  from an entry's roots; "useless" per Table I is `luria gc candidates`;
  the interprocedural closure (criteria generated until none are new) is
  how a per-region trace would extend across regions (A29 §14); worst-case
  assumptions for unknown code are the record's "unclassified relations
  default to conservative retention" (CLAIM-1389). The 36 CPU hours for
  19 small programs, and "they can be expensive to find", support the
  LEAD's own cost caveat (CLAIM-1403's transition term).
- **Crafting Interpreters (NOTE-tmp4rk7n)**: **parallels** "What a stage
  discards": an AST "elides productions that aren't needed by later
  phases"; slicing is the general form, discarding relative to a stated
  consumer. **Background** to "Preserved meaning licenses rewriting"
  (§2.1.5): Weiser's slice is a rewriting licensed by preserving one
  projection of meaning, not all of it.

### Contribution to a theory of productive forgetting

- **Criterion**: relative to a declared set of observations (criteria),
  drop what no observation's slice contains; keep conservatively when
  dependence is unknown (worst-case external calls).
- **Cost counted**: size of the kept program (statements), and the expense
  of finding slices (CPU hours; remembering R versus recomputing).
- **Guarantee**: for every halting input, the kept part produces exactly
  the declared projection of the original's behaviour. Nothing about other
  observations, nor about non-halting inputs.
- **Failure guarded against**: dropping a statement that can change an
  observed value, including through control (a branch that decides whether
  a kept statement runs).
- **Limit**: the least safe forgetting is uncomputable and not unique; any
  checkable rule keeps more than it must.

### Limitations

- Empirical section is descriptive (19 student compilers, one language
  family); no measure of how useful slices were to a person.
- The over-approximation is said to fail only in "anomolous cases like Fig.
  3", proved in the thesis [20], not here.
- No treatment of pointers, aliasing or the heap; procedure handling uses
  summary dataflow.
- The guarantee excludes non-halting runs; a slice may terminate where the
  program does not.
- "Control dependence" in the later sense is approximated by INFL via
  inverse dominators; the paper does not argue it is exact.

### Candidate THEORY

Sentence: "Weiser defines a slice as any deletion of statements from a
program that preserves, on every halting input, the values of chosen
variables at a chosen point; he shows the smallest slice is uncomputable
and not unique, and computes conservative slices by propagating relevance
backward from the criterion through data and through the branches that
govern relevant statements, so what may be dropped is relative to a
declared observation and is always over-kept."

promote_when: "A reading of a later survey of program slicing confirms
Weiser's definition of a slice by preserved projection, the
undecidability and non-uniqueness of statement-minimal slices, and the
dataflow method's conservative over-inclusion."

---

## Work 3: Chaitin, "Register allocation & spilling via graph coloring" (LIT-tmpf5bts)

### Provenance

- Read: the Michigan EECS 583 course copy above, 8 pp., printed pages
  98-105, with the ACM permission notice ("Permission to copy without fee
  all or part of this material is granted provided that the copies are not
  made or distributed for direct commercial advantage ...") and "© 1982
  ACM 0-89791-074-5/82/006/0098". Born-digital-looking scan with a clean
  text layer. Read whole: sections 1-6, the SETL appendix and the PL/I IL
  appendix (skimmed for structure).
- Metadata from the copy: author "G. J. Chaitin, IBM Research, P.O. Box
  218, Yorktown Heights, NY"; the venue is not printed on the pages; the
  ACM code's "/82/006/" agrees with June 1982. The LIT's
  `published: 1982-06-01` stands; pages 98-105 can be added. The copy does
  not say whether this is the Chaitin of algorithmic randomness whom
  NOTE-190 and LIT-220 cite ("Chaitin (1975)"); the filer should not link
  the two on this text alone.

### Summary

A progress report on the register allocator of the IBM 801 project's PL/I
compiler (32 registers). Liveness from global dataflow gives the
interference graph: two symbolic registers interfere "if one of them is
live at a definition point of the other"; a 32-coloring is a register
assignment. Copies are removed by coalescing non-interfering source and
target ("subsumption"). Coloring proceeds by repeatedly removing any node
of degree below 32, which cannot block coloring, then restoring nodes in
reverse order and choosing colors. When every remaining node has degree 32
or more, the allocator chooses a node to spill (keep in storage, with
stores at definitions and reloads at uses), removes it, and continues; the
node chosen minimizes spill cost divided by current degree, where cost is
execution-frequency-weighted definitions and uses, reduced for values that
can be recomputed and for copies spilling removes. Spill code is then
inserted, the graph rebuilt and the process repeated until coloring
succeeds. A SETL program in the appendix gives the algorithm.

### Contribution

Spilling (what to demote from fast to slow storage) decided by the same
graph and simplification pass that decides assignment, with a price per
item that combines the cost of demoting it with how much demoting it
relieves the constraint.

### Key results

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
  until the entire graph is thrown away". It runs in time "linear in the
  size of the graph; a full NP-complete algorithm for obtaining
  32-colorings is of course out of the question."
- **Spill when blocked** (§2, p. 99): "If the algorithm is blocked because
  all nodes are of high degree, it will pick a node to delete from the
  graph in order to unblock things. Deleting this node will hopefully
  produce a cascade"; "Deleting the node from the graph corresponds to
  making the decision that the computation which it represents will be
  spilled, that is, kept in storage rather than in a register."
- **Demotion is not deletion** (§5, p. 100): "Spilling a computation is not
  the same as eliminating its node from the graph, for it is still
  necessary to reload it at each use and to store it away at each
  definition point." The graph tracks the program only "in an approximate
  manner", so spill code is inserted, the graph rebuilt, and the process
  iterated: "Convergence is usually quite rapid ... all successive graphs
  are substantially smaller."
- **The choice of what to spill** (§5, p. 100): "Obviously one wishes to
  insert as little spill code as possible. More precisely, we attempt to
  increase the execution time of the object program as little as
  possible." When blocked, "it decides to spill that node, among those
  remaining, for which the cost of spilling it divided by its current
  degree is as small as possible."
- **The cost** (§5, p. 100): "the increase in execution time if it is
  spilled, which is approximately equal to the number of definition points
  plus the number of uses of that computation, where each definition and
  use is weighted by its estimated execution frequency"; frequency assumes
  "each instruction in a loop is executed ten more times". "The cost
  estimates also take into account the fact that some computations can be
  redone instead of spilling and reloading them, and that if the source or
  target of a register copy operation is spilled then the copy operation
  is no longer necessary. In fact spilling a computation that can be
  recomputed and which is used as the source of a register copy operation
  can have negative cost!"
- **Spilling that cannot help is forbidden** (§5, p. 100-101): "if a
  computation is local to a basic block, and if nothing goes dead between
  its definition and its last use, then spilling the computation cannot
  help to make the program colorable. We therefore set the cost of
  spilling this node to infinity. This also keeps our algorithm from
  spilling computations that have already been spilled."
- **Coalescing** (§2, §4, p. 99-100): copy source and target are merged
  "only if these nodes do not interfere with each other"; coalescing and
  rebuilding repeat "until no more desirable coalesces are found ... In
  practice two or three iterations will do."
- **Outcome** (§6, p. 101): "thousands of programs have been run through
  the compiler, and it is regularly bootstrapped through itself"; register
  allocation with spilling "now takes an amount of compile time comparable
  with the more traditional optimization algorithms"; but "a fair amount of
  virtual storage is needed to hold the program IL and interference graph".
- **Text and appendix differ** (reader's observation): the SETL
  `decide_spills` (p. 103) picks a node with `cost(x) = min/{cost(y)}`,
  plain minimum cost, not cost divided by degree as §5 states, and the
  SETL `estimate_spill_costs` sums frequencies only, with no recompute or
  copy adjustment. The appendix "outlines ... the main ideas"; the
  ratio is the paper's stated rule.

### Assumptions

A fixed number of uniform registers (32); one-cycle instructions; loop
weighting by a factor of ten as a frequency estimate; a spilled value is
stored at every definition and reloaded at every use; the graph after
spilling is approximated, not exact ("one node corresponding to a globally
live computation would have to be replaced by several new nodes ... However
it is too expensive to proceed in this more exact manner"); liveness as
computed by standard dataflow.

### Concepts

Symbolic register; live, goes dead; register interference (conflict)
graph; coloring; degree; simplification (removing nodes of degree < k);
blocked graph; spill, reload, spill code; spill cost; cost/degree
heuristic; recomputation (rematerialization, not named so); coalescing
(subsumption, variable propagation).

### Verdict on the LIT's registered summary

"register allocation by coloring the interference graph of live ranges,
and the choice of what to spill to memory when registers run short":
right. Two refinements: the paper's nodes are symbolic registers
("computations"), not "live ranges" by that name; and the paper's
distinctive claim is that the spill choice is made inside the coloring
pass, by least cost per unit of relief (cost/degree). Suggested summary:
"Chaitin (SIGPLAN Symposium on Compiler Construction 1982): register
allocation by coloring the graph of symbolic registers that are live at
once; nodes of degree below the register count are removed safely, and
when none remain the allocator spills to storage the node whose
frequency-weighted reload cost, divided by its degree, is least, then
rebuilds the graph and repeats."

### Bearing on the entries

- **QUESTION-552**: **supplies** the closest literal case of "what to cool"
  under a capacity limit: an item stays in force (its value is still
  computed and used) while being moved to slower storage, with an explicit
  rule for which. Its sub-question 4 (governance of availability) has an
  instance: the decision is made mechanically from the graph and costs,
  and repeated after rebuilding.
- **CLAIM-1403** (tier by noise and recovery; reconstruction over
  frequency): **supports** and **qualifies**. Support: the demotion cost is
  the expected recovery work (reloads weighted by execution frequency),
  reduced when the item "can be redone instead", which is CLAIM-1403's
  reactivation term with reconstruction priced in; and its transition term
  appears as the stores and reloads spill code adds. Qualification, the
  main finding for this claim: Chaitin's rule divides cost by **degree**,
  the number of items the candidate conflicts with, so the item to demote
  is the one whose demotion relieves the most contention per unit of
  recovery cost. CLAIM-1403's J_e(k) prices each entry alone; Chaitin's
  criterion is relational, which is CLAIM-1403's own "externality" point
  (ΔC(e | S)) and ARG-262's narrowing (choose the hot set, not each entry's
  tier), made operational by a greedy rule. Chaitin's cost is
  frequency-weighted, so it does not separate rare-and-costly from
  frequent-and-cheap as CLAIM-1403 wants; the "infinity" rule (never
  demote what cannot help) and negative-cost cases are both absent from
  CLAIM-1403's sum.
- **CLAIM-1365** (standing, availability, fidelity separate): **supports**
  from the source. Spilling changes where a live value is kept, not
  whether it is computed or correct: "kept in storage rather than in a
  register". Availability is governed separately from standing, as the
  claim says; and the paper says demotion "is not the same as eliminating
  its node", the claim's cooling-is-not-retiring.
- **TERM-186** (availability tiers): **parallels**, two tiers (register,
  storage), with a third option the term lacks: recompute instead of
  store (the value is regenerated, not retrieved), which is closest to
  "purged with reconstruction" and which Chaitin prices as cheaper than
  storing when available.
- **CLAIM-1440** (retention costs retrieval): **parallels**. The cost of
  keeping too much in the fast tier is not storage but conflict: more
  simultaneously live items than slots forces spill code. The analogue is
  contention for a reader's attention, not bytes. Weak.
- **CLAIM-1389** (requirements join over uses): **background**. Liveness,
  the input, is the join over uses; the allocator itself does not join
  requirements. The "infinite cost" rule is a pin.
- **CLAIM-1412** (liveness relative to roots): **background**. Chaitin uses
  liveness to decide what conflicts, not what may go; dead values are never
  at issue.
- **CLAIM-1427** (correction-safe condensation): **parallels**. Coalescing
  merges two registers into one only if they "do not interfere", i.e. are
  never live at once with different values; the merge is safe exactly
  because no use can tell them apart, CLAIM-1427's condition in a small
  instance. The paper states no minimality.
- **LEAD-315**: **supports** two design choices and adds one. Iterate
  analysis and transformation until stable, rebuilding the graph after each
  change (collect against a commit; rerun after cooling); and a
  cheap, safe first pass (remove the easy nodes) before any judgment call.
  Adds: a `cool` candidate list ranked by recovery cost per unit of
  relief, with "cannot help" entries excluded.
- **Crafting Interpreters (NOTE-tmp4rk7n)**: **parallels** Nystrom's
  "Upvalues" (a captured local moved from stack to heap when its scope ends,
  one indirection added): a value demoted to slower storage while still
  live. Nystrom's design note prefers a stack VM over registers for ease;
  Chaitin is the cost on the other side.

### Contribution to a theory of productive forgetting

- **Criterion** for demotion (not deletion): when the fast tier is
  over-subscribed, demote the item with least (recovery cost) / (number of
  items it conflicts with); never demote an item whose demotion cannot
  relieve the constraint; demote for free what can be recomputed.
- **Cost counted**: added execution time of stores and reloads, weighted by
  estimated frequency; recomputation as an alternative cost.
- **Guarantee**: correctness is unaffected (a spilled value is reloaded at
  every use); only speed is traded. Removing low-degree nodes is exactly
  safe (if and only if); the spill choice is a heuristic with no optimality
  claim.
- **Failure guarded against**: two live values in one slot (clobbering);
  and secondarily, spilling that costs reloads without relieving pressure.

### Limitations

- A progress report; no measurements are given beyond "thousands of
  programs" and the compile time being "comparable"; no comparison of
  heuristics.
- The cost/degree rule is stated without argument or alternatives.
- The graph after spilling is approximated; the process must iterate,
  without a stated bound.
- The appendix's algorithm does not implement the text's ratio rule.
- Frequency estimates are static (loop depth times ten).

### Candidate THEORY

Sentence: "Chaitin allocates registers by coloring the graph of
computations that are live at once, removing safely any node with fewer
neighbours than registers and, when none remains, spilling to storage the
computation whose frequency-weighted cost of storing and reloading,
divided by its number of conflicts, is least, at no cost when it can be
recomputed and never when spilling it could not relieve the conflict, so
that what is demoted is chosen by recovery cost per unit of contention
relieved while every value stays correct."

promote_when: "A later treatment of graph-coloring register allocation (a
textbook chapter or survey) confirms Chaitin's simplification by
low-degree removal and his spill choice by least cost divided by degree,
with spill cost as frequency-weighted definitions and uses."

---

## Recheck (after reading)

Searched record/ case-insensitively for: slicing, program slice, spill,
register allocation, interference graph, coalesce, recompute and
rematerialize, fixed point, semilattice, Belady / next use, dead code,
unreachable code, over-approximation, undecidable, neededness, 15-411.

- **Held, missed by the first search, and bearing on these readings:**
  - THEORY-338 (Active; Sleator and Tarjan, NOTE-903, LIT-1093):
    move-to-front 2-competitive; for paging, no online rule beats the
    offline optimum MIN by less than n/(n - n_MIN + 1), and LRU meets the
    bound. Bears on Kildall's displacement rule ("largest distance to its
    occurrence" is displacement by furthest next use, the offline rule the
    paging bound is stated against; in Kildall the distance is a static
    program distance computed at compile time, which is why a compiler can
    use what is offline for a cache) and on CLAIM-1403.
  - THEORY-375 (Active; NOTE-904, Dar et al., semantic caching): no
    replacement value function was best on every workload, and "none of
    the functions weighs what a region would cost to fetch again".
    Chaitin's spill cost does weigh the cost to fetch again (reloads), and
    recomputation; the two together mark the gap CLAIM-1403's
    reconstruction term fills. Also THEORY-376 (semantic caching answers
    queries partly locally) and THEORY-382 (greedy fragment
    materialization, NOTE-911, Labrinidis and Roussopoulos), not read
    beyond titles.
  - NOTE-1231 (Read; Clarke et al., counterexample-guided abstraction
    refinement): over-approximating abstraction refined on spurious
    counterexamples; **parallels** Weiser's conservative slices and the
    supplement's value-insensitive liveness (keep too much, refine when the
    excess is shown spurious).
  - None of CLAIM-1389, -1412, -1440, -1403, -1365, -1427, TERM-186,
    QUESTION-552 or LEAD-315 cites THEORY-338, -375, -376, -382 or
    NOTE-1231. So the lead's "no literature grounds" is right of those
    entries, but the record does hold caching literature they could cite;
    the filer may propose the ties (proposal, not decision).
- **Not held**: program slicing (the only hits are LIT-tmpq1jm6 and an
  unrelated use of "slice" elsewhere), register allocation or spilling
  (only LIT-tmpf5bts), dead-code elimination (only LIT-tmpr8yno and the
  LEAD), neededness, Kildall's dataflow frame (the record's "semilattice"
  hits are in category theory and CSPs, NOTE-588, NOTE-1572, NOTE-1602,
  NOTE-313). No "not held" verdict above is overturned.
- **Name clash to avoid**: "Chaitin" also appears in NOTE-190 and LIT-220
  (Dennett, "Real Patterns", citing Chaitin 1975 on randomness). The 1982
  copy names "G. J. Chaitin, IBM Research" and does not settle identity;
  do not link on this text.

## Neighbours

None needed: every work was read in full. The one other work read and
quoted is the supplement to Work 1 (Pfenning and Platzer, CMU 15-411
Lectures 4-5), reported above with its provenance; it needs its own LIT
and NOTE (ADR-114), since the bearings on CLAIM-1412, CLAIM-1389 and
LEAD-315 rely on it. Search results also named a Harvard copy of the 2004
reprint of Chaitin with his retrospective (address above); not read.

## Across the shard: what the three works give a theory of productive forgetting

Reported for the lead, not filed by the reader.

1. **Relative to declared observations.** All three discard relative to
   something declared: Kildall's and the supplement's liveness to the
   program's exit and uses, Weiser's slices to a criterion, Chaitin's
   spilling to the register count. Supports CLAIM-1412's root relativity.
2. **Use is not enough; use by something needed is.** The supplement's
   neededness (seeded from effects, propagated only through uses whose
   result is needed) and Weiser's relevance (operands become relevant only
   if what they define is relevant) both reject a self-feeding cluster
   that plain liveness keeps. This is a sharper answer to CLAIM-1412's
   cycle problem than tracing alone.
3. **The least safe forgetting is uncomputable** (Weiser's theorem; the
   supplement on liveness): every checkable rule over-keeps. Bounds
   QUESTION-552: the rule it asks for can be sound, not minimal.
4. **Demotion is priced relationally.** Chaitin's cost/degree is the
   working form of CLAIM-1403's externality and ARG-262's narrowing, and
   it adds two cases CLAIM-1403 lacks: never demote what cannot relieve
   the constraint, and demote at negative cost what can be recomputed.
5. **Analysis separated from transformation, rerun after each change**
   (Kildall's frame, the supplement's L5 §7, Chaitin's rebuild loop):
   supports LEAD-315's design.

## For the retro (ADR-115)

- Going right: the repositories' machine interface was the way in for
  Kildall (Calhoun's DSpace 7 page is a script shell; its REST API served
  the PDF and its rights statement). Worth adding to the brief's "known
  routes": DSpace 7 `server/api/pid/find?id=hdl:...`, then bundles,
  then bitstream content.
- Going right: course reading folders (CMU, Michigan, a GitHub Pages
  course site) held all three, found by one web search each; the CMU
  course yielded a better supplement than the brief's "a course text".
- Going wrong: the ACM Digital Library PDF request was refused by this
  session's permission system (auto-mode classifier) as "Unauthorized
  Access"; not worked around. ACM's backfile may now be open, and the
  owner may want to allow dl.acm.org for readers; noted for the curation
  entry.
- Going wrong, small: a course folder at the University of Washington
  answered with a Shibboleth sign-in redirect, which looks like a copy in
  search results; a redirect to a sign-in is a gate, recorded as such.
- Noticed: Chaitin's SETL appendix does not implement the ratio rule its
  text states; a reader who read only the appendix would report the wrong
  rule. Reading code appendices against the text is worth a line in the
  reader's brief.
- Noticed: the first search against the record missed the caching
  literature (THEORY-338, THEORY-375) because the brief's {AGAINST} list
  is the forgetting line only; the recheck found it. A lead on forgetting
  could name the record's caching readings in its {AGAINST}.

---

## Filing (file-reading v2, 2026-12-13)

Filed in /home/user/nucleation on claude/lead-forgetting-theory; nothing
committed there by the filer.

FILES CREATED
record/literature.d/LIT-tmpqzqcl.md
record/notes.d/NOTE-tmpa3yrd.md
record/notes.d/NOTE-tmp6egnq.md
record/notes.d/NOTE-tmp7jf4l.md
record/notes.d/NOTE-tmp2lth6.md
record/theory.d/THEORY-tmpyuype.md
record/theory.d/THEORY-tmps0cc6.md
record/theory.d/THEORY-tmprh1iu.md
record/theory.d/THEORY-tmpvprs2.md
record/arguments.d/ARG-tmpxrbrr.md
record/arguments.d/ARG-tmpj40tn.md
record/arguments.d/ARG-tmpx66c2.md

FILES EDITED
record/literature.d/LIT-tmpr8yno.md
record/literature.d/LIT-tmpq1jm6.md
record/literature.d/LIT-tmpf5bts.md
record/questions.d/QUESTION-552.md
record/questions.d/QUESTION-105.md
record/claims.d/CLAIM-1389.md
record/claims.d/CLAIM-1412.md
record/claims.d/CLAIM-1440.md
record/claims.d/CLAIM-1403.md
record/claims.d/CLAIM-1365.md
record/claims.d/CLAIM-1427.md
record/claims.d/CLAIM-1448.md
record/claims.d/CLAIM-1395.md
record/claims.d/CLAIM-1594.md
record/terms.d/TERM-186.md
record/leads.d/LEAD-315.md
record/leads.d/LEAD-289.md
record/notes.d/NOTE-tmp4rk7n.md
record/theory.d/THEORY-380.md
record/arguments.d/ARG-262.md

### What was filed

- Work | NOTE | THEORY | relations
- Kildall, LIT-tmpr8yno (Active) | NOTE-tmpa3yrd (Read) | THEORY-tmpyuype,
  demonstrated | bears_on QUESTION-552; corroborates CLAIM-1389
- Weiser, LIT-tmpq1jm6 (Active) | NOTE-tmp6egnq (Read) | THEORY-tmps0cc6,
  demonstrated | bears_on QUESTION-552, QUESTION-105; corroborates CLAIM-1412
- Chaitin, LIT-tmpf5bts (Active) | NOTE-tmp7jf4l (Read) | THEORY-tmprh1iu,
  empirical | bears_on QUESTION-552; corroborates CLAIM-1403, CLAIM-1365
- Pfenning and Platzer, LIT-tmpqzqcl (new, Active; supplement, ADR-114) |
  NOTE-tmp2lth6 (Read) | THEORY-tmpvprs2, demonstrated | corroborates
  CLAIM-1412
- ARGs (all Proposed): ARG-tmpxrbrr (Kildall, formal-application,
  concludes CLAIM-1389: order-free fixed point; equal to the chain-wise
  requirement only with distributive rules); ARG-tmpj40tn (neededness and
  Weiser, analogy, concludes CLAIM-1412: supports, narrowed to propagation
  through needed users); ARG-tmpx66c2 (Chaitin, analogy, concludes
  CLAIM-1403: recovery pricing, narrowed to cost per contention relieved).
- Weiser's theorem against QUESTION-552's rule: a dated note on
  QUESTION-552 (and one on QUESTION-105), no ARG, per {CHANGES} 5.
- Dated notes, 40 sections: QUESTION-552 (3), CLAIM-1389 (3), CLAIM-1412
  (3), CLAIM-1403 (3), CLAIM-1365 (3), CLAIM-1427 (3), LEAD-315 (4),
  NOTE-tmp4rk7n (4), and one each on CLAIM-1440, TERM-186, CLAIM-1448,
  CLAIM-1395, CLAIM-1594, QUESTION-105, LEAD-289, THEORY-380, ARG-262.
  None on LEAD-tmp7hpp8 ({CHANGES} 6). No notes or relations on
  THEORY-338, -375, -376, -382 or NOTE-1231; they are cited in prose
  where a bearing uses them (NOTE-tmpa3yrd, NOTE-tmp6egnq, NOTE-tmp7jf4l,
  and the notes on CLAIM-1403).
- LIT changes: status Active, status_note, history v2, summary rewritten,
  page ranges in the body citation (the scheme has no `pages` field);
  Weiser's summary carries the uncomputability result. The venues of
  Kildall and Chaitin are marked as Crossref's, since neither copy prints
  one.
- Kildall NOTE history names the Calhoun DSpace REST route (ADR-101) and
  the ACM DL refusal; Weiser NOTE history names the 1981 ICSE copy's
  sign-in redirect. No link to the Chaitin of NOTE-190 and LIT-220; the
  Chaitin NOTE's history says the text does not settle it.
- Narrow checks run: `luria.ref_status.scan` on all 32 files (no
  dangling, lost, unlinted or unused); `check_title` on the 15 created or
  read LITs, NOTEs, THEORYs and ARGs (all ok).

### For the curation entry (lead)

- **ACM DL refusal**: https://dl.acm.org/doi/pdf/10.1145/512927.512945
  was refused by this session's permission system (auto-mode classifier,
  "Unauthorized Access"), 2026-12-13; not worked around. The owner may
  allow dl.acm.org for readers.
- **UW course folder**: the Weiser 1981 copy at courses.cs.washington.edu
  redirects to a Shibboleth sign-in; a gate, not a lawful open copy.

### Quotes the filing leans on

- Kildall: "homomorphism property" (§3, p. 196); "A variable v is live at
  a node N if v could possibly be referenced in an expression subsequent
  to node N. The variable v is dead otherwise." (§6, p. 200); "the
  register containing the live expression with the largest distance to
  its occurrence is displaced" (§6, p. 201); Corollary 1, "uniquely
  determined, independent of the order of choice" (p. 197); "Any nodes of
  N which do not appear in column N cannot be reached from an entry node,
  and can be eliminated from the program graph" (§7, p. 201).
- Weiser: "A slice is now defined behaviorally as any subset of a program
  which preserves a specified projection of its behavior" (p. 353);
  "There does not exist an algorithm to find statement-minimal slices for
  arbitrary programs" (p. 353); "statement-minimal slices are not unique"
  (p. 353); "conservative slices, guaranteed to have the slice properties
  but with possibly too many statements" (p. 353); "can have no effect on
  the value of Z at 10" (Fig. 3 caption, p. 355); the "Useless"
  explanation and figures (Table I, p. 356; % figures read from a damaged
  scan layer); the union property S⟨i,A⟩ ∪ S⟨i,B⟩ = S⟨i,A∪B⟩ (p. 354) is
  rendered from a garbled formula, not quoted.
- Chaitin: "if one of them is live at a definition point of the other"
  (§2, p. 99); "kept in storage rather than in a register" (§2, p. 99);
  "the cost of spilling it divided by its current degree is as small as
  possible" (§5, p. 100); "Spilling a computation is not the same as
  eliminating its node from the graph" (§5, p. 100); "can have negative
  cost!" and "set the cost of spilling this node to infinity" (§5, pp.
  100-101); the SETL appendix's `min/{cost(y)}` rule (p. 103), paraphrased
  from a garbled code layer.
- Pfenning and Platzer: "z is live in the loop (and before it) even
  though the value of z does not influence the final value returned" (L5
  §3); "some variables are needed because an instruction they are
  involved in may have an effect" (L5 §4); "y and z are needed if x is
  needed in the remaining computation" (L5 §4); "required to raise an
  exception if x = 0" (L5 §3); "liveness is undecidable if the language we
  are analyzing is Turing-complete" (L4 §1).

### promote_when met

None. Each new THEORY asks for a second, independent treatment; none of
the held THEORYs' promote_when is met by these readings.

### Bearings left out, and why

- Chaitin on CLAIM-1389 and CLAIM-1412: background only (the paper takes
  liveness as given and never decides what may go); stated in
  NOTE-tmp7jf4l.
- Kildall and Chaitin on CLAIM-1440: weak parallels, too loose for a
  note; stated in their NOTEs.
- Kildall on TERM-186: covered better by Chaitin's note there; stated in
  NOTE-tmpa3yrd.
- CLAIM-1361, CLAIM-1368, LEAD-tmp7hpp8 (by ruling): no bearing / the
  lead's.

### Works quoted that could not be identified

None. Works mentioned in passing, no LIT needed (ADR-114 point 3):
Kildall's 1972 University of Washington technical report (his [33]);
Kennedy 1971; Weiser's 1979 thesis (his [20]); Appel's Modern Compiler
Implementation (the notes' textbook); Chaitin's 2004 reprint with
retrospective (located, not read).

### For the retro (filing)

- Going right: the reader's per-entry bearing lists mapped directly onto
  dated notes; writing them by a script from one table kept the 40
  sections append-only and checkable in one diff.
- Going wrong, small: the lead's work-in-progress commits picked up the
  filer's files mid-filing (232bb1bfae holds early ARG drafts); harmless,
  but the lead's next commit must take the final versions.
- Wrong theory, caught: I first took a two-filer collision risk on the
  shared files as low and wrote by read-modify-write; checking `git diff`
  afterwards showed only appends, but a filer appending at the same
  instant could be lost. An append-only write (open with mode "a") would
  remove the risk.
