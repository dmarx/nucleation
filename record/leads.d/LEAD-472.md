---
number: 472
status: Open
formerly:
- LEAD-tmp1d2jf
title: 'Read Hopkins, Kane, Lovett and Moshkovitz on bounded-memory active learning, with Kane et al. on inference dimension and Bhattacharjee and Mahajan, for what a memory that keeps its inferences must keep besides to stay revisable'
short_label: "Read Hopkins on memory"
version: 2
history:
- version: 2
  date: '2026-12-22'
  note: >-
    metadata; `blocked_on` names the owner's ruling this lead's notes
    leave open (the owner-waits study)
stage: specified
delegation: agent
blocked_on:
- 'the owner''s ruling on whether Theorem 15''s corner point defeats CLAIM-1977 or narrows it (the filed lean: narrowing)'
method:
- reading
urgency: high
priority: 10
tags:
- learning-theory
- mathematics
date: '2026-12-09'
line:
- records-of-inquiry
- learning-and-inquiry
- formal-apparatus
advances:
- QUESTION-611
- CLAIM-1427
- QUESTION-110
- CLAIM-1977
summary: >-
  The work the owner asked about at U1 of the exchange "Paper Neighborhood
  Overview" (ChatGPT, 2026-12-09), Hopkins, Kane, Lovett and Moshkovitz
  (COLT 2021), [LIT-4007](../literature.d/LIT-4007.md), with its author's exposition ([LIT-4093](../literature.d/LIT-4093.md)), its
  closest predecessor (Kane, Lovett, Moran and Zhang, FOCS 2017, [LIT-4126](../literature.d/LIT-4126.md)),
  its noise-tolerant companion ([LIT-4019](../literature.d/LIT-4019.md)) and the memory model A4 §8 sets
  against it (Bhattacharjee and Mahajan, ALT 2022, [LIT-4111](../literature.d/LIT-4111.md)). All are
  registered Deferred and unread. The curation entry's owner's choices name
  Hopkins et al. as the first candidate; [QUESTION-611](../questions.d/QUESTION-611.md) is built on A2's
  account of the paper, and its assumptions, so the reading would confirm
  or shift the question the exchange filed. Ranked first for both reasons.
  The plan is the assistant's (Claude, in this session).
---

<!-- pattern-ok-file: retired-citations CLAIM-1977, CLAIM-1978 — Proposed; filed from the same exchange and named as what the reading checks -->
<!-- pattern-ok-file: retired-citations THEORY-2660, THEORY-2659, THEORY-2661, THEORY-2662, CLAIM-2002, ARG-329 — Proposed, Skimmed, Rejected or new; filed by the lead's run of 2026-12-11 -->

# LEAD-472: Read Hopkins, Kane, Lovett and Moshkovitz on bounded-memory active learning, with Kane et al. on inference dimension and Bhattacharjee and Mahajan, for what a memory that keeps its inferences must keep besides to stay revisable

## The plan

Read in this order.

1. Hopkins, "How to Actively Learn in Bounded Memory" (2021 blog post),
   [LIT-4093](../literature.d/LIT-4093.md), for orientation only. Copy: the post itself is open on
   ucsdml.github.io; OpenAlex does not index it. Say nothing on the record
   from it that the paper does not also say.
2. Hopkins, Kane, Lovett and Moshkovitz (COLT 2021), [LIT-4007](../literature.d/LIT-4007.md). Copy: PMLR
   v134 (hopkins21a) and arXiv 2102.05047, CC BY. Look for:
   - the definition of lossless sample compression (A2: a kept subset W
     with I(q(W)) = I(q(S)), |W| ≤ k) and whether it is stated for every
     stream or for the stream the learner sees; whether the kept W is the
     least such subset or merely a small one;
   - the assumptions A2 §9 lists, "Realizability" and "Correct oracle
     answers", and whether any result survives a withdrawn label;
   - Theorem 15 as stated: query complexity, memory, unlabeled sample
     consumption and runtime, each as a function of ε, δ and the
     compression size (A2: queries logarithmic in 1/(εδ), memory constant,
     samples and runtime "roughly with inverse error");
   - the open problem A2 reports in Appendix C, whether finite inference
     dimension implies lossless compression.
3. Kane, Lovett, Moran and Zhang (FOCS 2017), [LIT-4126](../literature.d/LIT-4126.md). Copy: arXiv
   1704.03564. Look for the definition of inference dimension and whether
   it is relative to the query family (label queries alone against label
   and comparison queries). [LEAD-466](LEAD-466.md)'s step 4 needs exactly this.
4. Hopkins, Kane, Lovett and Mahajan (COLT 2020), [LIT-4019](../literature.d/LIT-4019.md). Copy: PMLR
   v125 and arXiv 2001.05497. Look for what reliability means under
   Massart and Tsybakov noise, and whether the learner keeps anything that
   would let a wrong answer be withdrawn rather than outvoted.
5. Bhattacharjee and Mahajan (ALT 2022), [LIT-4111](../literature.d/LIT-4111.md). Copy: PMLR v167 and
   arXiv 2201.03806. Look for the memory model (which facts are kept, which
   questions arrive, against which experts regret is measured) and whether
   a kept fact can be retracted. A4 could not confirm that it cites
   Hopkins et al.; say whether it does.

File a NOTE and a THEORY for each work read (read-and-file), with the
dated notes the outcomes below call for.

## Outcomes

- [QUESTION-611](../questions.d/QUESTION-611.md)'s gap is that the paper's criterion holds what is inferred
  fixed because nothing is ever withdrawn. If the paper assumes
  realizability and a correct oracle as A2 says, the gap stands and the
  question is unchanged. If [LIT-4019](../literature.d/LIT-4019.md) or the paper keeps something that
  lets a conclusion be withdrawn in bounded memory, the question narrows to
  that case, and the note on [QUESTION-611](../questions.d/QUESTION-611.md) says which part is answered.
- [CLAIM-1427](../claims.d/CLAIM-1427.md): lossless compression should be a condensation safe for
  insertions under label queries, the insertion-only end of [CLAIM-1978](../claims.d/CLAIM-1978.md). A
  definition that keeps the inference region for every insertion sequence
  supports that reading; one that keeps it only for the observed stream
  qualifies it, since [CLAIM-1427](../claims.d/CLAIM-1427.md) quantifies over all sequences. Either way
  the dated note on [CLAIM-1427](../claims.d/CLAIM-1427.md) says which.
- [QUESTION-110](../questions.d/QUESTION-110.md): an inference dimension defined relative to the query
  family supports the dated note of 2026-12-09 (inference dimension as
  query-relative) and gives [LEAD-466](LEAD-466.md) its fourth parameter; one defined
  for a fixed family qualifies that note.
- [CLAIM-1977](../claims.d/CLAIM-1977.md) cites Theorem 15 as one point of evidence for a trade. Bounds
  on queries, memory and samples that are each attained only at the
  others' expense support it; bounds that are independent of one another
  are the corner point its `defeated_if` names, for this problem.
- [LIT-4111](../literature.d/LIT-4111.md) against [LIT-4007](../literature.d/LIT-4007.md) settles whether A4 §8's contrast (deductive
  redundancy against anticipated usefulness) is the two papers' or A's.

## Note of 2026-12-11: run by a lead worker; all five read and filed

All five works were read from lawful copies fetched 2026-12-11 with no
obstacle (arXiv; the PMLR proceedings for [LIT-4007](../literature.d/LIT-4007.md) and [LIT-4111](../literature.d/LIT-4111.md); the
post's own address), and each LIT moved to Active.

- [LIT-4093](../literature.d/LIT-4093.md), read in full ([NOTE-2563](../notes.d/NOTE-2563.md)) for orientation; no THEORY, as
  it adds nothing the paper does not prove.
- [LIT-4007](../literature.d/LIT-4007.md), read in full ([NOTE-2561](../notes.d/NOTE-2561.md), [THEORY-2660](../theory.d/THEORY-2660.md)).
- [LIT-4126](../literature.d/LIT-4126.md), in part ([NOTE-2564](../notes.d/NOTE-2564.md), [THEORY-2659](../theory.d/THEORY-2659.md)).
- [LIT-4019](../literature.d/LIT-4019.md), in part ([NOTE-2565](../notes.d/NOTE-2565.md), [THEORY-2661](../theory.d/THEORY-2661.md)).
- [LIT-4111](../literature.d/LIT-4111.md), in part ([NOTE-2562](../notes.d/NOTE-2562.md), [THEORY-2662](../theory.d/THEORY-2662.md)).

The outcomes:

- **[QUESTION-611](../questions.d/QUESTION-611.md)**: the gap stands. Realizable and valid answers, as A2
  said; neither the noise-tolerant companion nor the regret model keeps
  anything that lets a conclusion be withdrawn. Unchanged.
- **[CLAIM-1427](../claims.d/CLAIM-1427.md)**: the definition holds for every sample, not the stream
  seen, but per set. With labels alone it is insertion-safe; with
  comparisons it is not by definition alone ([CLAIM-2002](../claims.d/CLAIM-2002.md), the
  assistant's derivation and a brute-force counterexample, script in
  scratch/studies/lead-472/).
- **[QUESTION-110](../questions.d/QUESTION-110.md)**: inference dimension is query-relative, supporting the
  note of 2026-12-09; [LEAD-466](LEAD-466.md) has its reading.
- **[CLAIM-1977](../claims.d/CLAIM-1977.md)**: Theorem 15 is a corner point for queries and memory,
  meeting the claim's `defeated_if` for that pair on classes with a
  finite scheme ([ARG-329](../arguments.d/ARG-329.md), Rejected). Defeat or narrowing is the
  owner's call; the lean is narrowing.
- **A4 §8's contrast** is A's: [LIT-4111](../literature.d/LIT-4111.md) does not cite [LIT-4007](../literature.d/LIT-4007.md).

Bearings left without a note: [QUESTION-105](../questions.d/QUESTION-105.md), [QUESTION-112](../questions.d/QUESTION-112.md), [CLAIM-761](../claims.d/CLAIM-761.md),
[CLAIM-571](../claims.d/CLAIM-571.md), [CLAIM-475](../claims.d/CLAIM-475.md) and [CLAIM-1157](../claims.d/CLAIM-1157.md), named in the registrations'
summaries. The readings add nothing to them beyond what the notes on
[CLAIM-1427](../claims.d/CLAIM-1427.md) and [QUESTION-611](../questions.d/QUESTION-611.md) say. Nothing remains of the plan.
