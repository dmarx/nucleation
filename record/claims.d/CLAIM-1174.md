---
number: 1174
status: Proposed
formerly:
- CLAIM-tmptsbhv
title: 'A self as a sloppy mess, in the technical sense'
statement: >-
  A self may be considered as a sloppy mess of connected perspectives in the
  technical sense of sloppy: an organization of many coupled degrees of
  freedom whose responses to the affordable probes depend on a few stiff
  combinations of them and barely on the rest, so that it can be richly
  differentiated within and still appear low-dimensional, and which of its
  differences show depends on the probes
version: 2
history:
- version: 1
  date: '2026-11-22'
  note: >-
    Filed 2026-11-22 from the owner's U6 of the exchange "Explain First
    Contact RL" (ChatGPT, shared 2026-11-22), in the technical reading of
    "sloppy" that A13 §§1 and 3 gave it. Filed beside CLAIM-1196, the
    colloquial reading, as an alternative.
- version: 2
  date: '2026-12-02'
  note: >-
    Carries formal-apparatus as well, at ADR-085: it bears on
    QUESTION-517, whose first line is formal-apparatus, so it takes part
    in that line's argument. Applied in the ADR-085 sweep of 2026-12-02,
    which brought the record into line with the rule. No other change.
role: supposed
warrant: interpretive
tags:
- self
- information-geometry
- individuation
date: '2026-11-22'
line:
- distributed-agency
- learned-structure
- formal-apparatus
rests_on:
- CLAIM-861
- CLAIM-820
bears_on:
- QUESTION-276
- QUESTION-517
uses:
- TERM-140
summary: >-
  The owner's U6 ("Consider a 'self' as a literal sloppy mess of connected
  perspectives"), read as A13 §1 also read it: "many differences in their
  underlying organization have little effect on the responses we can
  measure." A13 §3 made it precise with the Fisher information of a probe
  family, G_Q(z) = J_Q(z)ᵀ Σ⁻¹ J_Q(z), and concluded that "a self can be
  richly differentiated in its underlying organization but appear
  low-dimensional under the tests available to us". The record holds the
  general result: a model's parameter complexity and behavioural complexity
  come apart ([CLAIM-820](CLAIM-820.md)), and sloppiness, like coarse-graining, is defined
  only relative to a chosen set of observables and a demanded precision
  ([CLAIM-861](CLAIM-861.md); [TERM-140](../terms.d/TERM-140.md) for the term, with A13's own caveat that a messy
  network is not thereby sloppy). This entry applies it to the self, which
  no entry did. It is the alternative to [CLAIM-1196](CLAIM-1196.md); the owner chooses.
  The owner's proposal, in the reading A13 gave it.
---
<!-- inactive-ok-file: CLAIM-861 CLAIM-820 TERM-140 CLAIM-835 CLAIM-813 — Proposed; sloppiness relative to observables, parameter and behavioural complexity, the term, metric-relative smallness and sloppiness against singularity, cited 2026-11-22 -->
<!-- inactive-ok-file: CLAIM-1196 — new; the alternative reading, filed in the same batch of 2026-11-22 -->

# CLAIM-1174: A self as a sloppy mess, in the technical sense

## The claim

The owner, U6: "Consider a 'self' as a literal sloppy mess of connected
perspectives." In the technical reading: parameterize the coupled
organization of a self's perspectives by z, and let each affordable probe q
give an observable f_q(z) = E[Y | do(q), z]. For a probe family Q, with
J_Q(z) = ∂F_Q/∂z and Gaussian observation noise of covariance Σ, the local
Fisher information is G_Q(z) = J_Q(z)ᵀ Σ⁻¹ J_Q(z) (A13 §3). The self is
sloppy, under Q, where that spectrum spreads over many decades with no gap
([TERM-140](../terms.d/TERM-140.md)). Then:

- a few combinations of the organization's degrees of freedom fix most of
  what the probes see, and most combinations change it little against noise;
- directions in the kernel of J_Q are invisible to the probes at first
  order;
- a different family has a different G_Q, so which differences are stiff
  is relative to the probes ([CLAIM-861](CLAIM-861.md)).

So a self can have "many internal degrees of freedom while exhibiting
comparatively few distinguishable patterns of agency" (A15 §3), and "a
consistent public character may therefore coexist with considerable
internal multiplicity".

## Cautions A13 and A15 give, which the record holds

- A model is sloppy only if its Fisher spectrum has the right spread of
  small but nonzero eigenvalues; "a messy network alone doesn't establish
  that" (A13 §3; [TERM-140](../terms.d/TERM-140.md), [CLAIM-813](CLAIM-813.md) on sloppiness against singularity).
- A small Fisher eigenvalue is not an unimportant disposition: smallness
  under one metric is not smallness under another (A15 §3; [CLAIM-835](CLAIM-835.md)).
- The measurable directions are observation-relative; the organization's
  structure is not thereby observer-created (A15 §3).

## What would tell for or against it

Whether any self-like organization the record can probe is sloppy is
empirical: fit a model of coupled processes to responses under a declared
probe family and read the spectrum. [QUESTION-517](../questions.d/QUESTION-517.md) asks whether a system's
effective dimensions agree across such measures.
