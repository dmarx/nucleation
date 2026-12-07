---
number: 2522
status: Proposed
formerly:
- THEORY-tmpy1ijp
promote_when: >-
  A reading of the work confirms that Sheather and Jones state that the
  solve-the-equation plug-in bandwidth, estimating the curvature
  functional with a pilot bandwidth of its own order tied to the
  bandwidth sought, is reliable and much less variable than
  least-squares cross-validation. Whether the account is right is not
  asserted.
title: 'A plug-in bandwidth that estimates the density''s curvature with a pilot bandwidth of its own is a reliable data-based choice for kernel density estimation'
statement: >-
  Sheather and Jones propose choosing the bandwidth of a kernel density
  estimate by solving the equation for the asymptotically optimal
  bandwidth with the unknown curvature functional of the density, the
  integral of its squared second derivative, estimated by a kernel
  estimate whose pilot bandwidth is of a different order in n and is
  written as a function of the bandwidth sought, and find that the
  resulting bandwidth is far less variable than least-squares
  cross-validation and performs well across a range of densities
version: 1
tags:
- mathematical-statistics
date: '2026-12-05'
source:
- LIT-3594
corroborates:
- CLAIM-1854
- CLAIM-1856
summary: >-
  Sheather and Jones, a reliable data-based bandwidth selection method
  (1991). The account the record expects to draw from the work,
  attributed at the owner's direction of 2026-12-04 ("file anticipated
  readings from here forward. register the LITs deferred."). It is
  stated from the assistant's prior knowledge of the work. The work is
  unread, so the statement is unverified until read, and the record may
  build on it meanwhile: a claim resting on it carries its Proposed
  standing, and is a reason to read the work sooner (the owner,
  2026-12-02). The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---
<!-- inactive-ok-file: LIT-3594 — Deferred; the unread source of the expected account -->

# THEORY-2522: A plug-in bandwidth that estimates the density's curvature with a pilot bandwidth of its own is a reliable data-based choice for kernel density estimation

Sheather and Jones (1991), Journal of the Royal Statistical Society Series B 53(3), 683-690.

## The account, as expected

Sheather and Jones propose choosing the bandwidth of a kernel density
estimate by solving the equation for the asymptotically optimal
bandwidth with the unknown curvature functional of the density, the
integral of its squared second derivative, estimated by a kernel
estimate whose pilot bandwidth is of a different order in n and is
written as a function of the bandwidth sought, and find that the
resulting bandwidth is far less variable than least-squares
cross-validation and performs well across a range of densities.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

It corroborates [CLAIM-1854](../claims.d/CLAIM-1854.md) from inside one procedure: to choose the
bandwidth for the density, the method estimates a functional of its
second derivative, and the bandwidth right for that auxiliary estimand is
of a different order from the one right for the density, on the same data
with the same kernel. It corroborates [CLAIM-1856](../claims.d/CLAIM-1856.md) as one of the
data-based resolution choices that claim names.

## What it does not show

That the work states this, until it is read. The method rests on
asymptotic expansions and, at its last stage, on a reference density for
the higher-order functional; it is known to oversmooth somewhat for
multimodal densities. It chooses one global bandwidth.
