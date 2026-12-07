---
status: Proposed
promote_when: >-
  A reading of the work confirms that Whittington, Bachmann and Pimentel
  state that deciding whether a vocabulary of bounded size, chosen
  directly or built by bottom-up merges, compresses a dataset to at most
  a given number of symbols is NP-complete. Whether the account is right
  is not asserted.
title: 'Finding a tokenizer that compresses a dataset to a given size is NP-complete, for direct vocabulary choice and for bottom-up merges'
statement: >-
  Whittington, Bachmann and Pimentel prove that tokenisation, posed as
  choosing a vocabulary of bounded size, directly or as a sequence of
  bottom-up merges, that compresses a dataset to at most a given number
  of symbols, is NP-complete in both variants.
version: 1
tags:
- operations-research
- representation-learning
date: '2026-12-05'
source:
- LIT-tmpwyp8r
summary: >-
  Whittington, Bachmann and Pimentel, Tokenisation is NP-complete
  (2025). The account the record expects to draw from the work,
  attributed at the owner's direction of 2026-12-04 ("file anticipated
  readings from here forward. register the LITs deferred."). It is
  stated from the assistant's prior knowledge of the work. The work is
  unread, so the statement is unverified until read, and the record may
  build on it meanwhile: a claim resting on it carries its Proposed
  standing, and is a reason to read the work sooner (the owner,
  2026-12-02). The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---
<!-- inactive-ok-file: LIT-tmpwyp8r — Deferred or Proposed; the unread source and the entries the expected account is read against -->

# THEORY-tmp183cb: Finding a tokenizer that compresses a dataset to a given size is NP-complete, for direct vocabulary choice and for bottom-up merges

Whittington, Bachmann and Pimentel (2025), Proceedings of the 63rd Annual Meeting of the ACL (Volume 1: Long Papers), 28133-28153.

## The account, as expected

Whittington, Bachmann and Pimentel prove that tokenisation, posed as
choosing a vocabulary of bounded size, directly or as a sequence of
bottom-up merges, that compresses a dataset to at most a given number of
symbols, is NP-complete in both variants.

This is the account the record expects to find. It is not quoted from
the work, which is unread.

## Bearing on the record

It is the complement the exchange (A3) names to [CLAIM-tmp3jbi6](../claims.d/CLAIM-tmp3jbi6.md): that
claim says no one tokenizer is optimal for every workload; this says
that with the workload fixed and token count the objective, finding the
optimum is intractable in general. It bears on [CLAIM-tmpprsug](../claims.d/CLAIM-tmpprsug.md), which
separates token count from downstream adequacy: the objective proved
hard is the one that claim says does not measure adequacy, so the
hardness carries to a downstream objective only by further argument. It
bears on [QUESTION-tmp1k2qz](../questions.d/QUESTION-tmp1k2qz.md), whose vocabularies built by merges are the
bottom-up variant here, without answering it. No relation is marked: the
account limits what can be found, and supports or opposes no claim of
the filing.

## What it does not show

That the work states it, until the work is read; whatever rests on it is
as provisional as it is. The hardness is worst-case and for the
compression objective; it says nothing of how far greedy merging falls
short on natural corpora, and whether the optimization can be
approximated is a separate question, which the later [LIT-tmpwq59n](../literature.d/LIT-tmpwq59n.md) takes
up.
