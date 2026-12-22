---
number: 781
status: Proposed
formerly:
- CLAIM-tmpy75jv
title: 'Rate ratios close levels and space the tree'
statement: >-
  Rate differences between levels, where they exceed the rate differences
  within a level, do two jobs in a hierarchy: the ratio of the rate within a
  level's blocks to the rate between them is the margin by which the block
  aggregate is a slow manifold and the coarse variable closes, and its
  logarithm is the spacing between that level and the next in the tree the
  time geometry becomes; so dynamical hyperbolicity at every level makes the
  whole geometrically hyperbolic, which is how rate differences make
  hierarchical structure and not only mark it
version: 5
history:
- version: 2
  date: '2026-11-20'
  note: >-
    Restated before merging, at the owner's turn of 2026-11-20 preferring
    "rate differences" to "scale separation", and after the check of
    2026-11-20 (hyp6.py) that a designed hierarchy keeps its topology in the
    time geometry once the rate ratio between levels beats the spread of
    rates within them, and is rearranged otherwise. The title names that
    comparison in place of "one rate gap". Version 1's title: "One rate gap does two jobs in a hierarchy: at each level, the ratio of the rate between blocks to the rate within them is the margin by which the block aggregate is a slow manifold and the coarse variable closes, and its logarithm is the spacing between that level and the next in the tree the time geometry becomes; so dynamical hyperbolicity at every level makes the whole geometrically hyperbolic, which is how scale separation makes hierarchical structure and not only marks it".
- version: 4
  date: '2026-11-23'
  note: metadata
- version: 5
  date: '2026-12-22'
  note: >-
    The limits from the readings of Bovier and colleagues (NOTE-2225) and
    of Bachas and Huberman (NOTE-2218), that the closure margin and the
    level's spacing depend on valley masses, capacities and the number of
    states in a block and not on rate ratios alone, moved from the dated
    note of 2026-11-21 ("the eigenvector side, and the branching") into
    "What it does not say"; that note is removed. The restatement it left
    to the next revision is the owner's, filed as a lead.
role: thesis
warrant: interpretive
defeated_if: >-
  Either of two results. (a) A nearly decomposable system in which the
  between-to-within rate ratio that makes a block's aggregate close
  (CLAIM-386's ε) and the spacing of that block's level in the log
  commute-time geometry are set by different quantities, so that one can
  be large while the other is small. (b) A system in which the blocks
  CLAIM-157 counts as one system at some target do not appear as classes
  of the budgeted tree, or classes of the tree do not satisfy CLAIM-157's
  gap condition.
tags:
- complex-systems
- mathematics
- philosophy-of-biology
date: '2026-11-20'
line:
- distributed-agency
- realizability
- formal-apparatus
rests_on:
- CLAIM-780
- CLAIM-770
- CLAIM-478
- CLAIM-157
- CLAIM-386
- CLAIM-581
grounds:
- THEORY-1558
- THEORY-1306
- THEORY-1429
bears_on:
- QUESTION-281
summary: >-
  The owner, 2026-11-20, of the dynamical sense of hyperbolicity ("a level
  exists because of a rate gap"): "this connects us to entries about how
  scale separation drives structure formation". The assistant's reading:
  the gap that makes a level dynamically (normal hyperbolicity, Simon–Ando
  closure, [CLAIM-157](CLAIM-157.md)'s gap-isolated block) is the gap that spaces it in the
  tree-like time geometry [CLAIM-780](CLAIM-780.md) derives, so [CLAIM-478](CLAIM-478.md)'s "rate
  differences help make structure" has a formal sense: rate differences
  between levels that exceed those within make the state space's time
  geometry a hierarchy. The wording is the
  assistant's (Claude, in this session); adopting it is the owner's call.
works:
- governance-of-possibility
- from-obstruction-to-reorganization
- organizational-origins-of-misalignment
---
<!-- pattern-ok-file: retired-citations CLAIM-772 — Proposed; filed in this contribution or the one it builds on -->
<!-- pattern-ok-file: retired-citations SYNTHESIS-048, SYNTHESIS-108, CLAIM-755 — Proposed or Unfetched; the claims and readings this joins -->
<!-- pattern-ok-file: retired-premises, retired-citations CLAIM-157 until 2027-03-09 — Superseded 2026-12-09 by the split into necessity and sufficiency; this claim needs another route -->

# CLAIM-781: Rate ratios close levels and space the tree

## The claim

The owner, after the assistant distinguished the senses of hyperbolicity:
"this connects us to entries about how scale separation drives structure
formation".

**Job one: the level exists.** Within a block, states mix at a fast rate;
between blocks, at a slow one. The block occupations are then a slow
variable onto which the fast dynamics relax. In geometric terms the space of
block-constant laws is an attracting slow manifold, normally hyperbolic when
the transverse (within-block) rate dominates the tangential (between-block)
one ([THEORY-1429](../theory.d/THEORY-1429.md), after Fenichel). [CLAIM-386](CLAIM-386.md) gives the linear version: the
Simon–Ando aggregate closes to order ε, the coupling ratio. [CLAIM-157](CLAIM-157.md) makes
the same block "one system" while its gap beats the cost of naming it.
[THEORY-1306](../theory.d/THEORY-1306.md) and [THEORY-1558](../theory.d/THEORY-1558.md) (Juarrero, after Salthe, Allen and Starr): levels
are "demarcated by sharp discontinuities in characteristic process and
relaxation rates". In each, the quantity that makes the level is the ratio
of between-block to within-block rates.

**Job two: the level is a node of a tree.** [CLAIM-780](CLAIM-780.md): with rates
ε^U, the log commute-time geometry is within a constant of log(1/ε) times
the minimax-barrier ultrametric, so it becomes a tree as ε → 0. A block whose
exit barrier exceeds its internal barriers by Δu is a class of that tree,
separated from the next level by log(1/ε)·Δu, which is the logarithm of
the between-to-within rate ratio.

**The same number.** The ratio ε^(Δu) is the closure margin of job one and,
in logarithm, the spacing of job two. So a hierarchy of normally hyperbolic
levels is a hierarchy whose time geometry is Gromov-hyperbolic: dynamical
hyperbolicity level by level gives geometric hyperbolicity of the whole.
When the rates converge, both fail together: the aggregate stops closing and
the level stops showing in the geometry ([CLAIM-770](CLAIM-770.md)).

**Between against within.** What matters is not a gap alone but the gap
between levels set against the spread of rates within a level. In a designed
binary hierarchy whose within-level rates varied by factors up to e^h, the
time geometry's tree kept the designed topology in every run once the ratio
between levels, 1/g, beat that spread (roughly 1/g > e^(2h)), and was
rearranged, with as many classes added as lost, when it did not (curation
entry of 2026-11-20, 232905, hyp6.py). The rule was conservative at the
largest spread tried. Where the spread within a level beats the difference
between levels, the rates still make a tree, but not that hierarchy's.

## What it adds to the line on structure

- **[CLAIM-478](CLAIM-478.md)** holds, in its version of 2026-11-20, that rate differences
  help make structure and not only mark it: where some degrees of freedom
  settle faster than others by more than the rates vary among them, the
  relation they settle into is a constraint over the window between the
  rates. This
  claim gives the structure a shape: nested windows make a tree, the tree of
  [CLAIM-581](CLAIM-581.md)'s budgeted classes, and the time geometry is that tree.
- **[CLAIM-762](CLAIM-762.md) and [SYNTHESIS-108](../syntheses.d/SYNTHESIS-108.md)** (collapsing differences that do not matter
  into equivalence classes is how classes become units): the fast mixing
  within a block is the collapse; the budgeted classes are the equivalence
  classes it leaves; the tree is their nesting.
- **[SYNTHESIS-048](../syntheses.d/SYNTHESIS-048.md)** records that "coupling separates time scales only where
  it dissipates differences" and leaves open "how distinctions are made and
  unmade". This claim takes the separation as given; [CLAIM-770](CLAIM-770.md) says
  where, in a barrier model, distinctions are made and unmade.
- **The contraction thread** ([CLAIM-772](CLAIM-772.md)): a level's block occupations
  are conserved on the fast scale and forgotten on the slow one. A hierarchy
  is a nested sequence of approximately conserved parts, each lost on its own
  time scale ε^(−u).

## What it does not say

- Not that the normal-hyperbolicity side is proved here. The record has not
  read Fenichel ([LIT-1638](../literature.d/LIT-1638.md), Unfetched) and holds Kuehn's statement as a
  Proposed reading; the link to [CLAIM-780](CLAIM-780.md) is by the shared rate ratio.
- Not that every hierarchy is a time-scale hierarchy. [CLAIM-755](CLAIM-755.md) separates
  dynamical from economic separation; a hierarchy of reuse need not be a
  tree of time scales.
- Not that the blocks are produced by the system. The barriers are given;
  where they come from is [CLAIM-478](CLAIM-478.md)'s and [SYNTHESIS-048](../syntheses.d/SYNTHESIS-048.md)'s question.
- Not that the rate ratio alone sets the margin by which a block closes
  or the spacing of its level. Bovier and colleagues ([THEORY-2137](../theory.d/THEORY-2137.md)) give
  each metastable point one low-lying eigenvalue whose eigenvector is near
  the indicator of its valley, the spectral form of a block aggregate
  closing; the ratio that matters there combines rates with valley masses
  and capacities, which depend on the shape of the space. In Bachas and
  Huberman's ultradiffusion ([THEORY-2141](../theory.d/THEORY-2141.md)), relaxation within a subtree is
  stable only while the per-level rate ratio beats the branching (gb < 1);
  otherwise the subtree collapses to a single state. So the comparison the
  claim makes, between-level rate differences against within-level spread,
  needs a third term, the number of states in a block. Whether the
  statement is restated to carry it is the owner's, in a lead.

## Note of 2026-11-21: defeater (b) at finite rates

The synthesis review of 2026-11-21, auditing [QUESTION-281](../questions.d/QUESTION-281.md), found defeater (b) met as worded by any class freshly created at finite ε. Just past a barrier crossing ([CLAIM-770](CLAIM-770.md)), a class of the tree does not yet pass [CLAIM-157](CLAIM-157.md)'s gap test, because its closure margin is near one. The defeater should be read in the separated regime, where the rate ratio exceeds the threshold [QUESTION-500](../questions.d/QUESTION-500.md) asks about. A class within that window of a crossing is not a counterexample. No change of status.

## Note of 2026-11-22: Beck and Cohen, read

A **parallel**, with no edge. Beck and Cohen's superstatistics ([LIT-2962](../literature.d/LIT-2962.md),
read in [NOTE-2265](../notes.d/NOTE-2265.md)) rests on a separation of time scales: the inverse
temperature changes on a scale "much larger than the relaxation time that
the single cells need to reach local equilibrium" (p. 2), so the fast
level equilibrates and the slow one supplies the spread that is averaged
over. That is this claim's separation of rates between levels, in physics,
with two levels and no tree. The claim is unchanged.

## Note of 2026-12-09: premise superseded

<!-- pattern-ok-block: retired-citations CLAIM-2000, CLAIM-1999 — new; the claims that superseded this one's premise -->
[CLAIM-157](CLAIM-157.md), which this claim rests on, was superseded on 2026-12-09 by
[CLAIM-2000](CLAIM-2000.md) (relative separation on realized interaction is necessary for
a combined form) and [CLAIM-1999](CLAIM-1999.md) (a gap-isolated block is not
sufficient). Which of them, if either, this claim can rest on instead is the
owner's call. Until then it keeps its premise, acknowledged until
2027-03-09.
