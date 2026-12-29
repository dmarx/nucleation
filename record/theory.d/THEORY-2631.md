---
number: 2631
status: Proposed
formerly:
- THEORY-tmpxaahf
promote_when: >-
  An independent reading of the paper and its SI confirms that Blokhuis,
  Lacoste and Nghe define autocatalysis by an autonomous stoichiometric
  submatrix with a strictly positive image, prove that its minimal motifs
  are square, invertible and strongly connected, with each species the
  solitary reactant of one reaction, classify them into five types, and
  find their survival under degradation to depend on rates and on core
  type. Whether the classification is complete is not what this asks.
warrant: demonstrated
defeated_if: >-
  An error in the classification: a minimal autonomous submatrix with a
  strictly positive image, written under the paper's non-ambiguity
  convention, that is not square, not strongly connected, or of none of
  the five types. Not defeated by a single-species autocatalyst written
  in compact notation, which the convention excludes by construction.
title: 'Minimal autocatalytic motifs are strongly connected cycles of five types, and their survival depends on rates and type'
short_label: "Autocatalysis is cyclic"
statement: >-
  Blokhuis, Lacoste and Nghe hold that a reaction subnetwork is
  autocatalytic when every one of its reactions has a reactant and a
  product inside it and some combination of its reactions increases every
  member, prove that the minimal such motifs, autocatalytic cores, have as
  many reactions as species, are strongly connected, give each species
  one reaction of which it is the only reactant, and fall into five types
  built from one weight-asymmetric cycle or from two or three overlapping
  cycles, and find that whether a core's autocatalysts survive
  degradation is a competition decided by rates, in which cores with more
  internal catalytic cycles tolerate more failure
version: 1
tags:
- natural-sciences
- complex-systems
- mathematics
date: '2026-12-08'
source:
- LIT-3570
corrects:
- THEORY-2498
corroborates:
- CLAIM-516
bears_on:
- QUESTION-580
summary: >-
  Blokhuis, Lacoste and Nghe (2020), [LIT-3570](../literature.d/LIT-3570.md), read in [NOTE-2480](../notes.d/NOTE-2480.md) from
  the authors' HAL deposit. It corrects the expected reading
  [THEORY-2498](THEORY-2498.md), which had the smallest core a single reaction returning
  two copies of its reactant: under the paper's convention no core has a
  self-loop, and a self-catalysing species is a two-species cycle. It
  corroborates [CLAIM-516](../claims.d/CLAIM-516.md)'s "necessary, not sufficient" in a stochastic
  setting ([ARG-298](../arguments.d/ARG-298.md)). The wording is the assistant's (Claude, in this
  session); adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations ARG-298 — Proposed or new; the expected reading this one corrects, and the support judgement for the corroboration -->

# THEORY-2631: Minimal autocatalytic motifs are strongly connected cycles of five types, and their survival depends on rates and type

Blokhuis, Lacoste and Nghe (2020), [LIT-3570](../literature.d/LIT-3570.md); read in [NOTE-2480](../notes.d/NOTE-2480.md).

## The account

Write every catalytic process in steps, so that no species is both reactant
and product of one reaction (non-ambiguity). A motif is autocatalytic when
its submatrix is autonomous and some reaction vector raises every member,
equivalently when it has no mass-like conservation law. Its minimal motifs,
the cores, are square and invertible, "A core is strongly connected", every
species is the solitary reactant of exactly one reaction and lies on a
cycle (SI Props. 1-5), and the cores "belong to five categories, denoted as
Type I to Type V" (Theorem 1): Type I a single weight-asymmetric cycle,
Types II-V two or three overlapping cycles whose proper subcycles are
allocatalytic. "Stoichiometric conditions do not guarantee that
autocatalysts within motifs amplify": a Type I cycle is extinguished with
certainty when its doubling probability is below one half, and cores with
more internal catalytic cycles survive higher failure rates (Fig. 3).

## Bearing on the record

[CLAIM-516](../claims.d/CLAIM-516.md): every core contains a cycle and none is guaranteed to survive,
which corroborates "a cycle is necessary and not sufficient" from a
stochastic model the claim does not rest on. Its last clause, that a
one-member cycle is not closure, is not tested by the cores: a
self-catalysing species is the two-species Type I core of the species and
its bound intermediate, and that second species is not a second constraint.

[QUESTION-580](../questions.d/QUESTION-580.md): on this account a catalyst is an allocatalytic cycle of
species, and RAF status depends on the level of description ("the level of
description is critical in assessing whether a network is a RAF-set or
not", SI D.5), so catalytic closure in Hordijk and Steel's sense is a
property of a coarse-grained description.

## What it does not show

- Anything about time scales, so nothing about whether a core's
  allocatalysts are constraints in Montévil and Mossio's sense.
- A deterministic persistence theorem; viability is a branching-process
  survival probability in a dilute, first-order regime.
- That the 2021 correction to the SI leaves these statements unchanged;
  the correction was not seen.
