---
number: 640
status: Open
formerly:
- QUESTION-tmpkj4cf
title: 'Where does merge interference live: in coordinates, in subspaces of the updates, or in activations, and which test separates sign, magnitude along shared directions and function-space leakage?'
short_label: "Where merges interfere?"
version: 1
tags:
- loss-landscapes
- anthology-candidate
date: '2026-12-22'
line:
- learned-structure
summary: >-
  Raised from [THEORY-107](../theory.d/THEORY-107.md)'s note of 2026-11-15, which reads nine accounts of
  the accuracy lost in merging models fine-tuned from one pretrained start
  ([THEORY-1898](../theory.d/THEORY-1898.md), [THEORY-1903](../theory.d/THEORY-1903.md), [THEORY-1901](../theory.d/THEORY-1901.md), [THEORY-1874](../theory.d/THEORY-1874.md), [THEORY-1872](../theory.d/THEORY-1872.md),
  [THEORY-1892](../theory.d/THEORY-1892.md), [THEORY-1905](../theory.d/THEORY-1905.md), [THEORY-1879](../theory.d/THEORY-1879.md), [THEORY-1897](../theory.d/THEORY-1897.md)) that do not run
  through sign, and finds that none runs [THEORY-107](../theory.d/THEORY-107.md)'s oracle-sign
  comparison. The question collects them, a raised verdict under [ADR-091](../decisions.d/ADR-091.md).
  The wording is the note's, the assistant's (Claude, in an earlier
  session), kept as the note gave it.
---
<!-- pattern-ok-file: retired-citations THEORY-107 THEORY-1872 THEORY-1874 THEORY-1879 THEORY-1892 THEORY-1897 THEORY-1898 THEORY-1901 THEORY-1903 THEORY-1905 — Proposed; the readings the question collects, cited as accounts of the loss it asks about -->

# QUESTION-640: Where does merge interference live: in coordinates, in subspaces of the updates, or in activations, and which test separates sign, magnitude along shared directions and function-space leakage?

## Why it is a question

[THEORY-107](../theory.d/THEORY-107.md) (TIES, Yadav et al. 2023) locates the loss of merging in
parameter coordinates: redundant small updates dilute the influential
ones, and influential updates of different models conflict in sign. Its
promote_when names the test that would settle it: recover a sign vector
without training on every task's data and see whether merging with it
closes most of the gap to multitask training, against a merge that only
rescales and trims with signs left to plain summation.

[THEORY-107](../theory.d/THEORY-107.md)'s note of 2026-11-15 reads nine accounts of the same loss,
within one pretrained start, that locate it elsewhere, each with a remedy
that works in its setting:

- **In magnitude along shared directions.** Shared singular directions
  inflate the merged singular values, and rescaling them alone, signs
  left to summation, lifts task arithmetic above TIES on ViT-B/32
  ([THEORY-1898](../theory.d/THEORY-1898.md)). Averaging so(d) generators shrinks the merged rotation,
  and a norm correction lifts the merge ([THEORY-1903](../theory.d/THEORY-1903.md)). Task arithmetic at
  a fixed λ = 1 collapses where trimmed and normalized merges do not
  ([THEORY-1901](../theory.d/THEORY-1901.md)).
- **In subspaces of the updates.** Overlap of different tasks'
  singular vectors ([THEORY-1874](../theory.d/THEORY-1874.md)); low-frequency amplitude mismatch in the
  updates' spectra ([THEORY-1872](../theory.d/THEORY-1872.md)); crosstalk among concatenated LoRA
  subspaces, removed by a least-squares router ([THEORY-1905](../theory.d/THEORY-1905.md)).
- **In function space or activations.** Task vectors acting on other
  tasks' inputs ([THEORY-1892](../theory.d/THEORY-1892.md), weight disentanglement; [THEORY-1879](../theory.d/THEORY-1879.md), one
  LoRA's update shifting the outputs on another task's inputs); the
  activation cross-term, mostly transported from earlier layers
  ([THEORY-1897](../theory.d/THEORY-1897.md)).

The note finds that none of the nine runs the oracle-sign comparison, so
none settles [THEORY-107](../theory.d/THEORY-107.md), and that several bundle a diagnosis with a
change of magnitude (SVC and FR-Merging rescale, as TIES does), so none
isolates its mechanism. Sign disagreement, subspace overlap and the
activation cross-term are different measurements, and none of the
readings shows that its measure causes the loss. Chaves et al.
([THEORY-1901](../theory.d/THEORY-1901.md)) find the most subspace overlap among same-task domain
experts and still merge them well, which sharpens [THEORY-107](../theory.d/THEORY-107.md)'s own
finding that conflict frequency does not track cost.

The accounts are not rivals: each can hold with the others. The question
is which of them carries the loss, in which setting, and by what test.

## What would answer it

A comparison that varies one mechanism with the others held fixed, on the
same models and benchmarks: the oracle-sign merge against a
rescaling-and-trimming merge with summed signs ([THEORY-107](../theory.d/THEORY-107.md)'s
promote_when), the same merges with the shared-direction rescaling of
[THEORY-1898](../theory.d/THEORY-1898.md) added or removed, and a measure of function-space leakage
(task vectors on other tasks' inputs, as in [THEORY-1892](../theory.d/THEORY-1892.md)) taken on each,
with the accuracy loss attributed to whichever change moves it. More
results in which one remedy beats task arithmetic would not answer it.

## Where it sits

[THEORY-107](../theory.d/THEORY-107.md) also bears on [QUESTION-069](QUESTION-069.md), which asks what connectedness
among trained solutions belongs to. This question is narrower and
different: within one pretrained start, where the loss of a merge comes
from. The note it comes from is [THEORY-107](../theory.d/THEORY-107.md)'s section "Note of
2026-11-15: nine readings on where merge loss lives".
