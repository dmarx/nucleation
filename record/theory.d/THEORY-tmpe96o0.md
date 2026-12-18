---
status: Proposed
promote_when: >-
  A study, on a language model's own activations, in which dictionaries
  swept over width with sparsity fixed near its best value show, by a
  stated matching criterion, a set that grows by addition and keeps what
  it has, so that persistence from a source rises toward one as the
  wider dictionaries grow, beyond what seed-to-seed agreement at equal
  width explains, and in which features lost to splitting return at
  larger width at fixed sparsity. It is refuted if, at the best fixed
  sparsity, persistence from every source stays well below one at every
  width tried, or if parents lost to splitting do not return at fixed
  sparsity. More decompositions of small-SAE features into wide-SAE
  features cannot settle it: that is the evidence it rests on now.
title: 'SAE feature splitting is a budget mixing fixed atoms'
statement: >-
  Peng, Kleinberg and Garg hold that a language model's representations
  are built from a unique set of atomic features, and that sparse
  autoencoders of increasing width, with appropriate sparsity, recover a
  growing prefix of them ordered by prevalence; what a too-small or
  too-sparse dictionary learns instead are molecules, sums of correlated
  atoms, so that feature splitting, polysemanticity and correlated
  clusters of directions are artefacts of the budget and vanish at
  sufficient width
version: 1
history:
- version: 1
  date: '2026-12-18'
  note: >-
    Filed Proposed from NOTE-tmpxv14p, as the paper's thesis. It rests on
    THEORY-tmpks2o4, which is conditional on a postulate this thesis
    asserts of real models, and on measurements (THEORY-tmpbzopm) that do
    not show the prefix growing: persistence falls for wider sources, and
    the return of split parents disappears at fixed sparsity. The
    molecular model is offered by the authors as illustrative. A rival of
    THEORY-1016.
warrant: interpretive
defeated_if: >-
  The refutation clause of promote_when, or a demonstration that the
  persistence and sharing found arise as readily from dictionaries
  trained on data with no sparse atomic structure.
tags:
- representation-learning
- philosophy-of-science
date: '2026-12-18'
source:
- LIT-tmpt10hg
presupposes:
- THEORY-tmpks2o4
rivals:
- THEORY-1016
bears_on:
- QUESTION-274
summary: >-
  Peng, Kleinberg and Garg (2026), [LIT-tmpt10hg](../literature.d/LIT-tmpt10hg.md), read in [NOTE-tmpxv14p](../notes.d/NOTE-tmpxv14p.md), §§1,
  2, 5 and 6: the "atomic theory" and its "molecular model". It denies
  [THEORY-1016](THEORY-1016.md)'s reading that the feature set is a resolution with no
  unique answer. The two agree on what is observed and differ on whether a
  finite set exists that dictionaries converge to. The sharp edges: the
  paper's own fixed-sparsity control removes the return of split parents,
  which then points to sparsity, not width; the proxy atoms are the
  widest SAE's directions, so a molecule's decomposition presupposes the
  atoms it is offered to show.
---
<!-- inactive-ok-file: THEORY-1016 THEORY-tmpks2o4 — Proposed; the rival reading and the theorems this account presupposes -->

# THEORY-tmpe96o0: SAE feature splitting is a budget mixing fixed atoms

## Source

Peng, Kleinberg and Garg (2026), "A Testable Theory of Atomic Features",
arXiv 2610.05794, [LIT-tmpt10hg](../literature.d/LIT-tmpt10hg.md), read in [NOTE-tmpxv14p](../notes.d/NOTE-tmpxv14p.md).

## What is asserted

That the linear representation hypothesis holds of real representations
in Postulate 1's exact form, so that the theorems of [THEORY-tmpks2o4](THEORY-tmpks2o4.md)
apply; that the variability of SAEs across seeds, widths and data is the
recovery of different prefixes of one set; and that a dictionary short
of budget mixes correlated atoms into molecules. In the pet example: one
feature budgeted gives the parent's direction with small parts of each
child; two give one parent+child molecule each, so no feature fires on
the whole family ("feature splitting"); three give the atoms. The authors
widen it to a "rigidity principle", that "efficient sparse
representations of information seem to be pressured towards shared
concepts", and to platonic atoms shared across models.

## What was shown for it

- P1, P2 and P3 hold in the sense [THEORY-tmpbzopm](THEORY-tmpbzopm.md) states.
- The a-prefix parent feature's F1 falls and returns as width grows from
  512 to 131K, with k rising from 32 to 128; at fixed k = 128 the dip
  disappears.
- Small-SAE directions decompose into the 131K SAE's directions, and the
  cosine between related a-prefix probe directions falls from 0.144 at
  32K to 0.008 at 131K.

## What this does not say

- That the persistent set closes. No width tried shows it, and the share
  persisting from wider sources falls.
- That width causes splitting. The paper's own control attributes the
  splitting it observes to over-tight sparsity.
- That the proxy atoms are atoms. They are the 131K SAE's directions,
  chosen because the theory says the widest dictionary is nearest the
  atoms.
- That residual streams, where the record's splitting evidence comes
  from ([LIT-1545](../literature.d/LIT-1545.md), [LIT-1533](../literature.d/LIT-1533.md)), behave alike.
