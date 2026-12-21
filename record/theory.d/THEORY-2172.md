---
number: 2172
status: Proposed
formerly:
- THEORY-tmphcnj3
promote_when: >-
  A rerun of the paper's published pipeline on the Index of Complex
  Networks corpus, or an independent reimplementation of the same fitting,
  goodness-of-fit and likelihood-ratio procedure and category thresholds,
  reproduces the proportions in the title (29% of data sets Weakest, 4%
  Strongest, a lognormal at least as good as the power law for 88%) within
  a few percentage points, and the paper's Discussion is confirmed to draw
  the two conclusions the title gives. Not met, and not defeated, by a
  reanalysis under a different definition of a power law, which the title
  does not assert.
title: 'Power-law degrees are rare in real networks'
statement: >-
  Broido and Clauset, fitting a discrete power law to the upper tail of the
  degree sequences of 928 network data sets and comparing it by likelihood
  ratio with exponential, lognormal, Weibull and cutoff alternatives, find a
  power law plausible for 29% of data sets and strongly supported for 4%,
  and a lognormal at least as good for 88% of degree distributions, and
  conclude that a mechanism which necessarily yields power-law degrees has a
  limited role and that the degree distribution weakly discriminates between
  mechanisms
version: 1
tags:
- network-science
- mathematical-statistics
date: '2026-11-22'
source:
- LIT-2963
bears_on:
- QUESTION-505
summary: >-
  Broido & Clauset (2019), [LIT-2963](../literature.d/LIT-2963.md), read in [NOTE-2263](../notes.d/NOTE-2263.md). The record's
  network-scale evidence that a power-law shape is weak evidence of
  mechanism, and a ground of [CLAIM-803](../claims.d/CLAIM-803.md). Its test is of a pure power law
  above k_min; the verdict is disputed by Voitalov and others
  ([LIT-3041](../literature.d/LIT-3041.md), unread), who define a power law as a regularly varying
  tail, [TERM-142](../terms.d/TERM-142.md)'s sense 1. Proposed until the reading is confirmed.
---
<!-- pattern-ok-file: retired-citations CLAIM-803, TERM-142 — Proposed; the claim this reading grounds and the term whose sense the dispute turns on -->
<!-- pattern-ok-file: retired-citations CLAIM-806, CLAIM-817, CLAIM-824, CLAIM-830, THEORY-188, THEORY-803 — not in force; entries this reading runs parallel to, moved here from their dated notes in the sweep of 2026-12-21 -->

# THEORY-2172: Power-law degrees are rare in real networks

## Source

Broido & Clauset (2019), "Scale-free networks are rare", Nature
Communications 10, 1017, [LIT-2963](../literature.d/LIT-2963.md), read in the published version through
Europe PMC in [NOTE-2263](../notes.d/NOTE-2263.md).

## The account

Using the procedure of [LIT-2987](../literature.d/LIT-2987.md) on 3662 simple graphs from 928 data sets,
"fully 49% of networks fall into the Not Scale Free category"; Weakest
and Weak "account for only 29 and 19% of networks", and "only 10 and 4%
... belonging to the Strong or Strongest categories". "the log-normal is
at least as good a fit as the power law for the vast majority of degree
distributions (88%)". Social networks are "at best only weakly scale
free"; a few technological and biological networks are strongly so. From
this, "a generally limited role for any mechanism that necessarily
produces power-law degree distributions", and the degree distribution is
"a weak discriminator between mechanisms" (Discussion).

What could have come out otherwise: the proportions. The synthetic
preferential-attachment controls "should and do fall into the Strongest
category", so the test can find scale-free networks when they are there.

## The verdict is disputed

Voitalov, van der Hoorn, van der Hofstad and Krioukov ([LIT-3041](../literature.d/LIT-3041.md),
registered, unread) define a power law as a regularly varying
distribution, which "allows the distribution to deviate from a pure power
law arbitrarily but without affecting the power-law tail exponent", and
conclude by their abstract that real scale-free networks "are definitely
not as rare" as the pure-power-law assumption makes them. The hinge is the
definition: an exact power law above k_min here, a regularly varying tail
([TERM-142](../terms.d/TERM-142.md) sense 1) there. The proportions in the title are this paper's
under its own definition, and stand or fall as a measurement under it.

## What this does not say

- Not that the networks are not heavy tailed, or that they are lognormal:
  "may in fact be log-normal networks".
- Not anything about criticality.
- Not a dynamical test of mechanism; it asks for one "that goes beyond
  static degree distributions" and names none.

## Parallels

- [CLAIM-830](../claims.d/CLAIM-830.md): a parallel. Lognormal-like degree tails are common (at least as good a fit as the power law for 88%), and the paper calls for "mechanisms that produce non-scale-free structural patterns, e.g., those with degree distributions better fitted by a log-normal"; it names neither Gibrat nor multiplicative growth.
- [THEORY-803](THEORY-803.md): background. The test is of the degree distribution alone, "a weak discriminator between mechanisms"; [THEORY-803](THEORY-803.md)'s self-similarity under renormalization concerns clustering and degree–degree correlations too, a richer test of the kind the paper asks for, "beyond static degree distributions". Half the CAIDA Internet graphs are Strong in its test.
- [CLAIM-817](../claims.d/CLAIM-817.md): the paper's "generally limited role for any mechanism that necessarily produces power-law degree distributions" agrees with the claim's not saying that real heavy tails come from cumulative advantage, though the paper keeps attachment for citation networks. Its variations of attachment that produce no power law are the empirical side of the sublinear and superlinear cases. A parallel, no edge (no page in the note).
- [THEORY-188](THEORY-188.md): background: the CAIDA autonomous-system graphs are among the few networks with strong evidence of a power-law degree distribution (half Strong, half Weakest), so the Internet degree law this account's source fits is one of the better-supported cases; the verdict on networks in general is disputed ([LIT-3041](../literature.d/LIT-3041.md)) (no page in the note).
- [CLAIM-806](../claims.d/CLAIM-806.md): background. The stretched exponential is favoured over the power law for 47% of network data sets (Table 1), not tied to sublinear attachment.
- [CLAIM-824](../claims.d/CLAIM-824.md): a parallel: lognormal-like degree tails are common, and the paper names neither Gibrat nor multiplicative growth.

## Note of 2026-11-22: Barabási and Albert, and Barabási's chapter, read

**A contrast** ([LIT-3004](../literature.d/LIT-3004.md), [NOTE-2272](../notes.d/NOTE-2272.md); [LIT-2968](../literature.d/LIT-2968.md), [NOTE-2270](../notes.d/NOTE-2270.md)). The
premise this account's test qualifies is, read, Barabási and Albert's "a
generic property of many complex networks", from four networks with
slopes drawn by eye and no fit; the chapter keeps it as a "necessary and
sufficient argument". The power grid in Barabási and Albert (γ ≃ 4, its
scaling "less prominent") is the kind of infrastructure network this
paper classes Not Scale Free; whether it classes that data set was not
checked. No edge.
