---
status: Read
paper: LIT-tmpa4ids
title: 'Nystrom — Crafting Interpreters'
version: 1
history:
- version: 1
  date: '2026-12-13'
  note: >-
    Read in full by three delegated readers, one per part: chapters 1-13
    with Appendix I skimmed, chapters 14-23, and chapters 24-30. Every
    chapter's prose, asides, challenges and Design Notes were read. The
    code was skimmed for what it shows, not traced. Not read: Appendix II (generated syntax tree
    classes) and the figures, which the text copies lack. Copies: pages
    of craftinginterpreters.com converted to text, and for Scanning,
    Statements and State, Classes, Chunks of Bytecode, Compiling
    Expressions, Local Variables and Scanning on Demand, whose site pages
    served a bot check, the author's Markdown sources in his repository
    github.com/munificent/craftinginterpreters (book/<chapter>.md). The
    conversion cut some code blocks at a "<"; each reader found the cut
    and read the prose after it from the raw text. The lead rechecked
    every quote below against the text.
date: '2026-12-13'
summary: >-
  Lox built twice: jlox, a tree-walking interpreter in Java (scanner,
  recursive-descent parser, resolver pass, environments), and clox, a
  single-pass Pratt-parsing compiler to stack bytecode run by a C virtual
  machine (upvalues, open-addressing hash table, string interning,
  mark-sweep collector, NaN boxing). Read for [QUESTION-572](../questions.d/QUESTION-572.md) and the record's
  borrowings of "compiling" and of garbage collection.
---
<!-- inactive-ok-file: CLAIM-1361 CLAIM-1389 CLAIM-1412 CLAIM-1740 CLAIM-1832 THEORY-1560 THEORY-tmpnar6x — Proposed; the reading of Crafting Interpreters filed with this entry, and the entries it bears on, cited with their standing -->

# NOTE-tmp4rk7n: Nystrom — Crafting Interpreters

## Contribution

A whole path from source text to execution, small enough to see at once,
built twice so that each design choice is shown against its alternative.
Its standing lesson is a division of labour across time: which work a
pipeline settles before the program runs, what each stage keeps and
discards for the next, and how a shortcut that moves work earlier is kept
correct. The book says it is "lighter on theory than others"; what it adds
to a standard compilers text is the cost reasoning behind each choice and
the author's design positions, argued in a Design Note at the end of most
chapters.

## Key results

### Part I and Part II: jlox (chapters 1-13)

- **A pipeline of representations** (ch. 2, §2.1). Each phase transforms
  the program "to some higher-level representation where the
  semantics—what the author wants the computer to do—become more apparent";
  each stage organizes the code "in a way that makes the next stage simpler
  to implement".
- **What a stage discards** (ch. 2, ch. 5, ch. 9). The scanner drops
  whitespace and comments; "An AST elides productions that aren’t needed by
  later phases"; desugaring rewrites to a more primitive form.
- **Preserved meaning licenses rewriting** (§2.1.5): "we are free to swap
  it out with a different program that has the same semantics but
  implements them more efficiently".
- **Compiler and interpreter are not exclusive** (§2.3): compiling is an
  implementation technique; "CPython is an interpreter, and it has a
  compiler."
- **Bootstrapping** (§1.3): once a compiler compiles itself, "you can
  discard the original one compiled from the other compiler".
- **Errors are user interface** (ch. 4): "The tools our language provides
  for dealing with errors make up a large portion of its user interface."
  Panic-mode recovery and error productions follow from it (ch. 6).
- **Resolve once what does not depend on runtime** (ch. 11, §11.2-11.3).
  A separate resolver pass computes, for each variable use, how many
  environments away its declaration is: "any work that doesn’t rely on
  state that’s only available at runtime can be done in this way". Only
  the hop count survives the pass.
- **The consumer trusts the producer** (§11.4.1): "The interpreter code
  trusts that the resolver did its job and resolved the variable
  correctly." The author had bugs from the two drifting apart and
  recommends that the interpreter "explicitly assert" the contract the
  resolver is supposed to uphold.

### Part III, first half: clox front end and values (chapters 14-23)

- **Bytecode as the middle way** (ch. 14): a chunk is "a sort of compact
  serialization of the AST", kept with constants and a separate line table,
  because "line information is only used when a runtime error occurs".
- **Single-pass compiling constrains the language** (ch. 17): the language
  must need little surrounding context to compile a piece of syntax; Pratt
  parsing drives precedence from a table.
- **Binding time decides what survives** (ch. 21-22). Globals are late
  bound and keep their names in the constant table; a local's name "never
  leaves the compiler to make it into the chunk at all", and "Erasing local
  variable names in the compiler is a real issue if we ever want to
  implement a debugger". "One of the biggest hammers in the optimizer's
  toolbox is pulling work forward into the compiler".
- **Structure evaporates; the producer guarantees it** (ch. 23): "the
  explicit nested block structure of the code evaporates"; "goto is the only
  real control flow". The VM does not check that jumps are well nested.
- **Tombstones** (ch. 20, §20.4.5): deleting from an open-addressed table
  leaves a marker with "some of the characteristics of a present entry, and
  some of the characteristics of an empty one", so probe chains through the
  deleted slot still resolve.
- **Interning** (ch. 20, §20.5): strings deduplicated at creation, so
  pointer equality is value equality.

### Part III, second half: functions, closures, GC, classes, optimization (chapters 24-30)

- **A compiled function is a literal; capture is runtime** (ch. 24-25). A
  function object "forms a bridge between the compile time and runtime
  worlds"; a closure adds what exists only when the declaration executes.
  "Closures capture variables", not values.
- **Upvalues** (ch. 25): a captured local lives on the stack until its
  scope ends and is then moved to the heap behind one indirection, a design
  the author credits to Lua.
- **Reachability as a conservative stand-in for future use** (ch. 26,
  §26.1): memory is in use "if it could possibly be read in the future",
  approximated by tracing from roots. The tricolor invariant: "no black
  node ever points to a white node" (§26.4.1). The intern table holds
  strings by a reference that "should not be considered a root" (§26.5.1).
- **GC bugs are absences** (§26.7): "You’re looking for the absence of code
  which fails to prevent a problem"; the typical cause is a root the
  collector cannot see, since "the C stack is hidden to it". The remedy is
  stress mode, collecting on every allocation.
- **GC tuning is unprincipled** (§26.6): when to collect "is poorly
  answered by the literature"; the growth factor is arbitrary.
- **The VM trusts its compiler** (ch. 28): "The VM trusts its own
  compiler", justified only because no bytecode reaches it any other way;
  the JVM instead verifies.
- **Guarded optimization** (ch. 28-29). "The fundamental creed of
  optimization is: “Thou shalt not break correctness.”" A fast path must
  "Guard the optimized code with some conditional logic that validates that
  the pattern actually applies", or rest on a rule of the language:
  copy-down inheritance "works in Lox because Lox classes are closed".
- **Optimization is empirical** (ch. 30): profile before guessing;
  "benchmarks are only a proxy"; NaN boxing's type tests are "Pretty
  certain, but not strictly guaranteed".

### Design positions (Design Notes, the author's own)

Test the language end to end (14); stack over register bytecode for ease
(15); "parsing doesn't matter", error reporting does (17); syntax "Once
added, you can never take it away, so languages tend to sweeten with time"
(9); explicit declaration, since implicit declaration lets a new outer
variable change old code (8); a fresh loop variable per iteration (25); a
novelty budget, conservative syntax and adventurous semantics (28); the goto
debate conducted on both sides by "pretend math", so that "we’re making
language design and engineering decisions today based on fear" (23).

## Assumptions

Lox is designed for this implementation: dynamically typed, closed classes,
strictly nested blocks, one token of lookahead. Single-threaded, one
compiler, one VM. Performance figures are the author's machine and toy
benchmarks. NaN boxing assumes 48-bit pointers and IEEE 754 doubles.

## Concepts

Scanning, lexeme, token, maximal munch; context-free grammar, AST,
expression problem, Visitor pattern; recursive descent, Pratt parser,
precedence, panic mode, error production; environment, lexical scope,
resolver pass, side table; desugaring; bytecode, chunk, constant pool, line
table, stack VM, call frame; single-pass compiler, backpatching, stack
effect; tagged union, NaN boxing; open addressing, tombstone, interning;
closure, upvalue; reachability, root, mark-sweep, tricolor invariant, weak
reference, generational hypothesis; superinstruction, copy-down
inheritance; bootstrapping, self-hosting.

## Bearing on the record

- **[QUESTION-572](../questions.d/QUESTION-572.md)** (when a compiled procedure keeps earlier work without the
  intelligence that produced it): the book is the literal case. Compiling
  keeps behaviour and the data the runtime needs, a thin provenance kept
  only for failure (line numbers, function names), and late-bound names; it
  discards surface form, tree structure, local names and the derivation of
  each resolution. The consuming stage trusts the producing one, and the
  book's remedy is to assert the contract between them. But clox recompiles
  from source on every run ("First, we pass the source code to the
  compiler"): the producer is kept and authoritative, and the product is
  disposable. The loss the question asks about occurs when the product
  outlives or replaces its producer, the bootstrapped or binary-only case
  of [LIT-2332](../literature.d/LIT-2332.md), not in compiling as such. A dated note on the question says
  so.
- **[CLAIM-1832](../claims.d/CLAIM-1832.md), [CLAIM-1740](../claims.d/CLAIM-1740.md), [CLAIM-1341](../claims.d/CLAIM-1341.md), [CLAIM-1596](../claims.d/CLAIM-1596.md)**: parallels, not
  evidence. The record's "compiled" guidance and heuristics have a literal
  counterpart here, and the book adds two things the claims leave
  implicit: a compiled shortcut stays safe only by a guard or by a rule
  that keeps its assumption true; and a debug side table is the deliberate
  provenance a compiled form keeps so its failures can be traced. Dated
  notes on each.
- **[CLAIM-761](../claims.d/CLAIM-761.md)** (stored work): the resolver's hop count, copy-down
  inheritance and the superinstruction are literal stored work, each with
  the conditions the claim's guards name. Independent evidence by instance
  (`corroborates`, from [THEORY-tmpnar6x](../theory.d/THEORY-tmpnar6x.md)).
- **[CLAIM-1412](../claims.d/CLAIM-1412.md), [CLAIM-1389](../claims.d/CLAIM-1389.md), [CLAIM-1361](../claims.d/CLAIM-1361.md)** (the record's forgetting line,
  which borrows from garbage collection): chapter 26 is the original. It
  qualifies [CLAIM-1412](../claims.d/CLAIM-1412.md): a collector's worst failures come from roots it
  cannot see. Dated notes.
- **[QUESTION-567](../questions.d/QUESTION-567.md)** (what removal must leave behind): the tombstone is the
  data-structure answer, a removal that leaves a marker so chains through
  it still resolve. Parallel; dated note.
- **[QUESTION-564](../questions.d/QUESTION-564.md)** (grammar migration): syntax once added is never taken
  away, and languages migrate by new languages. Parallel; dated note.
- **[LIT-2332](../literature.d/LIT-2332.md), [THEORY-1560](../theory.d/THEORY-1560.md)**: background. The book defines bootstrapping and
  lets clox's VM trust its compiler unchecked, the trust Thompson's attack
  exploits; it says nothing on trusting binaries. A dated note on
  [THEORY-1560](../theory.d/THEORY-1560.md).

## Limitations

- Performance claims rest on one machine and toy benchmarks; "fast enough
  for real-world production use" is asserted.
- The book's code does not contain the resolver-interpreter assertions it
  recommends; their correspondence is asserted.
- The resolver secures static binding for locals only; globals stay
  dynamic, and the book does not say that its rule that a use "always
  refers to the same declaration" therefore fails for them.
- Lox's suitability for single-pass compiling holds by construction.
- The desugaring of `<=` as `!(a > b)` is wrong for NaN, and the book says
  so and sets it aside.
- The bit-mask identity for hash probing is asserted, not shown; GC
  thresholds are "arbitrary"; some GC bugs are left in on purpose.
- The goto Design Note faults Dijkstra for unsupported argument, concedes
  its own counter is weak, and closes on a charge given without evidence.

## Note of 2026-12-13: Kildall (1973), read

Parallel ([NOTE-tmpa3yrd](NOTE-tmpa3yrd.md)). Resolving once what does not depend on runtime
is a static analysis that must hold on every path; Kildall gives the
general frame. Nystrom's reachability as "a conservative stand-in for
future use" is the heap's version of Kildall's "could possibly be
referenced".

## Note of 2026-12-13: Weiser (1984), read

Parallel ([NOTE-tmp6egnq](NOTE-tmp6egnq.md)). An AST "elides productions that aren't needed
by later phases"; slicing is discarding relative to a stated consumer,
licensed by preserving one projection of meaning.

## Note of 2026-12-13: Chaitin (1982), read

Parallel ([NOTE-tmp7jf4l](NOTE-tmp7jf4l.md)). Upvalues move a live local from stack to heap
behind one indirection, a demotion that keeps the value correct; Chaitin
is the register machine's version, and the cost Nystrom's preference for
a stack machine avoids.

## Note of 2026-12-13: Pfenning and Platzer (2013), read

Parallel ([NOTE-tmp2lth6](NOTE-tmp2lth6.md)). "GC bugs are absences", a root the collector
cannot see: the hidden effect that neededness seeds from.

## Note of 2026-12-13: Lieberman and Hewitt (1981), Ungar (1984) and Hayes (1997), read

Parallels. The book's generational Design Note restates Lieberman and
Hewitt's premise ([NOTE-tmp388wa](NOTE-tmp388wa.md)), and its promotion "after often just a
single collection" is Ungar's tenuring with a threshold of one
([NOTE-tmph2o1v](NOTE-tmph2o1v.md)). The clox string table is the weak container Hayes starts
from ([NOTE-tmpech7c](NOTE-tmpech7c.md)), cleared between mark and sweep as his tombstoning
clears weak slots. The note is the assistant's (Claude, in this session).
