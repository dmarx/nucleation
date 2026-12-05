---
status: Proposed
promote_when: >-
  A reading of the work confirms that Lloyd states that a
  minimum-mean-squared-error quantizer with a fixed number of levels
  must put each level at the centroid of its cell and each boundary
  midway between adjacent levels, with an algorithm alternating the two
  conditions. Whether the account is right is not asserted.
title: 'A quantizer minimizing mean squared error puts each level at the centroid of its cell and each boundary midway between levels, so its levels follow the input distribution'
statement: >-
  Lloyd shows that a quantizer with a fixed number of levels that
  minimizes mean squared error must place each output level at the
  conditional mean of the input over its cell and each cell boundary
  midway between adjacent levels, and proposes an iteration alternating
  the two conditions, so that the optimal levels and boundaries are set
  by the distribution of the input.
version: 1
tags:
- information-theory
date: '2026-12-05'
source:
- LIT-tmpvlspa
corroborates:
- CLAIM-tmpv33l7
summary: >-
  Lloyd, Least squares quantization in PCM (1982). The account the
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
<!-- inactive-ok-file: LIT-tmpvlspa — Deferred or Proposed; the unread source and the entries the expected account is read against -->

# THEORY-tmpi6aqr: A quantizer minimizing mean squared error puts each level at the centroid of its cell and each boundary midway between levels, so its levels follow the input distribution

Lloyd (1982), IEEE Transactions on Information Theory 28(2), 129-137.

## The account, as expected

Lloyd shows that a quantizer with a fixed number of levels that
minimizes mean squared error must place each output level at the
conditional mean of the input over its cell and each cell boundary
midway between adjacent levels, and proposes an iteration alternating
the two conditions, so that the optimal levels and boundaries are set by
the distribution of the input.

This is the account the record expects to find. It is not quoted from
the work, which is unread.

## Bearing on the record

It corroborates [CLAIM-tmpv33l7](../claims.d/CLAIM-tmpv33l7.md) in its simplest instance: with the budget
of levels and the loss fixed, where a quantizer's resolution goes is set
by the distribution of what it quantizes, so no placement of levels is
best for every input. [CLAIM-tmpz2mwg](../claims.d/CLAIM-tmpz2mwg.md) rests on it: the claim grounds the
work ([LIT-tmpvlspa](../literature.d/LIT-tmpvlspa.md)) and computes its quantizer instance by Lloyd's
iteration, so this THEORY belongs in the claim's grounds. The cube-root
point density [CLAIM-tmpz2mwg](../claims.d/CLAIM-tmpz2mwg.md) names is, on the expected account, a result
of the high-resolution theory of quantization (Panter and Dite;
Bennett), not of this paper; the reading should say which the paper
states.

## What it does not show

That the work states it, until the work is read; whatever rests on it is
as provisional as it is. The conditions are necessary, not sufficient:
the iteration converges to a stationary point, which for some
distributions is not the global optimum. The paper is the 1982
publication of a Bell Laboratories memorandum of 1957. It fixes the
distortion measure and the number of levels; that changing either moves
the optimum is [CLAIM-tmpv33l7](../claims.d/CLAIM-tmpv33l7.md)'s point, not something this work shows.
