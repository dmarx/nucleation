---
number: 163
status: Active
formerly:
- THEORY-tmp64mn6
title: 'Colour naming lies near the bottleneck bound'
short_label: "Colour names near bound"
statement: >-
  In Zaslavsky, Kemp, Regier and Tishby's analysis, the colour-naming
  systems of the World Color Survey languages and English lie near the
  information-bottleneck bound for compressing perceptual meanings into
  words, at a trade-off parameter just above 1 and nearer than hue-rotated
  variants of themselves, with the need distribution over meanings estimated
  from the naming data
version: 6
history:
- version: 2
  date: '2026-10-20'
  note: >-
    Narrowed and promoted, carrying out the promotion audit's decision for
    THEORY-163 (batch 047): one study read through its main text, figure legends
    and Table 1, whose text and table state the results the title uses. "The
    world's languages" becomes the World Color Survey languages and English, and
    the title names the source estimated from the naming data. The promote_when
    moves to QUESTION-214.
- version: 3
  date: '2026-10-20'
  note: >-
    The narrowing-loss sweep (batch 066) filed THEORY-791 as a Proposed THEORY
    that extends this one, to carry what the narrowing dropped: the general
    claim about the world's languages. This entry's status and title are
    unchanged.
- version: 4
  date: '2026-11-11'
  note: >-
    Bears on QUESTION-214, at the reading review of 2026-11-11 (by
    question; ADR-091). The question was this entry's promote_when
    until 2026-10-20 and asks of its fit, "with the need distribution
    over meanings estimated from the naming data", whether it survives
    a need distribution measured independently. The reading is its
    premise. No other change.
- version: 5
  date: '2026-11-11'
  note: >-
    bounds CLAIM-387: the claim's text says "Not that hierarchies of
    categories cannot nest. Annealed category systems ... may well nest".
    First application of the bounds relation (ADR-094). No other
    change.
- version: 6
  date: '2026-12-18'
  note: >-
    Dated note on Peng, Kleinberg and Garg (LIT-4348), read: a
    parallel, an efficient-dictionary argument for shared concepts that
    does not cite this line, and colour features in an SAE. No edge. The
    status is unchanged.
tags:
- linguistics
- information-theory
- cognition
date: '2026-10-09'
source:
- LIT-810
- LIT-338
summary: >-
  Zaslavsky, Kemp, Regier & Tishby (2018), [LIT-810](../literature.d/LIT-810.md), read in
  [NOTE-631](../notes.d/NOTE-631.md): treating a colour lexicon as an encoder from Gaussian
  perceptual meanings to words, the World Color Survey languages and
  English lie near the IB curve of [LIT-338](../literature.d/LIT-338.md) at β ≈ 1.03, beat hue-rotated
  variants of themselves, and their soft, partly inconsistent naming is
  what IB optima look like. It does not show that languages are driven to
  the bound by any process, and the need distribution that makes the fit
  best is estimated from the naming data themselves.
bears_on:
- QUESTION-214
bounds:
- CLAIM-387
---
<!-- pattern-ok-file: retired-citations THEORY-2692 — Proposed; the theorems of the paper noted on 2026-12-18 -->
<!-- pattern-ok-file: retired-citations THEORY-791 — Proposed; the wider claim this account was narrowed from, which extends it and is cited as open -->

# THEORY-163: Colour naming lies near the bottleneck bound

## Source

- Zaslavsky, Kemp, Regier & Tishby (2018), [LIT-810](../literature.d/LIT-810.md), read in
  [NOTE-631](../notes.d/NOTE-631.md): Eqs. 1–7, Fig. 3, Table 1, the rotation control, Fig. 5.
- Tishby, Pereira & Bialek (1999), [LIT-338](../literature.d/LIT-338.md), read in [NOTE-300](../notes.d/NOTE-300.md): the
  objective and its self-consistent solution.

## The claim

Let a language's colour lexicon be a naming policy q(w|m) from meanings m
(distributions over colours, one per World Color Survey chip) to words,
with a Bayesian listener reconstructing m̂_w. Score it by complexity
I(M;W) and accuracy I(W;U). Then the attested systems of the WCS languages
and of English lie close to the information-bottleneck curve, the set of
minimizers of I(M;W) − β I(W;U), each at a β only slightly above 1, and
closer to it than systematically rotated versions of themselves. Because
optima at finite β are stochastic, graded category membership and regions
named inconsistently across speakers are properties of efficient systems.

## What was actually shown

Each language was fitted to the β at which it is closest to optimal, and
its distance measured (ε_l = 0.18 with the LI source, held-out languages).
This could have failed in three ways, and did not: the languages could
have been far from the curve at every β; their full naming distributions
could have matched the IB encoders no better than a deterministic
efficiency model (gNID 0.18 for IB against 0.47 for RKK+); and rotated
variants, which keep each system's complexity profile but misplace it in
colour space, could have done as well (93% of languages beat all 39 of
their own). The yellow category IB predicts at the lowest complexities is
not in the data, a stated failure.

## What this does not say

- **Not that a drive to efficiency produced these systems.** Near the
  bound is a property of the end states; no transmission or learning
  process was modelled, and the "evolution" is the path of optima through
  β, compared with Berlin and Kay's stages by eye. How a population would
  reach the bound is open; iterated learning ([THEORY-155](THEORY-155.md)) is a theory of
  where transmission goes, and the two have not been joined.
- **Not that the bound is fitted without help.** The need distribution
  that gives the best fit is built from the naming data, averaged and
  cross-validated over languages; with a uniform source the fit is worse
  (gNID 0.39).
- **Not that any lexicon in any domain is IB-efficient.** The result is
  for colour, with a fixed CIELAB perceptual model; other domains are the
  authors' future work.
- **Not that I(W;U) is the right notion of accuracy for communication in
  general.** It follows from taking KL as the distortion between
  meanings, which is one choice of loss.

## Note of 2026-10-20: the wider claim filed separately

When this THEORY was narrowed to what its source showed, the wider claim
it had stated was left with nowhere to go but this body and a QUESTION.
It is now its own Proposed THEORY, [THEORY-791](THEORY-791.md), which extends
this one: the general claim about the world's languages. This entry is that THEORY's evidence and is not
changed by it.

## Note of 2026-12-18: Peng, Kleinberg and Garg, read

A parallel, not evidence. [LIT-4348](../literature.d/LIT-4348.md) ([NOTE-2596](../notes.d/NOTE-2596.md)) argues for shared
concepts from efficiency, as this reading does for colour terms: a
dictionary budgeted in size and in words per description should keep
the "atoms" most prevalent in its situations. The paper's "vocabulary
construction game" cites the Swadesh list, not the information-bottleneck
work. Its budget is a hard count of entries and of active words, not a
rate–distortion trade-off, and its result is a theorem for an exact
sparse code ([THEORY-2692](THEORY-2692.md)), not a fit to naming data.

Its Appendix I has eight colour features in a text-embedding SAE whose
activations trace a hue circle over 374 saturated hex colours. They fire
on colour words in several languages and on paintings outside the
training corpus. Those features are where the two accounts could meet.
Whether SAEs of increasing width partition hue as naming systems of
increasing complexity do is untested. The paper chose its eight features
by inspection, at one width.
