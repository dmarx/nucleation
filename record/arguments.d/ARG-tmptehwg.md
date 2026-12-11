---
status: Rejected
title: 'The bounded-memory theorem of Hopkins and colleagues, read as a point on a frontier, shows that queries, memory and samples trade against one another in active learning'
version: 1
form: formal-application
grounds:
- THEORY-tmpuj54i
concludes:
- CLAIM-1977
tags:
- learning-theory
date: '2026-12-11'
line:
- learning-and-inquiry
- realizability
summary: >-
  [CLAIM-1977](../claims.d/CLAIM-1977.md) cites Theorem 15 of Hopkins, Kane, Lovett and Moshkovitz
  ([LIT-4007](../literature.d/LIT-4007.md)) as "one point of evidence for a trade": logarithmic queries
  with constant memory while samples and runtime scale with 1/ε. Read,
  the theorem is a corner point for queries and memory: its query bound
  is Theorem 14's, the bound without any memory limit, and is optimal;
  the memory bound costs only compression time. The paper proves no
  lower bound on samples or time, so it shows no trade there either.
  Rejected as an inference. [CLAIM-1977](../claims.d/CLAIM-1977.md), Proposed, holds the conclusion;
  this reading meets its defeated_if for the pair queries and memory on
  classes with a finite lossless compression scheme, which tells against
  it. The wording is the assistant's (Claude, in this session); adopting
  it is the owner's call.
---

<!-- inactive-ok-file: THEORY-tmpuj54i CLAIM-1977 — Proposed; the reading filed by the lead's run of 2026-12-11 and the claim it was cited for -->

# ARG-tmptehwg: The bounded-memory theorem of Hopkins and colleagues, read as a point on a frontier, shows that queries, memory and samples trade against one another in active learning

## The inference

[CLAIM-1977](../claims.d/CLAIM-1977.md)'s body: "The paper A read is one point of evidence for a
trade: logarithmic oracle interactions with constant memory, while
'Unlabeled sample consumption and runtime still scale roughly with
inverse error' (A2 §3)". The step is from three bounds attained together
to a frontier on which lowering one resource raises another.

## Critical questions

**Does the mapping premise hold?** A trade needs, for this problem, a
bound on one resource that is attained only at the cost of another. In
the paper ([THEORY-tmpuj54i](../theory.d/THEORY-tmpuj54i.md), from [LIT-4007](../literature.d/LIT-4007.md), Appendix A):

- Queries do not rise when memory is bounded. Theorem 14, with a perfect
  compression scheme and no memory bound, gives O(b(6k) log(1/(εδ)))
  queries; Theorem 15, with constant memory O(B(7k)), gives the same.
  Without compression the strategy "would require O(B(6k) log(1/(εδ)))
  memory"; compression removes that growth at no query cost.
- The query bound is already optimal: Ω(log(1/ε)) for any class with
  poly(1/ε) Ω(ε)-separated concepts (§3.1). Neither resource can be
  lowered further at the other's expense.
- Time changes by the compression time TC(7k) and falls in the inference
  term, TIR(k) in place of TIR(60k log(1/(εδ))).
- Samples are Algorithm 1's cap, of order 1/ε up to logarithmic factors,
  in both theorems. The paper proves no lower bound on samples or time,
  so that they "scale with inverse error" is a fact about the algorithm,
  not a trade it shows.

So the three bounds are attained together and the two that are shown
optimal, queries and memory, are each at their floor: a corner point,
not a curve.

**Are the model's assumptions met?** Only for classes with a finite
lossless scheme. For a class with finite inference dimension and no
known scheme (halfspaces with bounded bit complexity or margin, Appendix
C.1), bounded memory is open, and a trade there is neither shown nor
excluded.

## Verdict

Rejected: the theorem is not evidence of a trade between queries and
memory. It meets [CLAIM-1977](../claims.d/CLAIM-1977.md)'s `defeated_if` ("each bound is attained
independently of the others, so the frontier is a single corner point")
for queries and memory on classes with a finite scheme; for samples and
time it says nothing either way. Whether that defeats [CLAIM-1977](../claims.d/CLAIM-1977.md), a
thesis about the area, or narrows it to problems without such a scheme
is the owner's call; the dated note on [CLAIM-1977](../claims.d/CLAIM-1977.md) says so.
