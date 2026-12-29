---
number: 1412
status: Proposed
formerly:
- CLAIM-tmpi0o8t
title: 'Liveness is relative to roots, and partly developmental'
short_label: "Liveness needs roots"
statement: >-
  Which of a record's entries are live is relative to a declared set of
  roots, the activities the record has chosen to maintain, and to the
  relations followed from them, not to how often entries are cited: tracing
  from roots finds what present work reaches, where counting references
  keeps alive a cluster of obsolete entries that cite one another; but
  tracing establishes only referential and operational liveness, while
  corrective, developmental and normative liveness cannot be read from the
  graph, so an entry no root reaches is a candidate for review and not for
  disposal
version: 1
role: thesis
warrant: interpretive
defeated_if: >-
  A record in which entries unreachable from any declared root at one date
  later became load-bearing no more often than reachable ones, so that
  reachability does settle developmental liveness in practice; or one in
  which reference counts pick out what later work used as well as tracing
  from roots does.
tags:
- databases
- software-engineering
- design-rationale
date: '2026-11-26'
line:
- records-of-inquiry
- record-as-apparatus
bears_on:
- QUESTION-552
summary: >-
  A29 §§1, VIII and the opening of the exchange "Alignment consequences
  brainstorm" (ChatGPT, 2026-11-26), on the owner's request to "double
  click on the garbage collection idea" (U16). "A conventional garbage
  collector preserves objects that a computation can still access. An
  epistemic garbage collector must preserve distinctions that an
  organization may still have reason to make." Roots are not "all Active
  claims", which "would confuse endorsement with ongoing organizational
  relevance". A's five kinds of liveness are referential, operational,
  corrective, developmental and normative. The wording is A's (ChatGPT, in
  the exchange of 2026-11-26); adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations ARG-331, ARG-333, ARG-335, ARG-339, THEORY-2664, THEORY-2668, THEORY-2669, THEORY-2676, THEORY-2677 — Proposed; readings and arguments of the forgetting lead, cited with their standing -->
<!-- pattern-ok-file: retired-citations CLAIM-1389, CLAIM-1448, CLAIM-1361 — Proposed; held and filed claims cited -->

# CLAIM-1412: Liveness is relative to roots, and partly developmental

## The claim

A29 §1. A tracing collector "begins with a set of roots and follows
references from them". For the record: "what are the roots of a living body
of inquiry?" A's candidates: current manuscripts, ongoing experiments,
explicitly maintained research questions, foundational commitments,
unresolved consequential objections, and protected alternative
perspectives.

Against reference counting: "An entire cluster of obsolete claims might
cite one another extensively. Reference counting would regard all of them
as highly connected. Root-based tracing would recognize that none
contributes to the activities we have explicitly chosen to maintain." In a
collector the same point is that counting cannot reclaim cycles.

The limit, in A's words: tracing "proves only that it is not reachable
through the declared maintenance relations from the current root set. That
is sufficient evidence for a *review candidate*, not for permanent
disposal."

## Five kinds of liveness

A29 VIII:

| Kind of liveness | Interpretation |
|---|---|
| Referential | Something currently depends on the object |
| Operational | The object supports present activity |
| Corrective | It supports possible reconsideration |
| Developmental | It can support the formation of new activity |
| Normative | There are independent reasons to preserve it |

"The last three cannot be adequately inferred from citation topology
alone." A collector's reachability is a conservative stand-in for future
use because future use is undecidable; the record has a further problem,
that "A new root can emerge around something that had no path from any
existing root."

## Developmental loss

A29 VIII states what a forgetting operation F costs as a change in the
inquiries realizable within a budget B and horizon T, from Q_{B,T}(R) to
Q_{B,T}(F(R)). "Forgetting can contract that set by destroying useful
knowledge. But it can also expand it by reducing retrieval costs,
eliminating redundant work, and enabling new abstractions. Neither outcome
is guaranteed."

## Where the record already stands

Protected alternative perspectives as roots are [CLAIM-1148](CLAIM-1148.md)'s maintained
nuclei. Corrective liveness is what [CLAIM-664](CLAIM-664.md)'s report on retirement
serves. [CLAIM-1389](CLAIM-1389.md) is A's proposal for propagating requirements from
roots; [CLAIM-1448](CLAIM-1448.md) marks where it fails. [CLAIM-1361](CLAIM-1361.md) is A's
hypothesis on how long entries stay live.

## Note of 2026-12-13: Nystrom, Crafting Interpreters, read

Chapter 26 of Crafting Interpreters ([LIT-4172](../literature.d/LIT-4172.md), [NOTE-2566](../notes.d/NOTE-2566.md)) is the
original of this claim's borrowing: memory is in use "if it could possibly
be read in the future", approximated conservatively by tracing from roots.
It adds a point the claim lacks and that strengthens its "review
candidate, not disposal": a collector's worst failures come from roots it
cannot see ("the C stack is hidden to it"), and its bugs are absences,
"the absence of code which fails to prevent a problem". Under the heading
"Less obvious roots" the book adds the compiler's functions in progress
and the open upvalues. For a record, work kept alive by references outside its graph,
such as a manuscript in progress or the owner's intent, is the hidden
root. The book's remedy, collecting on every allocation to expose such
bugs, has a counterpart in firing a guard ([DP-4](../../docs/design-principles.md#dp-4)). A qualification by
analogy.

## Note of 2026-12-13: Bacon, Cheng and Rajan (2004), read

Bacon, Cheng and Rajan ([LIT-4176](../literature.d/LIT-4176.md), [NOTE-2574](../notes.d/NOTE-2574.md), [THEORY-2669](../theory.d/THEORY-2669.md)) are
the source of this claim's contrast, and they split it. **Supported, by
analogy:** reference counting computes the greatest and tracing from roots
the least solution of one fix-point equation, "The set difference between
these two solutions comprises the cyclic garbage" (§3.4); a cluster of
obsolete entries citing one another is exactly what counting keeps and
tracing frees ([ARG-335](../arguments.d/ARG-335.md)). **Qualified:** the collectors' counting is not
"how often entries are cited". It asks only whether something itself
counted refers to an object, both methods count the roots, and "in the
absence of cycles, reference counting computes the graph complement of
tracing" (§3.1). Roots against citation frequency contrasts tracing with a
popularity score that neither method is.

## Note of 2026-12-13: Wilson (1992), read

Wilson ([LIT-4178](../literature.d/LIT-4178.md), [NOTE-2570](../notes.d/NOTE-2570.md), [THEORY-2664](../theory.d/THEORY-2664.md)) states the premise of
a collector's guarantee: an unreachable object is garbage "because there is
no legal sequence of program actions that would allow the program to reach
that object" (§1.2, p. 3). The developmental liveness of this claim is that
premise failing in a record, where any filing may cite any entry. Supports
"a candidate for review and not for disposal", by contrast ([ARG-339](../arguments.d/ARG-339.md)).
Wilson also confirms that counting is a conservative approximation of
reachability (§2.1).

## Note of 2026-12-13: Dijkstra, Lamport, Martin, Scholten and Steffens (1978), read

Dijkstra et al. ([LIT-4187](../literature.d/LIT-4187.md), [NOTE-2578](../notes.d/NOTE-2578.md), [THEORY-2668](../theory.d/THEORY-2668.md)) prove their
concurrent collector correct using that the mutator "leaves garbage
garbage" (§4, p. 971). A record's filers can revive any entry, so no such
proof applies to it. Supports the claim's limit, by contrast, with Wilson
([ARG-339](../arguments.d/ARG-339.md)).

## Note of 2026-12-13: Kildall (1973), read

Background ([LIT-4189](../literature.d/LIT-4189.md), [NOTE-2573](../notes.d/NOTE-2573.md)). Kildall's liveness is relative to
declared entries and exits and conservative by construction: "A variable
v is live at a node N if v could possibly be referenced in an expression
subsequent to node N" (§6, p. 200). The only deletion the paper licenses
is a node no entry reaches. The self-feeding case is the next note's.

## Note of 2026-12-13: Pfenning and Platzer (2013), read

Supports and narrows ([LIT-4188](../literature.d/LIT-4188.md), [NOTE-2567](../notes.d/NOTE-2567.md), [THEORY-2677](../theory.d/THEORY-2677.md), which
corroborates this claim). Liveness keeps a variable whose value only
feeds itself: "z is live in the loop (and before it) even though the
value of z does not influence the final value returned" (L5 §3). Only
neededness, seeded where "an instruction they are involved in may have an
effect" (L5 §4) and passed back through needed users, finds it dead. The
analogy supports this claim's contrast with counting and narrows its
tracing: reachability from roots over any relation still keeps what a
root merely uses. Argued in [ARG-331](../arguments.d/ARG-331.md).

## Note of 2026-12-13: Weiser (1984), read

Supports, with a qualification ([LIT-4186](../literature.d/LIT-4186.md), [NOTE-2571](../notes.d/NOTE-2571.md),
[THEORY-2676](../theory.d/THEORY-2676.md), which corroborates this claim). What may be dropped is
relative to a declared criterion; slicing deletes nothing from the
original; the guarantee covers only the declared projection, on halting
runs. But the dataflow slice can keep a statement that "can have no
effect" on the criterion (Fig. 3, pp. 354-355): reachability over-keeps
even for referential liveness, which supports "a candidate for review and
not for disposal".

## Note of 2026-12-13: Lieberman and Hewitt (1981), Ungar (1984) and Hayes (1997), read

Lieberman and Hewitt ([NOTE-2568](../notes.d/NOTE-2568.md)) qualify the contrast with counting:
their entry tables "are analogous to reference counts" and "would inherit
the same inability to deal with circular structures", cured only by
condemning a region with all younger ones "from time to time" (§5, p. 12).
A record reviewed tier by tier, taking references from other tiers as
roots, keeps a self-citing cluster that spans tiers until a whole review
([ARG-333](../arguments.d/ARG-333.md)). Ungar ([NOTE-2577](../notes.d/NOTE-2577.md), §6.1), a parallel: counting "cannot
reclaim cycles of unreachable objects". Hayes ([NOTE-2575](../notes.d/NOTE-2575.md)) supports
"review candidate, not disposal": the collector reports objects as "almost
collectable" and the application acts. He also makes liveness relative to
operations as well as roots: a pair should go when "no series of "get
value" operations starting with an object reachable without the tables
could reach the key" (p. 179). The note is the assistant's (Claude, in
this session).
