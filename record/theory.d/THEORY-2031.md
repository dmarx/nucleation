---
number: 2031
status: Proposed
formerly:
- THEORY-tmpitdat
title: 'Chaotic deep nets grow curvature exponentially'
statement: >-
  Poole, Lahiri, Raghu, Sohl-Dickstein and Ganguli show, in the mean-field
  theory of wide random fully connected networks, that the slope of the
  correlation map at correlation 1 divides the weight and bias variances
  into an ordered phase, where nearby inputs converge, and a chaotic one,
  where they separate; that in the chaotic phase an input curve's length
  grows exponentially with depth while its curvature holds at a fixed point,
  so its global curvature grows exponentially with depth; and that a
  one-hidden-layer network can extend a curve's length only in proportion to
  its width
version: 1
source:
- LIT-2842
tags:
- learning-theory
- representation-learning
date: '2026-11-19'
promote_when: >-
  An independent derivation or simulation reproduces the χ1 = 1 phase
  boundary, the length and curvature recursions for a circle at the
  fixed-point radius with the exponential growth of its Gauss-map length
  in the chaotic phase, and Theorem 1's bound on shallow networks.
corroborates:
- CLAIM-360
bears_on:
- QUESTION-281
summary: >-
  From the reading of [LIT-2842](../literature.d/LIT-2842.md) in [NOTE-2099](../notes.d/NOTE-2099.md). The mean-field theory
  Schoenholz and colleagues build on. Proposed until its promote_when is
  met.
---
<!-- pattern-ok-file: retired-citations THEORY-080 — not in force; entries this reading runs parallel to, moved here from their dated notes in the sweep of 2026-12-21 -->

# THEORY-2031: Chaotic deep nets grow curvature exponentially

## The account

In a wide random network with Gaussian weights and biases, signal
propagation becomes deterministic: one map gives the squared length of
an input across layers, another the correlation of two inputs. The slope
χ1 of the correlation map at 1 is the per-layer stretch of a small
perturbation, its logarithm a Lyapunov exponent; χ1 = 1 separates an
ordered phase, where inputs converge, from a chaotic one, where they
separate, and finite depth makes the chaos transient. In the chaotic
phase a one-dimensional input manifold's length grows exponentially with
depth while its extrinsic curvature approaches a fixed point, so its
global curvature grows exponentially with depth and not with width. Any
one-hidden-layer network with a monotone bounded nonlinearity bounds the
length linearly in its width (Theorem 1).

## Evidence

Derivations in the large-width limit, simulations of tanh networks, and
a theorem for shallow networks. At initialization only; the link from
curve length to approximation is numerical.

## Parallels

- [THEORY-080](THEORY-080.md): Poole and colleagues' covariance maps are, in substance, the layerwise Gaussian-process kernel recursion. The identification is the reader's. A parallel (no page in the note).
- [QUESTION-125](../questions.d/QUESTION-125.md): background: in the mean-field maps χ1 = 1 is a bifurcation of the layer map, where the fixed point at correlation 1 loses stability and one below 1 appears (§3); there is no block or gap in the setting, so it supplies only the bifurcation half.
- [THEORY-206](THEORY-206.md): Poole and colleagues separate depth from width for generic random networks, by geometry (Theorem 1, against exponential growth of curve length), where this account does it for monomials at fixed neuron count.
- [THEORY-407](THEORY-407.md): a parallel. The log of χ1 is related to the Lyapunov exponent of a mean-field average over products of random Jacobians at initialization, the i.i.d. random-product setting this account fits.
- [THEORY-086](THEORY-086.md): a parallel: the mean-field covariance recursion is the layerwise kernel recursion behind [THEORY-086](THEORY-086.md), at initialization; the identification is the reader's, not the paper's.
