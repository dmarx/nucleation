---
number: 2201
status: Proposed
formerly:
- THEORY-tmpmoyol
promote_when: >-
  An independent experiment, or a reanalysis of this one, confirms what
  the title says: that a curved KPZ front in 1+1 dimensions roughens with
  α ≈ ½ and β ≈ ⅓ and that its height fluctuations have skewness and
  kurtosis near the GUE Tracy-Widom values (about 0.224 and 0.093), apart
  from GOE and Gaussian; or the authors' flat-interface measurements in
  the same system find the GOE counterpart.
title: 'Turbulent liquid-crystal fronts follow GUE TW'
statement: >-
  Takeuchi and Sano find that turbulent DSM2 clusters growing in nematic
  electroconvection, driven well above threshold, roughen with the
  1+1-dimensional KPZ exponents and that their local-radius fluctuations
  follow the GUE Tracy-Widom distribution, with GOE and Gaussian ruled out
  by the parameter-free skewness and kurtosis, and Airy₂ correlations, which
  they attribute to strictly local growth, intrinsic noise and the absence
  of quenched disorder
version: 1
tags:
- complex-systems
- natural-sciences
date: '2026-11-22'
source:
- LIT-2982
bears_on:
- QUESTION-508
summary: >-
  Takeuchi and Sano (2010), [LIT-2982](../literature.d/LIT-2982.md), read in full in [NOTE-2284](../notes.d/NOTE-2284.md). The
  exponents (α = 0.50(5), β = 0.336(11)) and the GUE Tracy-Widom
  skewness and kurtosis are measurements over 563 runs; the three
  factors that make this system show KPZ when most experiments do not
  are argued, not tested. Grounds [CLAIM-841](../claims.d/CLAIM-841.md)'s KPZ row with Kardar,
  Parisi and Zhang ([THEORY-2202](THEORY-2202.md)), and qualifies its "generically"
  for experiment ([ARG-195](../arguments.d/ARG-195.md)). Proposed until confirmed independently.
---
<!-- pattern-ok-file: retired-citations THEORY-2202, ARG-195 — new; this reading, its companion and the argument on the claim it grounds -->
<!-- pattern-ok-file: retired-citations CLAIM-841 — Proposed or Open; the claim and lead it bears on -->
<!-- pattern-ok-file: retired-citations THEORY-2148 — not in force; entries this reading runs parallel to, moved here from their dated notes in the sweep of 2026-12-21 -->

# THEORY-2201: Turbulent liquid-crystal fronts follow GUE TW

## Source

Takeuchi and Sano (2010), "Universal Fluctuations of Growing Interfaces:
Evidence in Turbulent Liquid Crystals", Physical Review Letters 104,
230601, [LIT-2982](../literature.d/LIT-2982.md), read from the arXiv v3 in [NOTE-2284](../notes.d/NOTE-2284.md).

## The account

A DSM2 cluster nucleated in DSM1 turbulence at 26 V, "sufficiently larger
than the DSM1-DSM2 threshold at 20.7 V" (p. 2), grows as a circle whose
edge roughens. Over 563 runs: α = 0.50(5), β = 0.336(11), and a
Family–Vicsek collapse, so "the DSM2 interfacial growth belongs to the
(1+1)-dimensional KPZ class" (p. 2). The rescaled local radius has
skewness and kurtosis that "asymptotically converge to the values of the
GUE TW distribution, about 0.2241 for the skewness and 0.09345 for the
kurtosis", and the data "clearly rules out the GOE TW and Gaussian
distributions" (p. 3); its two-point correlation is the Airy₂ covariance
(p. 4). Curved fronts give GUE, flat ones GOE: "geometry-dependent
universality" (pp. 3–4). The authors credit the result to "strictly local
processes", intrinsic turbulent noise and no "overwhelming quenched
disorder" (p. 4), against a literature where "only two experiments among
dozens directly found the KPZ exponents" (p. 1).

## What would have come out otherwise

Exponents far from KPZ, as in most experiments; a logarithmic temporal
scaling, as Escudero proposed for droplets; or Gaussian or GOE
fluctuations. Each was open, and the data excluded it.

## What it does not say

- That the front is critical, or that nothing is tuned: the paper does
  not use either notion; that it is untuned is the record's reading of
  "well above threshold" and the stated robustness across voltages.
- That KPZ is generic in experiment: the paper's premise is that it is
  not.
- Anything about tails: the universal object is a distribution
  characterized by its cumulants, not a power law.

## Parallels

- [THEORY-2148](THEORY-2148.md): background: the GUE Tracy–Widom law the theorem gives at the edge of a sample covariance spectrum turns up in a growing interface, the local radius of a curved turbulent front distributed as GUE TW (skewness about 0.2241, kurtosis about 0.09345), with GOE for flat fronts (p. 3); the same distribution from a different object, nothing on the threshold or the outlier.
