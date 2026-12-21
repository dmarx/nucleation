---
number: 2187
status: Proposed
formerly:
- THEORY-tmpc73s5
title: 'Turbulent energy causality runs large to small'
statement: >-
  Martínez-Sánchez, Arranz and Lozano-Durán find that decomposing the
  predictive information that the volume-averaged interscale energy fluxes
  at four inertial-range filter widths of a forced isotropic turbulence
  simulation carry about each other's futures gives unique terms only from
  each scale to the next smaller one, with any small-to-large dependence
  redundant and synergy minor, and read this as directed causality of the
  forward cascade
promote_when: >-
  An independent analysis of a different turbulence dataset, or of local
  rather than volume-averaged fluxes, with lags not chosen to maximize the
  cross unique terms, finds forward unique terms and no small-to-large
  unique term; or a second decomposition, with a different redundancy
  function, applied to the same signals does.
version: 1
tags:
- causality
- information-theory
- natural-sciences
date: '2026-11-22'
source:
- LIT-2965
corroborates:
- CLAIM-335
summary: >-
  Martínez-Sánchez and colleagues, [LIT-2965](../literature.d/LIT-2965.md), read in [NOTE-2275](../notes.d/NOTE-2275.md). SURD
  measures predictive information among time series of a physical flux,
  so it keeps transfer and dependence apart as objects; its "causality" is
  prediction. An instance of [CLAIM-335](../claims.d/CLAIM-335.md)'s point ([ARG-185](../arguments.d/ARG-185.md)), and a fit to
  [CLAIM-810](../claims.d/CLAIM-810.md)'s turbulence row that does not test its separations
  ([ARG-187](../arguments.d/ARG-187.md)).
---
<!-- pattern-ok-file: retired-citations CLAIM-810, ARG-185, ARG-187 — Proposed or new; the claim this reading bears on and the arguments that weigh it -->
<!-- pattern-ok-file: retired-citations SYNTHESIS-073 — not in force; entries this reading runs parallel to, moved here from their dated notes in the sweep of 2026-12-21 -->

# THEORY-2187: Turbulent energy causality runs large to small

## Source

Álvaro Martínez-Sánchez, Gonzalo Arranz and Adrián Lozano-Durán,
"Decomposing causality into its synergistic, unique, and redundant
components", Nat Commun 15, 9296 (2024), arXiv 2405.12411, [LIT-2965](../literature.d/LIT-2965.md), read
in [NOTE-2275](../notes.d/NOTE-2275.md).

## What was actually shown

- pp. 8–9, Fig. 6: on "the time signals of the volume-averaged energy
  transfer" at four filter widths, unique terms Σ1→Σ2, Σ2→Σ3, Σ3→Σ4; "no
  unique causality is observed from smaller to larger scales, and any
  causality from the backward cascade arises solely through redundant
  relationships"; synergy "a minor role".
- p. 9: leaks of about 47% for Σ2 and 14% for Σ1.
- p. 9: conditional Granger causality and convergent cross-mapping "do not
  support the hypothesis of a forward energy cascade".

What could have failed: a unique term from a smaller to a larger scale, or
no directed pattern at all.

## What this does not say

- Not that energy is transferred forward: the flux's sign and mean are
  physics the paper takes as given; SURD measures prediction among the
  flux signals.
- Nothing about local backscatter, averaged out of the four scalars.
- Not interventional: the paper's "causality" is predictive information
  under stationarity.

## Parallels

- [TERM-057](../terms.d/TERM-057.md): SURD's unique and synergistic terms decompose the same kind of conditional predictive information the term measures. The paper benchmarks against conditional transfer entropy, which "may yield negative values" in its multivariate form, and its "leak" measures what the conditioning set misses. Background, no relation (no page in the note).
- [LIT-1172](../literature.d/LIT-1172.md): background: the paper cites this work as its main rival decomposition, whose number of terms "grows as the Dedekind numbers", and builds one with 2^N terms instead (SI §S1.2).
- [SYNTHESIS-073](../syntheses.d/SYNTHESIS-073.md): background, consistent. SURD is a predictive quantity relative to an information set, its leak an explicit measure of what the set lacks; the leak gives no interventional reading.
- [THEORY-754](THEORY-754.md): background. Its variables, volume-averaged interscale fluxes of filtered fields, are the kind this account bounds; it measures prediction among the fluxes, not the flux.
- [TERM-058](../terms.d/TERM-058.md): background: SURD is a predictive measure relative to a stated information set, in this term's sense, and names its shortfall a "causality leak"; in its turbulence case conditional Granger causality does "not support the hypothesis of a forward energy cascade".
