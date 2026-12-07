---
number: 2546
status: Proposed
formerly:
- THEORY-tmpy6nhu
promote_when: >-
  A reading of the work confirms that Ziv and Lempel state that a
  sequential algorithm that parses its input by longest matches with a
  window of the past achieves compression asymptotically comparable to
  that of a block-to-variable code designed for a fully specified
  source. Whether the account is right is not asserted.
title: 'Sequential compression by matching against the recent past is universal: it approaches the compression of a code designed for the source without knowing the source'
statement: >-
  Ziv and Lempel propose a sequential compression algorithm that encodes
  each next phrase as the longest match with text in a window of what
  came before, plus one new symbol, and prove that the compression it
  achieves compares, asymptotically, with that of block-to-variable
  codes designed with full knowledge of the source.
version: 1
tags:
- information-theory
date: '2026-12-05'
source:
- LIT-3618
corroborates:
- CLAIM-1855
summary: >-
  Ziv and Lempel, A universal algorithm for sequential data compression
  (1977). The account the record expects to draw from the work,
  attributed at the owner's direction of 2026-12-04 ("file anticipated
  readings from here forward. register the LITs deferred."). It is
  stated from the assistant's prior knowledge of the work. The work is
  unread, so the statement is unverified until read, and the record may
  build on it meanwhile: a claim resting on it carries its Proposed
  standing, and is a reason to read the work sooner (the owner,
  2026-12-02). The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---
<!-- inactive-ok-file: LIT-3618 CLAIM-1611 — Deferred or Proposed; the unread source and the entries the expected account is read against -->

# THEORY-2546: Sequential compression by matching against the recent past is universal: it approaches the compression of a code designed for the source without knowing the source

Ziv and Lempel (1977), IEEE Transactions on Information Theory, 337-343.

## The account, as expected

Ziv and Lempel propose a sequential compression algorithm that encodes
each next phrase as the longest match with text in a window of what came
before, plus one new symbol, and prove that the compression it achieves
compares, asymptotically, with that of block-to-variable codes designed
with full knowledge of the source.

This is the account the record expects to find. It is not quoted from
the work, which is unread.

## Bearing on the record

It corroborates [CLAIM-1855](../claims.d/CLAIM-1855.md)'s first half, that an adaptive procedure
can approach an oracle that knows the right organization in advance: the
dictionary the algorithm works through is not fixed beforehand but is
the recent input itself, so the organization is developed as the data
arrive. It is the counterpoint the exchange (A3) raised against the
thesis that no fixed vocabulary is optimal for every workload
([CLAIM-1611](../claims.d/CLAIM-1611.md), [CLAIM-1846](../claims.d/CLAIM-1846.md)), and on the expected account it sharpens
that thesis rather than refutes it: what is universal is a procedure
that adapts, not a fixed vocabulary, which is where [CLAIM-1844](../claims.d/CLAIM-1844.md)
locates generality. The redundancy by which the adaptive code falls
short of a source-specific one at finite length is the model A3 points
to for the cost of representational development.

## What it does not show

That the work states it, until the work is read; whatever rests on it is
as provisional as it is. The guarantee is asymptotic, over a stated
class of sources, and for compression only; it says nothing about a
downstream consumer's use of the parse, and at finite length the
adaptive code pays a redundancy over the source-specific one. Whether
the 1977 sliding-window scheme carries the guarantee in this form, or
whether the better-known universality for individual sequences belongs
to the incremental-parsing scheme of 1978, is a point the reading should
settle.
