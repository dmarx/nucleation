---
number: 2301
status: Proposed
formerly:
- THEORY-tmpqdy16
promote_when: >-
  An independent application of a multi-timescale transfer operator to
  animal postural data, or a reanalysis of these data, confirms what the
  title says: slow collective modes with one arm per metastable basin,
  recovered where a single-resolution operator finds none because the gap
  between fast and slow rates is wide, and basin residences that are
  broad-tailed.
title: 'Multiscale posture reveals slow behaviour states'
short_label: "Slow states from posture"
statement: >-
  Kaur, Jain and Berman report that representing animal posture across many
  time resolutions at once lets a transfer operator recover slow metastable
  behavioral states, one linear arm per basin around a central hub in its
  slow eigenvectors, which in flies persist for minutes against leg
  movements at tens of hertz and show heavy-tailed residences; where the gap
  between fast and slow rates is wide, a single-resolution operator finds no
  slow modes at all
version: 1
tags:
- neuroscience
- complex-systems
- probabilistic-modeling
date: '2026-11-22'
source:
- LIT-2257
bears_on:
- QUESTION-281
summary: >-
  Kaur, Jain and Berman (2026), [LIT-2257](../literature.d/LIT-2257.md), skimmed in [NOTE-2399](../notes.d/NOTE-2399.md). A
  method validated on a driven Lorenz system and applied to worms and
  flies; the slow states are found, not shown to constrain. It bears on
  [QUESTION-281](../questions.d/QUESTION-281.md) as measured metastable states and transitions. Proposed
  until reproduced independently.
---

# THEORY-2301: Multiscale posture reveals slow behaviour states

## Source

Kaur, Jain and Berman (2026), "Using timescale as a state coordinate
reveals the metastable geometry of behavior", arXiv 2605.24135, [LIT-2257](../literature.d/LIT-2257.md),
skimmed in [NOTE-2399](../notes.d/NOTE-2399.md).

## The account

Wavelet amplitudes of joint angles across dyadic frequency bands are
delay-embedded and clustered; a transition matrix at a chosen lag is the
transfer operator. Its leading non-trivial eigenvectors, read with the
spectral theory of metastability and its non-reversible extension, place
clusters on linear arms from a hub, one per basin. In flies this gives four
basins that shift over minutes and retain predictive information past
100 s; in worms, two (run and pirouette). With a wide fast–slow gap a
single-resolution operator's slow eigenvectors localize on a few clusters
and show no collective structure.

## Bearing

[QUESTION-281](../questions.d/QUESTION-281.md): measured behavioral states as metastable basins with
heavy-tailed residences, a case of distinctions that persist and give way;
the transitions themselves are not identified.

## Parallels

- [CLAIM-478](../claims.d/CLAIM-478.md): slow behavioural states that organize fast movement are found
  as metastable basins, and a wide gap between rates hides them from an
  analysis at one resolution (key result 3). The separation that makes a
  level can hide it from a single-scale observer. The paper assumes the
  direction of constraint and does not test it.
