---
status: Open
title: 'Read Hopkins, Kane, Lovett and Moshkovitz on bounded-memory active learning, with Kane et al. on inference dimension and Bhattacharjee and Mahajan, for what a memory that keeps its inferences must keep besides to stay revisable'
stage: specified
delegation: agent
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
  (COLT 2021), LIT-4007, with its author's exposition (LIT-4093), its
  closest predecessor (Kane, Lovett, Moran and Zhang, FOCS 2017, LIT-4126),
  its noise-tolerant companion (LIT-4019) and the memory model A4 §8 sets
  against it (Bhattacharjee and Mahajan, ALT 2022, LIT-4111). All are
  registered Deferred and unread. The curation entry's owner's choices name
  Hopkins et al. as the first candidate; QUESTION-611 is built on A2's
  account of the paper, and its assumptions, so the reading would confirm
  or shift the question the exchange filed. Ranked first for both reasons.
  The plan is the assistant's (Claude, in this session).
---

<!-- inactive-ok-file: CLAIM-1977 CLAIM-1978 — Proposed; filed from the same exchange and named as what the reading checks -->

# LEAD-tmp1d2jf: Read Hopkins, Kane, Lovett and Moshkovitz on bounded-memory active learning, with Kane et al. on inference dimension and Bhattacharjee and Mahajan, for what a memory that keeps its inferences must keep besides to stay revisable

## The plan

Read in this order.

1. Hopkins, "How to Actively Learn in Bounded Memory" (2021 blog post),
   LIT-4093, for orientation only. Copy: the post itself is open on
   ucsdml.github.io; OpenAlex does not index it. Say nothing on the record
   from it that the paper does not also say.
2. Hopkins, Kane, Lovett and Moshkovitz (COLT 2021), LIT-4007. Copy: PMLR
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
3. Kane, Lovett, Moran and Zhang (FOCS 2017), LIT-4126. Copy: arXiv
   1704.03564. Look for the definition of inference dimension and whether
   it is relative to the query family (label queries alone against label
   and comparison queries). LEAD-466's step 4 needs exactly this.
4. Hopkins, Kane, Lovett and Mahajan (COLT 2020), LIT-4019. Copy: PMLR
   v125 and arXiv 2001.05497. Look for what reliability means under
   Massart and Tsybakov noise, and whether the learner keeps anything that
   would let a wrong answer be withdrawn rather than outvoted.
5. Bhattacharjee and Mahajan (ALT 2022), LIT-4111. Copy: PMLR v167 and
   arXiv 2201.03806. Look for the memory model (which facts are kept, which
   questions arrive, against which experts regret is measured) and whether
   a kept fact can be retracted. A4 could not confirm that it cites
   Hopkins et al.; say whether it does.

File a NOTE and a THEORY for each work read (read-and-file), with the
dated notes the outcomes below call for.

## Outcomes

- QUESTION-611's gap is that the paper's criterion holds what is inferred
  fixed because nothing is ever withdrawn. If the paper assumes
  realizability and a correct oracle as A2 says, the gap stands and the
  question is unchanged. If LIT-4019 or the paper keeps something that
  lets a conclusion be withdrawn in bounded memory, the question narrows to
  that case, and the note on QUESTION-611 says which part is answered.
- CLAIM-1427: lossless compression should be a condensation safe for
  insertions under label queries, the insertion-only end of CLAIM-1978. A
  definition that keeps the inference region for every insertion sequence
  supports that reading; one that keeps it only for the observed stream
  qualifies it, since CLAIM-1427 quantifies over all sequences. Either way
  the dated note on CLAIM-1427 says which.
- QUESTION-110: an inference dimension defined relative to the query
  family supports the dated note of 2026-12-09 (inference dimension as
  query-relative) and gives LEAD-466 its fourth parameter; one defined
  for a fixed family qualifies that note.
- CLAIM-1977 cites Theorem 15 as one point of evidence for a trade. Bounds
  on queries, memory and samples that are each attained only at the
  others' expense support it; bounds that are independent of one another
  are the corner point its `defeated_if` names, for this problem.
- LIT-4111 against LIT-4007 settles whether A4 §8's contrast (deductive
  redundancy against anticipated usefulness) is the two papers' or A's.
