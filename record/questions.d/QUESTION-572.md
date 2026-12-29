---
number: 572
status: Open
formerly:
- QUESTION-tmp1irgc
title: 'When does a compiled procedure embody earlier intellectual work without preserving the developmental intelligence that produced it, and how would one tell?'
short_label: "Do routines still think?"
version: 1
tags:
- epistemology
- design-rationale
date: '2026-12-04'
line:
- record-as-apparatus
- self-correction
summary: >-
  A's, from the outstanding tensions of the synthesis "The governance of
  becoming" ("intelligence versus its retained products"). A stored
  constraint can replace later work ([CLAIM-761](../claims.d/CLAIM-761.md)), and a governed record
  compiles regulatory operations (the configuration claims filed with this
  question). A record could then keep the products of its inquiry while
  losing the capacity that would revise them. The wording is A's; adopting
  it is the owner's call.
---
<!-- pattern-ok-file: retired-citations THEORY-2663 — Proposed; the reading of Crafting Interpreters filed with this entry, and the entries it bears on, cited with their standing -->
<!-- pattern-ok-file: retired-citations CLAIM-1036, CLAIM-1423 — Proposed, Rejected or new; entries this filing cites as open -->

# QUESTION-572: When does a compiled procedure embody earlier intellectual work without preserving the developmental intelligence that produced it, and how would one tell?

The other tensions A lists map to held entries. Prediction against discovery is [QUESTION-558](QUESTION-558.md). Development against optimization is [CLAIM-1423](../claims.d/CLAIM-1423.md) and [CLAIM-1036](../claims.d/CLAIM-1036.md). Regulatory efficacy against legitimate authority is [LEAD-254](../leads.d/LEAD-254.md). Openness against stability is [TERM-128](../terms.d/TERM-128.md).

## Note of 2026-12-13: Nystrom, Crafting Interpreters, read

Nystrom's *Crafting Interpreters* ([LIT-4172](../literature.d/LIT-4172.md), [NOTE-2566](../notes.d/NOTE-2566.md)) is the
literal case the question's metaphor borrows, and it bears on both halves.
It is evidence on the question, so [THEORY-2663](../theory.d/THEORY-2663.md) `bears_on` it.

What compiling keeps and discards. A compiled chunk keeps behaviour and
what the runtime needs: code, constants, late-bound names (globals keep
theirs). It keeps a thin provenance used only on failure, a line table,
because "line information is only used when a runtime error occurs". It
discards surface form, tree structure ("the explicit nested block structure
of the code evaporates"), local names ("Erasing local variable names in
the compiler is a real issue if we ever want to implement a debugger"), and
the derivation of each resolution, of which only a scope distance or slot
number survives. What survives is decided by binding time: what stays late
bound keeps its name and can be rebound; what is settled early is erased
unless a side table is kept on purpose.

How one would tell. The book's remedy for a later stage that trusts an
earlier one is to "explicitly assert" the contract between them (ch. 11),
and its test of a compiled form is what it can report when it fails: in
clox, a line, not a name, not a reason.

A qualification. In literal compiling the producer is not lost. clox
recompiles from source on every run ("First, we pass the source code to
the compiler"); source and compiler stay the authority and the product is
disposable. The loss the question asks about happens when the product
outlives or replaces its producer: a bootstrapped compiler, once "you can
discard the original one compiled from the other compiler", or Thompson's
binary-only Trojan ([LIT-2332](../literature.d/LIT-2332.md)). So the metaphor fits the question only for
products kept without their sources, which narrows what "compiled" should
mean here. This is a reading, not an answer.
