---
number: 2402
status: Proposed
formerly:
- THEORY-tmphwuex
promote_when: >-
  A reading of the work confirms that Manheim and Garrabrant state that the
  failures grouped under Goodhart's law are four distinct mechanisms,
  regressional, extremal, causal and adversarial, by which optimizing a
  proxy separates it from its goal. Whether the account is right is not
  asserted.
title: 'Goodhart''s law divides into regressional, extremal, causal and adversarial variants'
short_label: "Four Goodhart variants"
statement: >-
  Manheim and Garrabrant propose that the failures grouped under Goodhart's
  law are four distinct mechanisms by which optimizing a proxy separates it
  from its goal: regressional, where selecting on a noisy proxy also selects
  its noise; extremal, where optimization drives the proxy into a region in
  which its relation to the goal no longer holds; causal, where intervening
  on the proxy breaks a correlation that did not run through the
  intervention; and adversarial, where other agents exploit the proxy for
  their own ends
version: 1
tags:
- causality
- mathematical-statistics
- social-science
date: '2026-12-02'
source:
- LIT-3376
summary: >-
  Manheim and Garrabrant, Categorizing Variants of Goodhart's Law (2018).
  The account the record expects to draw from the work, attributed at the
  owner's direction of 2026-12-02 ("and yes, go ahead and write expected
  readings where they're still needed"). It is stated from the assistant's
  prior knowledge of the work. The work is unread, so the statement is
  unverified until read, and the record may build on it meanwhile: a claim
  resting on it carries its Proposed standing, and is a reason to read the
  work sooner (the owner, 2026-12-02). The wording is the assistant's
  (Claude, in this session); adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1397, CLAIM-1410 — Deferred or Proposed; the unread source and the entries the expected account is read against -->

# THEORY-2402: Goodhart's law divides into regressional, extremal, causal and adversarial variants

David Manheim and Scott Garrabrant, "Categorizing Variants of Goodhart's
Law", arXiv 1803.04585, 2018, [LIT-3376](../literature.d/LIT-3376.md).

## The account, as expected

The authors take Goodhart's law, that a measure used as a target ceases to
be a good measure, to cover several mechanisms that call for different
responses. In the regressional variant the proxy and the goal differ by
noise, and choosing the proxy's best values picks out cases where the noise
is favourable, so the goal falls short of what the proxy promises even with
no change in the relation. In the extremal variant the relation between them
holds over the range observed and fails at the extremes optimization
reaches. In the causal variant the proxy and the goal are correlated through
a common cause or through the goal's effect on the proxy, and acting on the
proxy directly does not move the goal. In the adversarial variant agents
whose aims differ from the optimizer's act on the proxy, or are drawn in, to
serve their own aims. They give subcategories and note that real cases mix
the variants.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

[CLAIM-1397](../claims.d/CLAIM-1397.md) (SEO is adversarial and causal Goodhart, and a ranking escapes
only by reading effects costly to forge) classifies search engine
optimization in these categories and names them with no reading behind them,
the gap the audit A79-A85 item 3.10 found. It rests on the account, so the
lead should add this THEORY to [CLAIM-1397](../claims.d/CLAIM-1397.md)'s `grounds`; the claim then
carries the reading's Proposed standing, and [LEAD-311](../leads.d/LEAD-311.md), which plans the
reading, should be done first among the Goodhart readings.

It bears on [TERM-183](../terms.d/TERM-183.md) (Goodhart effect) and [DISTINCTION-003](../distinctions.d/DISTINCTION-003.md) (the Goodhart
effect corrupts the measure, the Campbell effect the measured), on
[CLAIM-1410](../claims.d/CLAIM-1410.md) and its objection [CLAIM-1655](../claims.d/CLAIM-1655.md), and on the outline's F59 (which
Goodhart sense performative stability removes). On the account, the
information a ranking loses to publishers' response is causal and
adversarial Goodhart, and the over-representation of noisy winners at the
top is regressional, which arises without any response; [CLAIM-1655](../claims.d/CLAIM-1655.md)'s
sense, lost information that retraining cannot restore, is the first two,
and the lag [CLAIM-1410](../claims.d/CLAIM-1410.md) removes is neither. That sorting is the assistant's,
not the paper's, so no relation is written.

## What it does not show

That the work states it, until the work is read; whatever rests on it is as
provisional as it is. The taxonomy is a conceptual one, with simple models
for some variants; it does not say how much each variant contributes in any
domain, and its authors grant that the categories overlap in practice.
