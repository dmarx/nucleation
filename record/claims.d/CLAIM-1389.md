---
number: 1389
status: Proposed
formerly:
- CLAIM-tmpby6hz
title: 'Retention requirements join over an entry''s uses'
statement: >-
  Instead of scoring entries by relevance, a record can let each use of an
  entry impose a minimum retention requirement, a pair of an availability
  (cold below warm below hot) and a fidelity (stub below capsule below
  full), set by the kind of relation through which it is used, and take an
  entry's requirement as the componentwise join of the requirements its
  uses impose, propagated over the relation graph to a fixed point with
  pins as lower bounds and unclassified relations defaulting to
  conservative retention; the result states the least the declared
  organization obliges the record to keep and prescribes no deletion
version: 2
history:
- version: 2
  date: '2026-12-22'
  note: >-
    A "What it does not say" section added, from the readings of Weiser
    (NOTE-2571) and of Pfenning and Platzer (NOTE-2567), moved from their
    dated notes of 2026-12-13: a use imposes its relation's requirement
    only when its user is itself required, and the table carries no
    control channel. The statement is unchanged.
role: thesis
warrant: interpretive
defeated_if: >-
  A requirement the record's own relations impose that is not monotone in
  the order (for instance, one that is met by keeping one of two entries
  but not both), so that no join gives the least requirement; or a showing
  that the requirements per relation kind cannot be fixed without
  deciding entry by entry, so that the propagation saves no judgment.
tags:
- databases
- software-engineering
- logic
date: '2026-11-26'
line:
- record-as-apparatus
- records-of-inquiry
bears_on:
- QUESTION-552
uses:
- TERM-186
summary: >-
  A29 §§2 and 15 of the exchange "Alignment consequences brainstorm"
  (ChatGPT, 2026-11-26). From weak references and ephemerons: "not every
  reference must keep its target alive", and the record's typed relations
  could carry "references that specify retention requirements", so that
  "Connectivity and retention pressure become separate properties". The
  join, r(e) = ⋁ over uses u of r_u(e), is "a small abstract
  interpretation over the record's relation graph". [CLAIM-1448](CLAIM-1448.md), the
  assistant's, shows it cannot express alternative support (A29 §16), so
  the defeated_if is met for that case and the claim stands for
  conjunctive requirements. The wording is A's (ChatGPT, in the exchange
  of 2026-11-26); adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations ARG-336, ARG-338, THEORY-2670, THEORY-2678 — Proposed; readings and arguments of the forgetting lead, cited with their standing -->
<!-- pattern-ok-file: retired-citations CLAIM-1448 — Proposed; filed from the same exchange on 2026-11-26 -->

# CLAIM-1389: Retention requirements join over an entry's uses

## Retention semantics per relation

A29 §2 proposes defaults for the relations the record's `luria.yaml`
declares (all of which exist):

| Existing relation | Candidate retention semantics |
|---|---|
| `rests_on` | Preserve the load-bearing content and grounds needed for reconsideration |
| `grounds` | Preserve evidence and its relevant provenance |
| `uses` | Preserve the definition or capability actually used |
| `corroborates` | Retain according to the independent evidential contribution |
| `complements` | Weak association; does not necessarily require hot availability |
| `bears_on` | Weak or conditional relevance to an inquiry |
| `integrates` | Potential consolidation opportunity |
| `superseded_by` | Historical continuity and navigation to the successor |
| `objects_to` | Preserve the challenge and its relationship to the challenged position |

"These would be candidate defaults, not universal semantics." A `rests_on`
need not make its whole target hot: "It might require only a specific
proposition to remain cheaply accessible, while its complete justification
remains recoverable."

## The join

A29 §15. With fidelity ordered stub ⪯ capsule ⪯ full and availability
cold ⪯ warm ⪯ hot, an entry's minimum requirement is

  r(e) = ⋁_{u ∈ Uses(e)} r_u(e),

componentwise. "Each edge would propagate an availability or fidelity
constraint. Cycles could be evaluated to a fixed point. An explicit pin
would impose a lower bound. An unresolved classification could default to
conservative retention." The fixed point exists: the lattice is finite and
the propagation, if each edge's requirement is monotone in its source's,
is monotone, so iteration from the bottom reaches the least fixed point
(the assistant's note; textbook).

"The result would not prescribe what must be deleted. It would describe the
minimum maintenance obligations imposed by the declared organization. That
is an attractive separation between mechanical inference and institutional
judgment."

A's own caveat, in the widget's caption: the model "assumes one common
representation. Separate hot capsules and recoverable full archives can
satisfy some combinations more cheaply."

## Where it fails

A29 §16: "An argument may depend on two premises jointly, or it may have
two independently sufficient grounds. Those structures are not
equivalent." [CLAIM-1448](CLAIM-1448.md) shows the second has no least requirement, so
no join computes it.

## What it does not say

- **That a use imposes its requirement whatever its user's.** The table
  gives what a relation requires of its target when its source is itself
  required. A `rests_on` from an entry nothing needs imposes nothing, as
  neededness passes a requirement through a use only when the user is
  needed (Pfenning and Platzer, [NOTE-2567](../notes.d/NOTE-2567.md)) and a slice makes an operand
  relevant only if what it defines is (Weiser, [NOTE-2571](../notes.d/NOTE-2571.md)). Read
  unconditionally, the propagation computes a greater fixed point and
  keeps clusters of entries that require one another, which is reference
  counting ([NOTE-2574](../notes.d/NOTE-2574.md)).
- **That relations are the only channel.** Weiser's slices keep a branch
  because it decides whether a kept statement runs. The record's analogue,
  an entry kept because it decides whether another is in force, is in no
  row of the table, so the join does not compute what that channel
  requires.

## Note of 2026-12-13: Nystrom, Crafting Interpreters, read

Crafting Interpreters ([LIT-4172](../literature.d/LIT-4172.md), [NOTE-2566](../notes.d/NOTE-2566.md), §26.5.1) shows what a
weak relation costs in a collector: the string table holds strings by a
reference that "should not be considered a root", and the dangling entries
must then be cleared at a set moment, between marking and sweeping. A
record that lets a weak relation impose no retention requirement needs the
matching step, or it is left with references to entries it no longer
keeps. A parallel.

## Note of 2026-12-13: Bacon, Cheng and Rajan (2004), read

Bacon, Cheng and Rajan ([LIT-4176](../literature.d/LIT-4176.md), [NOTE-2574](../notes.d/NOTE-2574.md)) write collection as a
fix-point: ρ(x) = [x : x ∈ R] ⊎ [(w, x) : (w, x) ∈ E ∧ ρ(w) > 0] (§3.2,
eq. 1), and "we wish to collect the garbage identified by the least
fix-point"; counting computes the greatest, which keeps the cyclic garbage
(§3.4). This claim's join is the same propagation over a lattice. A
qualification, in parallel: an edge must impose its requirement only when
its source is itself required (as eq. 1 counts an edge only from a counted
source), and the iteration must start from the bottom with pins as the only
roots. A use that imposes its requirement whatever its user's, or an
iteration started from conservative retention, computes a greater fixed
point and keeps clusters of entries that require one another, which is
reference counting. The claim's text already asks for monotonicity in the
source and iteration from the bottom; "unclassified relations defaulting to
conservative retention" is safe as a per-edge default, not as a starting
point. No relation written: an analogy.

## Note of 2026-12-13: Kildall (1973), read

Supports the mechanism and qualifies what it computes ([LIT-4189](../literature.d/LIT-4189.md),
[NOTE-2573](../notes.d/NOTE-2573.md), [THEORY-2678](../theory.d/THEORY-2678.md), which corroborates this claim). Kildall's
worklist iteration over a finite semilattice terminates and its result is
independent of processing order; it equals the path-by-path answer only
under his "homomorphism property" (§3, p. 196), whose dual here is that
each relation's requirement rule distributes over the join. With
monotonicity alone, as this claim's body states, the result is the least
fixed point. Argued in [ARG-338](../arguments.d/ARG-338.md).

## Note of 2026-12-13: Weiser (1984), read

Supports and qualifies ([LIT-4186](../literature.d/LIT-4186.md), [NOTE-2571](../notes.d/NOTE-2571.md)); a parallel, so no
relation. Weiser's slices combine by union, S⟨i, A⟩ ∪ S⟨i, B⟩ = S⟨i, A ∪ B⟩
(p. 354), the distributivity that lets per-use requirements be joined.
But his propagation is conditional (an operand becomes relevant only if
what it defines is) and has a second channel, control: a branch is kept
because it decides whether a kept statement runs (p. 354). The table of
relations here carries neither; the record's analogue of control would be
an entry kept because it decides whether another is in force.

## Note of 2026-12-13: Pfenning and Platzer (2013), read

Supports and qualifies ([LIT-4188](../literature.d/LIT-4188.md), [NOTE-2567](../notes.d/NOTE-2567.md)); a parallel, so no
relation. Rules saturated "in an arbitrary order" reach one result (L4
§3). Neededness passes a requirement through a use only when the user is
itself needed (L5 §4, rule N3): "y and z are needed if x is needed in the
remaining computation". A `rests_on` from an entry nothing needs would
then impose nothing, which the per-relation defaults here do not say.

## Note of 2026-12-13: Lieberman and Hewitt (1981) and Hayes (1997), read

Hayes ([NOTE-2575](../notes.d/NOTE-2575.md), [THEORY-2670](../theory.d/THEORY-2670.md)) is the source of the ephemeron this
claim starts from. Supports and extends: an ephemeron's value is traced
only once its key is reached by another route, and the trace repeats until
no queued key is newly reached (p. 180), a fixed-point propagation of a
requirement with two sources joined by "and". That is monotone, so the
claim's least fixed point survives relations whose requirement depends on
a second entry ([ARG-336](../arguments.d/ARG-336.md); the step is the assistant's). Bounds: Hayes's
criterion "presupposes" that "there is no way to ask the table for the
keys" (p. 179); a record can always be searched, so a weak or keyed relation
in it is a declared policy, not a finding that the target cannot be
reached. Lieberman and Hewitt ([NOTE-2568](../notes.d/NOTE-2568.md), §6, p. 13), a parallel: a
weak pointer "does not protect the object pointed to", must "be set to
null" when it goes, and so has "to be controlled"; their first use of one
is an index of all objects of a kind, which is what the record's generated
views are. The note is the assistant's (Claude, in this session).
