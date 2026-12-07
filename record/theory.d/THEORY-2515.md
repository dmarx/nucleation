---
number: 2515
status: Proposed
formerly:
- THEORY-tmp3wmo3
promote_when: >-
  A reading of the work confirms that Scott states that the histogram
  bin width minimizing integrated mean squared error is
  (6/(n∫f'²))^(1/3), and proposes the normal-reference rule of about
  3.49 s n^(−1/3). Whether the account is right is not asserted.
title: 'The histogram bin width that minimizes integrated mean squared error shrinks as the cube root of the sample size and is set by the roughness of the density'
statement: >-
  Scott finds that the asymptotic integrated mean squared error of a
  histogram of n observations with bin width h is minimized at h* =
  (6/(n∫f'(x)²dx))^(1/3), so that the best bin width shrinks as n^(−1/3)
  and widens with the smoothness of the density, and proposes as a
  data-based choice the value this gives for a normal density, about
  3.49 s n^(−1/3) with s the sample standard deviation
version: 1
tags:
- mathematical-statistics
date: '2026-12-05'
source:
- LIT-3590
corroborates:
- CLAIM-1856
summary: >-
  Scott, on optimal and data-based histograms (1979). The account the
  record expects to draw from the work, attributed at the owner's
  direction of 2026-12-04 ("file anticipated readings from here forward.
  register the LITs deferred."). It is stated from the assistant's prior
  knowledge of the work. The work is unread, so the statement is
  unverified until read, and the record may build on it meanwhile: a
  claim resting on it carries its Proposed standing, and is a reason to
  read the work sooner (the owner, 2026-12-02). The wording is the
  assistant's (Claude, in this session); adopting it is the owner's
  call.
---
<!-- inactive-ok-file: LIT-3590 — Deferred; the unread source of the expected account -->

# THEORY-2515: The histogram bin width that minimizes integrated mean squared error shrinks as the cube root of the sample size and is set by the roughness of the density

Scott (1979), Biometrika 66(3), 605-610.

## The account, as expected

Scott finds that the asymptotic integrated mean squared error of a
histogram of n observations with bin width h is minimized at h* =
(6/(n∫f'(x)²dx))^(1/3), so that the best bin width shrinks as n^(−1/3)
and widens with the smoothness of the density, and proposes as a
data-based choice the value this gives for a normal density, about 3.49
s n^(−1/3) with s the sample standard deviation.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

[CLAIM-1850](../claims.d/CLAIM-1850.md) rests on what this account holds: its formula and its
reading, that the best granularity moves with the sample size while the
target and the loss stay fixed, are Scott's result. The claim names the
work in `grounds`; this reading is the account it would rest on, and the
lead may add it there. It corroborates [CLAIM-1856](../claims.d/CLAIM-1856.md), which places the
memory-schema thesis among results like this one, where the best
resolution is fixed by the data available and the structure of the
target.

## What it does not show

That the work states this, until it is read. The result is asymptotic
and for a smooth density; the normal-reference rule is known to
oversmooth densities that are skewed, heavy-tailed or multimodal, which is
the standard criticism of it and the reason later rules (Freedman and
Diaconis among them) replaced the standard deviation with robust scales.
It concerns one global bin width, not an allocation that varies over the
domain.
