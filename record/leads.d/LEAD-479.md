---
number: 479
status: Open
formerly:
- LEAD-tmp7acqa
title: 'Read Floyd and Warmuth, Moran and Yehudayoff, Hanneke and Kontorovich, and Attias, Hanneke and Ramaswami on sample compression, for which kinds of compression survive the removal of what they did not keep'
short_label: "Read sample compression"
stage: specified
delegation: agent
method:
- reading
urgency: medium
priority: 30
tags:
- learning-theory
- mathematics
- information-theory
date: '2026-12-09'
line:
- records-of-inquiry
- formal-apparatus
presupposes:
- LEAD-472
advances:
- CLAIM-1427
- QUESTION-112
- CLAIM-300
summary: >-
  The sample-compression lineage A2 of the exchange "Paper Neighborhood
  Overview" (ChatGPT, 2026-12-09) sets behind Hopkins et al.'s lossless
  compression: Floyd and Warmuth (1995, [LIT-4095](../literature.d/LIT-4095.md)), Moran and Yehudayoff
  (2016, [LIT-3957](../literature.d/LIT-3957.md)), Hanneke and Kontorovich's stable compression (2021,
  [LIT-3913](../literature.d/LIT-3913.md)) and Attias, Hanneke and Ramaswami (2025, [LIT-3985](../literature.d/LIT-3985.md)). All are
  registered Deferred and unread. A2 says stable compression, where
  removing examples outside the compression set leaves the classifier
  unchanged, and lossless compression "preserve different things"; stable
  compression is a guarantee under removal, the axis of [CLAIM-1427](../claims.d/CLAIM-1427.md) and
  [CLAIM-1978](../claims.d/CLAIM-1978.md). Ranked fourth, after the subject paper it qualifies. The
  plan is the assistant's (Claude, in this session).
---

<!-- pattern-ok-file: retired-citations CLAIM-1978 — Proposed; the correction-budget hierarchy the reading compares against -->

# LEAD-479: Read Floyd and Warmuth, Moran and Yehudayoff, Hanneke and Kontorovich, and Attias, Hanneke and Ramaswami on sample compression, for which kinds of compression survive the removal of what they did not keep

## The plan

Read after [LEAD-472](LEAD-472.md), whose subject paper defines lossless
compression. For each work, state what a compression keeps, what it
guarantees to preserve (a classifier, a generalization bound, an inference
region), and under which change to the sample the guarantee holds. Read in
this order.

1. Floyd and Warmuth (Machine Learning 21(3), 1995), [LIT-4095](../literature.d/LIT-4095.md). Copy:
   OpenAlex lists the publisher's DOI only (10.1007/bf00993593), with no
   repository copy; read it if the publisher's copy is open. The
   definition of a sample compression scheme of size k.
2. Hanneke and Kontorovich (ALT 2021), [LIT-3913](../literature.d/LIT-3913.md). Copy: PMLR v132 and
   arXiv 2011.04586. The definition of stability (removing examples outside
   the compression set leaves the reconstruction unchanged), and whether it
   covers removing examples inside it.
3. Moran and Yehudayoff (JACM 2016), [LIT-3957](../literature.d/LIT-3957.md). Copy: arXiv 1503.06960.
   The size bound 2^O(d) for every class of VC dimension d, and whether
   the scheme is stable.
4. Attias, Hanneke and Ramaswami (ALT 2025), [LIT-3985](../literature.d/LIT-3985.md). Copy: PMLR v272 and
   arXiv 2410.13012. A2 says they find "limits on bounded-size compression
   in robust settings"; say what the robust setting is and whether the
   limit is of the same kind as [CLAIM-1978](../claims.d/CLAIM-1978.md)'s unbounded-deletion end.

File a NOTE and a THEORY for each work read.

## Outcomes

- [CLAIM-1427](../claims.d/CLAIM-1427.md): a stable compression is safe for one correction family,
  removal of what it did not keep, and for the query "what is the
  classifier". If stability is so defined, it is an instance of [CLAIM-1427](../claims.d/CLAIM-1427.md)
  for that family and query, to be filed as a CASE that illustrates it;
  if stability allows the classifier to change on a removal that some
  query would detect, the two notions differ and the dated note on
  [CLAIM-1427](../claims.d/CLAIM-1427.md) says how.
- [CLAIM-1978](../claims.d/CLAIM-1978.md): stability that covers only removal of unkept examples is
  consistent with it, since its deletions are of named points, kept or
  not. A scheme of bounded size that keeps the threshold class's inference
  region exact under removal of kept examples too would contradict its
  unbounded-deletion end, and is to be checked against its derivation at
  once.
- [QUESTION-112](../questions.d/QUESTION-112.md) and [CLAIM-300](../claims.d/CLAIM-300.md): ordinary compression preserves a
  generalization guarantee, lossless compression an inference region. Say
  for which family of future decisions each is sufficient; the dated note
  on [QUESTION-112](../questions.d/QUESTION-112.md) records the comparison, and [CLAIM-300](../claims.d/CLAIM-300.md) gains a learning
  case if one of them is a sufficient statistic for a fixed family.
