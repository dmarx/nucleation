---
status: Proposed
promote_when: >-
  A reading of the work confirms that Berger and Oliger state finer
  subgrids are placed and removed by estimated local truncation error,
  recursively and as the solution evolves, to reach a required accuracy
  at less work than a uniform grid. Whether the account is right is not
  asserted.
title: 'Refining a grid locally where the estimated error is large reaches a required accuracy with far less work than a uniformly fine grid'
statement: >-
  Berger and Oliger propose adaptive mesh refinement for hyperbolic
  partial differential equations: finer subgrids, with proportionally
  finer time steps, are placed recursively over the regions where an
  estimate of the local truncation error exceeds a tolerance, and are
  regridded as the solution evolves, adding refinement where it is
  needed and removing it where it is not, so that the required accuracy
  is reached with much less computation than a uniformly fine grid
version: 1
tags:
- mathematics
date: '2026-12-05'
source:
- LIT-tmp509qa
summary: >-
  Berger and Oliger, adaptive mesh refinement for hyperbolic PDEs
  (1984). The account the record expects to draw from the work,
  attributed at the owner's direction of 2026-12-04 ("file anticipated
  readings from here forward. register the LITs deferred."). It is
  stated from the assistant's prior knowledge of the work. The work is
  unread, so the statement is unverified until read, and the record may
  build on it meanwhile: a claim resting on it carries its Proposed
  standing, and is a reason to read the work sooner (the owner,
  2026-12-02). The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---
<!-- inactive-ok-file: LIT-tmp509qa — Deferred or Proposed; the unread source and the entries the expected account is read against -->

# THEORY-tmp7g1ke: Refining a grid locally where the estimated error is large reaches a required accuracy with far less work than a uniformly fine grid

Berger and Oliger (1984), Journal of Computational Physics 53(3), 484-512 ([LIT-tmp509qa](../literature.d/LIT-tmp509qa.md)).

## The account, as expected

Berger and Oliger propose adaptive mesh refinement for hyperbolic partial
differential equations: finer subgrids, with proportionally finer time
steps, are placed recursively over the regions where an estimate of the
local truncation error exceeds a tolerance, and are regridded as the
solution evolves, adding refinement where it is needed and removing it
where it is not, so that the required accuracy is reached with much less
computation than a uniformly fine grid.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

[CLAIM-tmpryshn](../claims.d/CLAIM-tmpryshn.md) rests on it: that claim names this work in its
`grounds` for development as the selective reallocation of resolution,
refining where inadequacy has become consequential and coarsening where
refinement no longer serves; the lead adds this THEORY to its `grounds`.
It is the error-adaptive case for [LEAD-tmp0w1ma](../leads.d/LEAD-tmp0w1ma.md) and an instance of the
allocation [CLAIM-tmpz2mwg](../claims.d/CLAIM-tmpz2mwg.md) derives, with local error as the weight.

## What it does not show

That the work states it, until the work is read; whatever rests on it is
as provisional as it is. The `promote_when` asks only that a reading
confirm the work states this account.

The refinement criterion is numerical error against a fixed equation
and a fixed accuracy target, so the objective that sets the allocation
does not move; it shows reallocation tracking a changing solution, not a
changing objective. The grids are a means of computing one answer, not a
representation kept for later use.
