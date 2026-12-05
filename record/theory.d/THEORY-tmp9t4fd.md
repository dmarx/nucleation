---
status: Proposed
promote_when: >-
  A reading of the work confirms that Abramson states that a kernel
  estimate whose per-observation bandwidth varies as the inverse square
  root of the density has bias of fourth rather than second order in the
  bandwidth. Whether the account is right is not asserted.
title: 'Letting the kernel bandwidth vary as the inverse square root of the density lowers the bias of a kernel density estimate by two orders'
statement: >-
  Abramson finds that a kernel density estimate in which the bandwidth
  attached to each observation is proportional to the inverse square
  root of the density there has, at a point, bias of fourth order in the
  bandwidth rather than the second order of a fixed bandwidth, with no
  worse order of variance, so that the best smoothing is allocated
  unevenly over the domain, finer where the data are dense
version: 1
tags:
- mathematical-statistics
date: '2026-12-05'
source:
- LIT-tmpo81jt
corroborates:
- CLAIM-tmpp6cv9
summary: >-
  Abramson, bandwidth variation in kernel estimates (1982). The account
  the record expects to draw from the work, attributed at the owner's
  direction of 2026-12-04 ("file anticipated readings from here forward.
  register the LITs deferred."). It is stated from the assistant's prior
  knowledge of the work. The work is unread, so the statement is
  unverified until read, and the record may build on it meanwhile: a
  claim resting on it carries its Proposed standing, and is a reason to
  read the work sooner (the owner, 2026-12-02). The wording is the
  assistant's (Claude, in this session); adopting it is the owner's
  call.
---
<!-- inactive-ok-file: LIT-tmpo81jt — Deferred; the unread source of the expected account -->

# THEORY-tmp9t4fd: Letting the kernel bandwidth vary as the inverse square root of the density lowers the bias of a kernel density estimate by two orders

Abramson (1982), Annals of Statistics 10(4), 1217-1223.

## The account, as expected

Abramson finds that a kernel density estimate in which the bandwidth
attached to each observation is proportional to the inverse square root
of the density there has, at a point, bias of fourth order in the
bandwidth rather than the second order of a fixed bandwidth, with no
worse order of variance, so that the best smoothing is allocated
unevenly over the domain, finer where the data are dense.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

It corroborates [CLAIM-tmpp6cv9](../claims.d/CLAIM-tmpp6cv9.md): within one estimate, on one sample, the
best smoothing is not one value but varies with the local density. It is
an instance of an allocation of resolution that follows a power of the
density, the form of [CLAIM-tmpz2mwg](../claims.d/CLAIM-tmpz2mwg.md), though reached by cancelling bias
terms rather than by minimizing that claim's functional, so it is named
there in prose only. It is the density-adaptive allocation that
[LEAD-tmp0w1ma](../leads.d/LEAD-tmp0w1ma.md) would set against error-adaptive and utility-adaptive ones.

## What it does not show

That the work states this, until it is read. The gain is pointwise and
asymptotic, and the estimator needs a pilot estimate of the density to
set the bandwidths; later work (Terrell and Scott among others) found
that the bias reduction does not hold in the tails without clipping the
bandwidths, a known limit of the square-root law as a global rule.
