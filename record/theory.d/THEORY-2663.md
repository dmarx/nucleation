---
number: 2663
status: Proposed
formerly:
- THEORY-tmpnar6x
promote_when: >-
  A reading of the book in full finds the two implementations doing what
  the title says: resolving before execution what the program text fixes
  (jlox's resolver pass computing each local's scope distance; clox's
  compiler assigning local slots, resolving variables as local, upvalue or
  global, and copying inherited methods down at class declaration), and
  justifying each such early settlement by a restriction of the language
  (closed classes, lexical scope) or by a runtime check that falls back to
  the general path (`OP_INVOKE`'s check for a shadowing field). Whether
  the techniques are optimal, or the performance figures general, is not
  asked.
title: 'An interpreter settles ahead of time what the program text fixes, safely only under a restriction or a guard'
statement: >-
  Nystrom builds a language implementation as a pipeline of
  representations, each discarding what later stages do not need, in
  which work that does not depend on runtime state (which declaration a
  variable names, where its value lives, which method a class inherits) is
  settled once before execution and trusted by the later stage without
  rechecking, and in which every such shortcut is kept correct either by a
  rule of the language that keeps its assumption true or by a runtime
  guard that falls back to the general path
version: 1
tags:
- software-engineering
date: '2026-12-13'
source:
- LIT-4172
bears_on:
- QUESTION-572
corroborates:
- CLAIM-761
summary: >-
  Nystrom's Crafting Interpreters ([NOTE-2566](../notes.d/NOTE-2566.md)), as an account of what
  an implementation fixes early and how it keeps that safe. It is the
  literal case behind the record's metaphor of compiling ([QUESTION-572](../questions.d/QUESTION-572.md)),
  and an instance of stored work ([CLAIM-761](../claims.d/CLAIM-761.md)).
---

<!-- pattern-ok-file: retired-citations THEORY-1560 — not in force; an entry this reading runs parallel to, added in the review of the upkeep sweep of 2026-12-21 -->
# THEORY-2663: An interpreter settles ahead of time what the program text fixes, safely only under a restriction or a guard

## The account

Each phase of an implementation transforms the program into a
representation "where the semantics ... become more apparent", and drops
what later phases do not need: whitespace, comments, unneeded productions,
block structure, local names ([NOTE-2566](../notes.d/NOTE-2566.md)). Whatever "doesn’t rely on
state that’s only available at runtime" can be settled once: jlox's
resolver computes how many environments separate a use from its
declaration; clox's compiler assigns stack slots, decides whether a
variable is local, upvalue or global, resolves `super` statically, and
copies inherited methods into the subclass at declaration. The later stage
trusts the result ("The VM trusts its own compiler").

Each shortcut holds under a condition. Copy-down inheritance "works in Lox
because Lox classes are closed"; the `OP_INVOKE` superinstruction checks at
runtime that no field shadows the method and falls back otherwise, under
"The fundamental creed of optimization is: “Thou shalt not break
correctness.”" Where a condition cannot be secured, the work stays at
runtime: globals are looked up by name, types are checked when values meet.

## Evidence

The book's two implementations, built in full in the text. It is a craft
text: the account is shown by construction and the author's argument, not
tested against alternatives, and its performance figures come from toy
benchmarks on one machine.

## What it bears on

[QUESTION-572](../questions.d/QUESTION-572.md): what literal compiling keeps and discards, and that the
producer, source and compiler, is normally kept and re-run, so the product
is disposable. [CLAIM-761](../claims.d/CLAIM-761.md): settling once what would be recomputed on every
use is stored work, with the costs the claim's guards name (the coupling
between resolver and interpreter, the restriction that keeps copy-down
valid).

## Parallels

- [THEORY-1560](THEORY-1560.md): background: the book defines bootstrapping, after which "you can discard the original one compiled from the other compiler" (§1.3), which is what leaves a binary descended only from earlier binaries of itself, and clox's VM runs bytecode unchecked because "The VM trusts its own compiler" (ch. 28); the JVM's load-time verification guards against crafted bytecode, not a subverted compiler. Nothing on trusting binaries.

