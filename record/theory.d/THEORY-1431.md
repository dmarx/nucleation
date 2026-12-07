---
number: 1431
status: Active
formerly:
- THEORY-tmpx5uxp
promote_when: >-
  A reading or replication confirms, in experiment or in a validated
  mechanical model, that a linear readout trained on the configuration
  sequence of a multistable origami reservoir classifies better than the
  same readout on the raw inputs, and that retaining part of the
  configuration between steps lowers error on a sequential memory task.
title: 'Multistable origami can be a reservoir computer'
statement: >-
  A multistable origami metamaterial driven by a fixed sequence of tension
  and compression can serve as the reservoir of a reservoir computer: a
  trained linear readout of its sequence of stable configurations classifies
  inputs better than the same readout of the raw inputs, and a retained
  buffer of cells carries input history
version: 3
history:
- version: 2
  date: '2026-11-11'
  note: >-
    Bears on QUESTION-388, at the reading review of 2026-11-11 (by
    question, ADR-091). The question names it as its fixed map with
    learning elsewhere: the structure is a fixed map and a linear readout,
    "trained in software, does the learning"; its own title, "a trained
    linear readout of its sequence of stable configurations". No other
    change.
- version: 3
  date: '2026-12-07'
  note: >-
    Active in the promotion review of 2026-12-07 (ADR-tmp0ao99; the
    curation entry of 2026-12-07 08:56), at the owner's word: "promote the
    652". It is a premise of entries a manuscript's argument works in, and
    the review found nothing on the record against holding it.
tags:
- natural-sciences
- complex-systems
date: '2026-11-05'
source:
- LIT-2026
summary: >-
  Liu, Fang, Xu and Wang (2023), [LIT-2026](../literature.d/LIT-2026.md), read in [NOTE-1600](../notes.d/NOTE-1600.md). The
  comparison with the raw inputs (90.4% against 87.2% on binarized MNIST)
  and the memory result are simulations with a least-action model; the
  experiment covers ten 5×4-pixel digits on a 4×2-cell prototype. It does
  not say that the material learns: only the linear readout is trained.
bears_on:
- QUESTION-388
- QUESTION-507
---
<!-- inactive-ok-file: THEORY-2158 — Proposed; the reading of 2026-11-21 cited in the dated note -->

# THEORY-1431: Multistable origami can be a reservoir computer

## Source

Liu, Fang, Xu and Wang (2023), [LIT-2026](../literature.d/LIT-2026.md); read in [NOTE-1600](../notes.d/NOTE-1600.md).

## What was actually shown

- **In experiment**: a 3D-printed 4×2-cell prototype, written row by row
  with two transitions per row, gives 60 features from which a logistic
  readout recognizes ten 5×4-pixel digits, and noisy versions.
- **In simulation**: binarized MNIST (4500 training, 1000 test images) at
  90.4% with three transitions against 87.2% for the readout on raw
  inputs, best 91.8%; a 5-bit memory task, run recursively through a buffer
  zone, with error near zero at 200 cells.
- **A failing rule**: under all-compression the structure always reaches
  one fully compressed configuration and the input is lost.

## What this does not say

- That the metamaterial is trained or learns: the readout is.
- That the advantage over raw inputs, or the memory result, has been shown
  in hardware.
- That the gain is large: three points on reduced MNIST.

## Note of 2026-11-21: Dambre, Verstraeten, Schrauwen and Massar, read

A **parallel**, no edge. Dambre and colleagues' capacity measure
([LIT-2971](../literature.d/LIT-2971.md), read in [NOTE-2244](../notes.d/NOTE-2244.md); [THEORY-2158](THEORY-2158.md)) applies to any driven
system with a linear readout, this origami reservoir included: for i.i.d.
input its capacities would sum to at most the number of observed variables,
and to that number if it has fading memory. The record holds no capacity
figure for it, so the measure would say how its fixed total is divided
between memory and nonlinearity, not whether it computes more.
