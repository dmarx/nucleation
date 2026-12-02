---
number: 692
status: Active
formerly:
- CLAIM-tmpqlt2o
title: 'Jennings''s neural signature does not discriminate'
statement: >-
  The neural signature Jennings offers for an emergent subject's constraint
  on its parts, 1/f scaling and phase-amplitude coupling tied to attention,
  does not discriminate a macro-level constraint from micro-level mechanism:
  1/f structure is present in every field recording, a coupling measure can
  be met by one non-sinusoidal rhythm, and the attention coupling it cites
  is a correlation with no control of waveform shape
version: 3
history:
- version: 2
  date: '2026-11-18'
  note: >-
    Promoted to Active at the status review of 2026-11-18 (ADR-057),
    at the status review's ruling (the owner delegated these
    rulings). An interpretive ruling, listed for the owner. Its
    three grounds, THEORY-1312, THEORY-1317 and THEORY-1337, are
    Active, and each supplies one clause of the title. No objection
    is filed, and no study in the record meets the defeat condition.
    The claim is unchanged.
- version: 3
  date: '2026-12-02'
  note: >-
    Carries formal-apparatus as well, at ADR-085: it bears on
    QUESTION-507, whose first line is formal-apparatus, so it takes part
    in that line's argument. Applied in the ADR-085 sweep of 2026-12-02,
    which brought the record into line with the rule. No other change.
role: thesis
warrant: interpretive
defeated_if: >-
  A study in which slow-to-fast coupling during attention survives
  control of waveform shape and of the aperiodic component, and a
  manipulation of the slow rhythm, with the fast-band inputs held fixed,
  changes the fast activity and the behaviour in a way that a model with
  only local micro-level interactions, given the same boundary
  conditions, fails to reproduce. Not defeated by coupling that survives
  the controls without such a manipulation: that shows the coupling is
  real, not that it is a constraint of the macro level.
tags:
- neuroscience
- mathematical-statistics
- cognition
date: '2026-11-14'
line:
- will-organization
- formal-apparatus
grounds:
- THEORY-1312
- THEORY-1317
- THEORY-1337
summary: >-
  Raised by the reading review of 2026-11-14 (by topic, part D,
  neuroscience). Jennings ([LIT-1963](../literature.d/LIT-1963.md), [NOTE-1508](../notes.d/NOTE-1508.md), pp. 27–29) cites "1/f
  scaling and phase-amplitude coupling" as "evidence that low frequency
  waves constrain high frequency waves", associated with attention
  through Szczepanski et al. [NOTE-1508](../notes.d/NOTE-1508.md)'s Limitations say "The neural
  evidence does not discriminate", and [CLAIM-539](CLAIM-539.md) declines to say the
  contextual-emergence step succeeds, citing them. The three readings
  filed for that check hold the reasons, and no claim states them. The
  wording is the assistant's; adopting it is the owner's call.
bears_on:
- QUESTION-507
---
<!-- inactive-ok-file: THEORY-1314 — Proposed; Jennings's account, which this claim is about -->
<!-- inactive-ok-file: THEORY-2179 — Proposed; the reading of Bak, Tang and Wiesenfeld cited in the note of 2026-11-22 -->

# CLAIM-692: Jennings's neural signature does not discriminate

## The claim

Jennings's case that an emergent subject constrains its parts rests, on
the neural side, on two signatures ([NOTE-1508](../notes.d/NOTE-1508.md), pp. 27–29): 1/f scaling,
and phase-amplitude coupling (PAC) in which "low frequency waves
constrain high frequency waves", tied to attention by Szczepanski et
al. 2014. Neither discriminates a macro-level constraint from a
mechanism that is wholly micro-level:

- **1/f structure is background.** Aperiodic 1/f-like activity is "a
  ubiquitous and sometimes dominant feature of neural field data"
  ([THEORY-1337](../theory.d/THEORY-1337.md)). Since every field recording shows it, its presence
  cannot favour one account of the subject over another; that reading
  draws exactly this consequence for [THEORY-1314](../theory.d/THEORY-1314.md).
- **A coupling measure can be met by one rhythm.** A single
  non-sinusoidal rhythm yields significant PAC, because its harmonics
  carry amplitude that depends on its own phase ([THEORY-1312](../theory.d/THEORY-1312.md)). A
  measured coupling is evidence of one rhythm modulating another only
  after waveform shape is controlled.
- **The attention coupling is a correlation.** In Szczepanski et al.,
  2–5 Hz phase is coupled to 80–250 Hz amplitude during held covert
  attention, more for the attended field, and coupling strength
  correlates with faster detection at 28 of 123 coupled electrodes;
  nothing was manipulated, and no shape control is reported
  ([THEORY-1317](../theory.d/THEORY-1317.md)). Its broadband amplitude lies far above the slow
  rhythm's harmonics, the less suspect kind by [THEORY-1312](../theory.d/THEORY-1312.md)'s own
  diagnostic, so the coupling is probably real. Its mechanism, as the
  paper gives it, is excitability modulation through membrane
  potentials, entirely micro-level.

So the signature is compatible with Jennings's account and with any
account on which all causal work is local. What would discriminate is
an intervention on the slow rhythm with local inputs held fixed, which
[CLAIM-334](CLAIM-334.md) says is not available under supervenience and which
contextual emergence, by denying supervenience, owes.

## What it does not say

- That PAC or 1/f activity is meaningless. The aperiodic exponent is
  "itself a physiologically informative feature" ([THEORY-1337](../theory.d/THEORY-1337.md)), and
  genuine nesting of rhythms is possible ([THEORY-1312](../theory.d/THEORY-1312.md)).
- That Jennings's account is false. The claim is about what this
  evidence can show; her account may have other support, and the
  boundary argument ([THEORY-1314](../theory.d/THEORY-1314.md)) is untouched here.
- That the coupling in Szczepanski et al. is an artefact. It is
  uncontrolled for shape, not shown to be shape.

## Note of 2026-11-22: Bak, Tang and Wiesenfeld, read

**A contrast, and background.** Bak, Tang and Wiesenfeld ([LIT-2992](../literature.d/LIT-2992.md), read
in full in [NOTE-2269](../notes.d/NOTE-2269.md); the reading is [THEORY-2179](../theory.d/THEORY-2179.md)), the founding
letter of self-organized criticality, offer 1/f noise as that
mechanism's signature: "Our picture of 1/f spectra is that it reflects
the dynamics of a self-organized critical state of minimally stable
clusters of all length scales" (p. 384). That is the inference from 1/f
structure to a mechanism which this claim denies for field recordings.
Their own sandpile spectra are S(ω) ≈ ω^(−1.58) in 2D and ω^(−1.1) in 3D
(p. 384), with "1/f" in quotation marks in Fig. 3's caption, so even the
model's "1/f" is a family of exponents. The letter concerns sandpiles and
physical noise, not neural data, so it neither supports nor tells
against the claim's three clauses. No edge. Status unchanged.
