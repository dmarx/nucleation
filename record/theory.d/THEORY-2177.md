---
number: 2177
status: Proposed
formerly:
- THEORY-tmphwf0q
promote_when: >-
  A second source derives, for geometric Brownian motion stopped at an
  exponentially distributed time of rate ν, the double Pareto law with
  exponents α and −β the roots of ½σ²s² + (μ − ½σ²)s − ν = 0, or the record
  derives it; and the deterministic case's survival x^(−ν/μ). Mitzenmacher
  (THEORY-2150) derives the zero-drift case, which meets it for μ = ½σ²
  only. Not met by the birth-and-death or branching results, which the
  title does not assert.
title: 'Exponential growth killed at random is Pareto'
statement: >-
  Reed and Hughes show that a process growing exponentially in expectation
  and killed at a time with constant hazard has a power-law tail, a single
  Pareto for deterministic growth and a double Pareto set by a quadratic for
  geometric Brownian motion
version: 1
history:
- version: 1
  date: '2026-11-22'
  note: >-
    Filed 2026-11-22 from the delegated reading in NOTE-2264; quotations
    rechecked by the filer against the text.
tags:
- probabilistic-modeling
- complex-systems
date: '2026-11-22'
source:
- LIT-3007
bears_on:
- QUESTION-505
summary: >-
  Reed and Hughes (2002), [LIT-3007](../literature.d/LIT-3007.md), read in [NOTE-2264](../notes.d/NOTE-2264.md). Killing
  exponential growth at a random time gives power-law tails; with noise
  the law is a double Pareto whose exponents solve a quadratic. Support for
  its applications is visual. Proposed until the general double Pareto is
  derived independently.
---
<!-- pattern-ok-file: retired-citations CLAIM-795, THEORY-2150, CLAIM-824 — Proposed or new; this account's reading and the entries it bears on -->
<!-- pattern-ok-file: retired-citations CLAIM-815, CLAIM-817 — not in force; entries this reading runs parallel to, moved here from their dated notes in the sweep of 2026-12-21 -->

# THEORY-2177: Exponential growth killed at random is Pareto

## Source

Reed and Hughes (2002), [LIT-3007](../literature.d/LIT-3007.md), read in [NOTE-2264](../notes.d/NOTE-2264.md) from the published
version on the first author's faculty page.

## What was actually shown

"Consider the simple case of deterministic exponential growth X(t) = e^(μt)
killed at a random time T which is exponentially distributed with
parameter ν": the killed state has survival x^(−ν/μ) above 1 (p. 1). For
geometric Brownian motion "the distribution of X̄ is a two-sided Pareto or
double Pareto distribution", with α and −β "the roots of the quadratic
equation" ½σ²s² + (μ − ½σ²)s − ν = 0 (p. 2, eqs. 8–9). At zero log drift
α = β = √(2ν)/σ; as σ → 0 the upper root tends to ν/μ (checked by the filer,
python3 -I). Analogues are stated for multiplicative, birth-and-death and
Galton–Watson processes, with proofs elsewhere.

## What this does not say

- Not that the exponent is a bare ratio of rates, except for deterministic
  growth.
- Not that any of its empirical systems was produced by this mechanism:
  the evidence is log-log linearity, with no fit or test against the
  lognormal.
- Not that "identical growth rates can coexist with highly unequal sizes";
  that is A's gloss on the deterministic case.

## Connections

Item 6 of [CLAIM-795](../claims.d/CLAIM-795.md); [SYNTHESIS-119](../syntheses.d/SYNTHESIS-119.md)'s random observation time; [CLAIM-824](../claims.d/CLAIM-824.md)'s
Gibrat-plus-random-time route (filer A's file). Mitzenmacher ([THEORY-2150](THEORY-2150.md))
reports it and derives the zero-drift case. It `bears_on` [QUESTION-505](../questions.d/QUESTION-505.md). It
is not in `corroborates` on [CLAIM-795](../claims.d/CLAIM-795.md): the claim's item 6 grounds on it.

## Parallels

- [CLAIM-817](../claims.d/CLAIM-817.md): Yule's genera are killed pure-birth processes with new genera entering, so entry, the claim's second ingredient, is built in, in a non-network setting. Preferential attachment is never mentioned. A parallel, no edge (no page in the note).
- [CLAIM-815](../claims.d/CLAIM-815.md): a contrast: a supercritical Galton–Watson process killed at a geometric generation gives P(X̄ = m) ∼ R(m)m^(−1−κ), κ = ln[(1 − p)^(−1)]/ln μ, with log-periodic R(m) (pp. 3–4); the exponent is a ratio of log-rates, unrelated to the critical 3/2 or the hitting-time identity the claim holds.
- [CASE-303](../cases.d/CASE-303.md): a contrast: a power law from a supercritical branching process killed at a geometric generation, exponent 1 + κ with κ = ln[1/(1 − p)]/ln μ, where the case's s^(−3/2) needs the process exactly critical.
