---
number: 218
status: Open
formerly:
- QUESTION-tmplru2n
title: 'Can a collective mode that is dynamically closed, but is not a weakly coupled block of the units carrying it, be one system, and if so what should a boundary test take as the unit: a subset of members or a function of the whole state?'
short_label: "Is a closed mode a unit?"
version: 3
history:
- version: 3
  date: '2026-11-23'
  note: note
tags:
- individuation
- complex-systems
- mathematics
date: '2026-10-19'
line: distributed-agency
refines:
- QUESTION-035
summary: >-
  A5 of the exchange of 2026-10-19 on coarse-to-fine processes, its
  candidate Q2: "Does organizational unity require a subsystem boundary, or
  can it arise from a dynamically closed collective mode distributed
  across multiple otherwise entangled subsystems?" [CLAIM-388](../claims.d/CLAIM-388.md) shows
  the two come apart; [CASE-120](../cases.d/CASE-120.md) is the construction. The question is
  which of them the record's "one system" should track.
---
<!-- pattern-ok-file: retired-citations CASE-334, CLAIM-904 — new; LEAD-083's study and claim of 2026-11-22 -->
<!-- pattern-ok-file: retired-citations THEORY-2014 — Proposed; cited in this filing of 2026-11-19 -->
<!-- pattern-ok-file: retired-citations CLAIM-157, THEORY-257 — Proposed; open claims and readings named for context, nothing here rests on their being settled -->
# QUESTION-218: Can a collective mode that is dynamically closed, but is not a weakly coupled block of the units carrying it, be one system, and if so what should a boundary test take as the unit: a subset of members or a function of the whole state?

## Why it is a question

[CLAIM-157](../claims.d/CLAIM-157.md)'s unit is already a projector, "the pair's joint mode, not
either member" ([CLAIM-164](../claims.d/CLAIM-164.md)), but it is found by grouping members into a
block whose edge is weakly coupled. [THEORY-257](../theory.d/THEORY-257.md)'s candidates are "linear
subspaces mixing all units, not partitions". A5, after Shpak et al.
([LIT-1242](../literature.d/LIT-1242.md), read in [NOTE-979](../notes.d/NOTE-979.md)): aggregation, a map whose dynamics close, is not
decomposition, a split into weakly coupled subsets, and "systems that are
both aggregable and decomposable are a special case."

[CLAIM-388](../claims.d/CLAIM-388.md) makes the split exact. In [CASE-120](../cases.d/CASE-120.md), with uniform
coupling, the sum of all units is closed at every coupling strength, and
no partition is nearly decomposable. So a block test finds nothing below
the whole and a closure test finds the mode.

## What the record holds

- [CLAIM-157](../claims.d/CLAIM-157.md), [CLAIM-164](../claims.d/CLAIM-164.md) and [THEORY-661](../theory.d/THEORY-661.md) on the block side.
- [THEORY-257](../theory.d/THEORY-257.md) and [THEORY-733](../theory.d/THEORY-733.md) on the closure side.
- A third kind of unit, from Shpak et al. ([THEORY-755](../theory.d/THEORY-755.md), read
  2026-10-20): a partition of members whose block sums jointly close, which
  happens iff the partition is column-equitable, while the blocks interact
  strongly. In [CASE-120](../cases.d/CASE-120.md) every partition is one. It is a grouping of
  members, as a block is, and closed, as a mode is, and it is neither.
- Published cases of the same kind ([NOTE-977](../notes.d/NOTE-977.md)). On a single-peak
  fitness landscape, Hamming-distance classes aggregate exactly although
  their members "did not communicate with one another at all". Schema
  marginals close on the linkage-equilibrium manifold although rates
  between classes are as large as rates within them.
- Coarse levels of an operator ([THEORY-758](../theory.d/THEORY-758.md), diffusion wavelets). Each
  level is an exactly closed subspace, but its localized basis is a choice
  the level does not fix. On three tight clusters the localized scaling
  functions each sat on one cluster. On a circle, with no gap, no
  localized coarse basis exists. So closure belongs to the subspace, and
  blockhood to a basis that only a gap supplies, as [CLAIM-157](../claims.d/CLAIM-157.md) and
  [CLAIM-164](../claims.d/CLAIM-164.md) would have it.
- Rosas et al. (2024, [LIT-1306](../literature.d/LIT-1306.md), read in [NOTE-1030](../notes.d/NOTE-1030.md)) take the
  unit to be a function of the whole state, up to computational
  equivalence. Informational closure, causal closure and Barnett–Seth
  dynamical independence coincide ([THEORY-820](../theory.d/THEORY-820.md)); for a partition of a
  Markov chain, closure is strong lumpability, the equitable condition of
  [THEORY-755](../theory.d/THEORY-755.md) on Pᵀ ([THEORY-822](../theory.d/THEORY-822.md)). Two warnings: closure is cheap, since
  an i.i.d. noise component is closed; and two closed coarse-grainings
  taken together need not be closed, contrary to the paper's sublattice
  claim. The paper offers no independent mark of unity.
- [CLAIM-157](../claims.d/CLAIM-157.md)'s guard: clearing a test is not being an agent or a self. A5
  kept it: "A newly discovered distributed collective mode should not
  automatically be treated as an individual, much less an agent."

## What would count as an answer

A5's table gives the four cells: strong block and strong closure, block
without closure, closure without block, neither. An answer says which cells
the record's "one system" covers, with an independent mark of unity
([CLAIM-157](../claims.d/CLAIM-157.md)'s compensation under perturbation, or entrainment) measured in a
closure-without-block case. If the mode compensates and entrains and the
block test misses it, that meets [CLAIM-157](../claims.d/CLAIM-157.md)'s `defeated_if` ("forms that do
compensate and entrain but never clear it"). If it does not, the block is
the better unit and closure tracks something else.

## Note of 2026-10-21: closure gives no mereology, and is monotone in neither direction

The exchange of 2026-10-20 (A6–A9) built its paper on the two warnings
this question already records from [THEORY-820](../theory.d/THEORY-820.md). A6 called the second "the
biggest discovery". Two facts were checked from the exact three-bit chain.
(A, C) and (B, C) are closed, though (A, B) is not, and A⊕B, a coarsening
of (A, B), is not closed (1 bit), so the closed coarse-grainings are
neither upward- nor downward-closed in the refinement order. That is filed
as [CLAIM-409](../claims.d/CLAIM-409.md), with the reason: refinement changes the future that
closure asks to be predicted. A8 and A9 drew from this that closure
"cannot be a sufficient criterion" of a unit or an agent, which is this
question's open half and [CLAIM-157](../claims.d/CLAIM-157.md)'s guard, and offered no independent
mark of unity either. [TERM-068](../terms.d/TERM-068.md) separates the senses of "closure" the
exchange ran together.

## Note of 2026-11-19: the exchange "Topological protection explained"

[THEORY-1065](../theory.d/THEORY-1065.md)'s balanced partitions belong with the third kind of unit this question records. They are classes of members fixed by equal inputs from each class, with no requirement that members of a class be coupled to one another. The condition is the dual of [THEORY-755](../theory.d/THEORY-755.md)'s: in the linear case a balanced partition makes the subspace where each class is synchronized invariant, while a column-equitable one makes the block sums close. Gili and colleagues ([THEORY-2014](../theory.d/THEORY-2014.md), read) use them as functional units of a language network, though their pipeline assumes that the synchrony cluster and the fibre coincide. A29 §3 adds a caution the record had in general form: a fibration gives an invariant synchrony subspace, not a closed quotient of states off it.

A29 §3 also gives a two-line case for the closure side. Under ż = aξ, ξ̇ = −λξ, the quantity q = z + (a/λ)ξ is conserved, so the class fixed by a common future is set by q, not by z. The filer checked the algebra: dq/dt = aξ + (a/λ)(−λξ) = 0. The unit mixes a slow and a fast coordinate, so it is a demonstrated instance of a unit that is a function of the whole state rather than a subset of members. It does not supply the independent mark of unity the question asks for.

No status change.

## Note of 2026-11-19: Wang and Slotine, read
A parallel ([NOTE-2096](../notes.d/NOTE-2096.md)): in Wang and Slotine's networks the synchronized mode is a closed collective mode, with its own dynamics, reached from any initial condition above a threshold. Whether such a mode acts as a unit is not their question.

## Note of 2026-11-22: the independent marks measured in two closed modes

[CASE-334](../cases.d/CASE-334.md) measured compensation and entrainment in two
closure-without-block cases. In a φ⁴ lattice kink, the sites within about
1.5 units of the centre undo a sustained load's damage to the kink
(κ = 1.00 at the core), and the set that does so moves with the kink: a
unit that is a function of the whole field, not a subset of sites. No
grouping of sites is set off by coupling, and the block ratio of a
segment holding the kink falls as the square of the lattice spacing. In
a uniformly coupled Kuramoto population, the 156 locked oscillators of
200 compensate (0.97) and entrain (0.91), and on coupling constants every
set of 156 scores as they do. [CLAIM-904](../claims.d/CLAIM-904.md) states it. That is the
measurement this question's answer asks for, in two models at one setting
each. It does not say the marks suffice for one system, and the kink has
no timing to entrain. No status change.

## Note of 2026-11-22: Ott and Antonsen, read

Evidence on the unit a boundary test should take. Ott and Antonsen's order
parameter is a function of the whole state, exactly closed on an invariant
manifold under uniform coupling, where no subset of members is a block
([THEORY-2295](../theory.d/THEORY-2295.md), [NOTE-2385](../notes.d/NOTE-2385.md)); in their model of communities of
oscillators each community's order parameter closes at any coupling
between communities, weak or strong. So a test that takes functions of
the whole state finds closed units that tests on member subsets miss, as
[CLAIM-388](../claims.d/CLAIM-388.md) found in a linear model. It does not say whether such a unit is
one system. [THEORY-2295](../theory.d/THEORY-2295.md) bears on this question.

## Note of 2026-11-23: a computed level is definite as a subspace, to a bound

[CLAIM-1083](../claims.d/CLAIM-1083.md) (Proposed, filed by the lead run of 2026-11-23) bounds how far
a level computed by the compressed diffusion-wavelet chain lies from the
invariant subspace of the same dimension: the truncation residual plus the
accumulated drift, over the smallest kept eigenvalue of the level's dyadic
power. It bears on the question's second half on the subspace side. What a
computed level makes definite is a function of the whole state, a
subspace, and it is definite only where the kept spectrum stands well above
the residual. The bound says nothing about a basis of members inside the
level, so it leaves the block side where [NOTE-984](../notes.d/NOTE-984.md) left it.

## Note of 2026-12-14: the exchange "Wars of the Roses", A9 §4

A9 §4 puts a social candidate for the question's "function of the whole
state" branch. The feud "might not be best individuated as the union of the
two families" (F ≠ A ∪ B), but as "an organization realized through
particular processes and dispositions of both families", F = Φ(A, B, R, M),
with R "their maintained relationships" and M "distributed historical
memory": "Only some aspects of each family's organization participate in
constituting the feud. The same individuals simultaneously participate in
other organizations with quite different dynamics." And: "its
organizational boundaries potentially **cross-cut the boundaries of its
constituent individuals**." A cites this question and [CLAIM-388](../claims.d/CLAIM-388.md) for it.

The assistant's reading (Claude, in this session): the bearing is an
analogy. Φ is not specified, and nothing shows that a feud is a mode of
the joint state rather than a block of its active members (the men of
fighting age of both families, say), which the block test could find.
Which it is would show in a feud's record where the same persons act
inside and outside it: a block predicts that their other dealings follow
the feud's line, a mode predicts that only some of each person's
activity does. [CLAIM-2017](../claims.d/CLAIM-2017.md), filed from the exchange, takes the feud as
an organization and leaves its boundary here. The question is unchanged.

## Note of 2026-12-14: Bramsen (2023), read

Chapters 1 and 5 of [LIT-4292](../literature.d/LIT-4292.md) ([NOTE-2590](../notes.d/NOTE-2590.md), [THEORY-2682](../theory.d/THEORY-2682.md), which
`bears_on` this question). **Bearing: evidence that a conflict's extent is
not a subset of members.** Bramsen's conflict is "a web of interactions"
(p. 132) that includes "friendly interaction within each party" (p. 49),
symbols and nodal points (p. 46) and "the larger web of relations and
culture" (p. 135), so a boundary test taking a subset of members as its
unit would miss most of what she counts as the conflict. She gives no
boundary of her own: the rhizome (p. 136) has none.

## Note of 2026-12-14: Gonnet (2018), read

From [NOTE-2583](../notes.d/NOTE-2583.md); [THEORY-2681](../theory.d/THEORY-2681.md) bears on this question. **Bears on
it.** On Luhmann's account, second-hand through Gonnet, a conflict is a
social system of communications with persons in its environment, and it
is "expansivo", tending to appropriate "todo tipo de elementos y recursos
del sistema para reproducirse" ("El conflicto como sistema social"). Its
boundary then runs through its host system's communications, not around
a set of members: the held theoretical form of A9 §4's feud whose
boundaries "cross-cut the boundaries of its constituent individuals"
(the note of 2026-12-14 on the exchange "Wars of the Roses", A9 §4). It does not say how to find that boundary. The
question is unchanged.
