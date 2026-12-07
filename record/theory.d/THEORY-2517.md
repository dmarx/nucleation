---
number: 2517
status: Proposed
formerly:
- THEORY-tmp7aw9p
promote_when: >-
  A reading of the work confirms that Shlezinger, Eldar and Rodrigues
  state that a quantization system designed jointly for a linear
  estimation task nears unquantized performance with far fewer bits than
  one designed to recover the signal. Whether the account is right is
  not asserted.
title: 'A quantizer designed for the downstream estimation task needs far fewer bits than one designed to reconstruct the signal'
statement: >-
  Shlezinger, Eldar and Rodrigues propose designing a quantization
  system limited to identical scalar quantizers, with an analog combiner
  before them and digital processing after them, jointly for the task of
  estimating a linear function of the observed signal rather than for
  recovering the signal itself, and find that with few bits the
  task-based design comes close to the estimation error achievable
  without quantization, where a design that quantizes to recover the
  signal would need many more bits
version: 1
tags:
- information-theory
date: '2026-12-05'
source:
- LIT-3596
corroborates:
- CLAIM-088
- CLAIM-1847
summary: >-
  Shlezinger, Eldar and Rodrigues, hardware-limited task-based
  quantization (2018). The account the record expects to draw from the
  work, attributed at the owner's direction of 2026-12-04 ("file
  anticipated readings from here forward. register the LITs deferred.").
  It is stated from the assistant's prior knowledge of the work. The
  work is unread, so the statement is unverified until read, and the
  record may build on it meanwhile: a claim resting on it carries its
  Proposed standing, and is a reason to read the work sooner (the owner,
  2026-12-02). The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---
<!-- inactive-ok-file: LIT-3596 — Deferred; the unread source of the expected account -->

# THEORY-2517: A quantizer designed for the downstream estimation task needs far fewer bits than one designed to reconstruct the signal

Shlezinger, Eldar and Rodrigues (2018), arXiv 1807.08305; IEEE Transactions on Signal Processing 67(20), 2019.

## The account, as expected

Shlezinger, Eldar and Rodrigues propose designing a quantization system
limited to identical scalar quantizers, with an analog combiner before
them and digital processing after them, jointly for the task of
estimating a linear function of the observed signal rather than for
recovering the signal itself, and find that with few bits the task-based
design comes close to the estimation error achievable without
quantization, where a design that quantizes to recover the signal would
need many more bits.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

It corroborates [CLAIM-088](../claims.d/CLAIM-088.md): task-sensitive preservation of information is
established in signal processing, and this is one of its founding results
in quantization. It corroborates [CLAIM-1847](../claims.d/CLAIM-1847.md): under a fixed bit budget,
the representation that serves a consumer's task differs from the one
that serves reconstruction, so neither is optimal apart from what the
consumer must do. It is the formal pair the exchange sets beside
compression-optimal and operationally optimal tokenization.

## What it does not show

That the work states this, until it is read. As expected, the analysis
is for linear estimation under mean squared error with Gaussian-like
models and hardware limited to scalar quantizers. Quantization is lossy
and ordinary tokenization lossless, so the carry-over to tokenizers needs
the bounded computation of the consumer that the exchange itself names as
a caveat.
