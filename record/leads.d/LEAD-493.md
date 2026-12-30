---
number: 493
status: Open
formerly:
- LEAD-tmpxk5lg
title: 'Read Raz, Gonen, Lovett and Moshkovitz, Sharan, Sidford and Valiant, Marsden et al., Peng and Rubinstein, and Li et al. on memory lower bounds and trade-offs, for whether learning''s resources trade along a frontier or each bind alone'
short_label: "Read memory lower bounds"
stage: specified
delegation: agent
method:
- reading
urgency: medium
priority: 25
tags:
- learning-theory
- mathematics
- operations-research
date: '2026-12-09'
line:
- learning-and-inquiry
- realizability
advances:
- CLAIM-1977
- CLAIM-571
- QUESTION-105
- CLAIM-1157
summary: >-
  The memory-lower-bound and memory-trade-off works named in A2, A4 and
  A10 of the exchange "Paper Neighborhood Overview" (ChatGPT, 2026-12-09):
  Raz (2016, [LIT-4119](../literature.d/LIT-4119.md)), the parity bound A8 §3 leans on; Gonen, Lovett and
  Moshkovitz (2020, [LIT-4034](../literature.d/LIT-4034.md)); Sharan, Sidford and Valiant (2019,
  [LIT-4097](../literature.d/LIT-4097.md)); Marsden et al. (2022, [LIT-3973](../literature.d/LIT-3973.md)); Peng and Rubinstein (2023,
  [LIT-4112](../literature.d/LIT-4112.md)); and Li et al. on streaming bandits (2023, [LIT-4128](../literature.d/LIT-4128.md)). All are
  registered Deferred and unread. [CLAIM-1977](../claims.d/CLAIM-1977.md), filed from the exchange,
  asserts that learning's resources trade along a frontier while its
  status_note says no frontier is computed and no trade shown, and the
  owner's choices ask whether to keep or retire it. These works are where
  trades are proved, so the reading informs that choice. Ranked third.
  The plan is the assistant's (Claude, in this session).
---

<!-- pattern-ok-file: retired-citations CLAIM-1977 — Proposed; the claim the reading tests -->

# LEAD-493: Read Raz, Gonen, Lovett and Moshkovitz, Sharan, Sidford and Valiant, Marsden et al., Peng and Rubinstein, and Li et al. on memory lower bounds and trade-offs, for whether learning's resources trade along a frontier or each bind alone

## The plan

For each work, state the resources it bounds (memory, samples or
queries, time, passes or rounds), whether its result is a trade (one
bound attained only at another's expense), a threshold (below some memory
no number of samples suffices) or a single bound, and under which class
and error. Read in this order.

1. Raz (FOCS 2016; JACM 66(1)), [LIT-4119](../literature.d/LIT-4119.md). Copy: arXiv 1602.05161. The
   parity bound: memory below quadratic forces exponentially many
   samples. Say whether A8 §3, which leans on "parity learning", uses it
   correctly.
2. Gonen, Lovett and Moshkovitz (NeurIPS 2020), [LIT-4034](../literature.d/LIT-4034.md). Copy: NeurIPS
   proceedings and arXiv 2002.03123. Look for the combinatorial dimension
   proposed for bounded-memory learnability and whether it is a property
   of the class alone or of the class with a query family.
3. Sharan, Sidford and Valiant (STOC 2019), [LIT-4097](../literature.d/LIT-4097.md). Copy: ACM (bronze)
   and arXiv 1904.08544. A memory–sample trade-off in regression.
4. Marsden, Sharan, Sidford and Valiant (JACM 2024), [LIT-3973](../literature.d/LIT-3973.md). Copy: JACM
   (CC BY) and arXiv 2203.15260. Memory against oracle queries in convex
   optimization.
5. Peng and Rubinstein (FOCS 2023), [LIT-4112](../literature.d/LIT-4112.md). Copy: arXiv 2303.01673, CC
   BY. Memory against regret in online learning with experts.
6. Li, Zhang, Wang and Li (2023), [LIT-4128](../literature.d/LIT-4128.md). Copy: arXiv 2306.07903. A4
   gives the regret bound Ω((TB)^α K^(1−α)), α = 2^B/(2^(B+1)−1), over B
   passes with constant arm memory; check it, since [CLAIM-1977](../claims.d/CLAIM-1977.md) cites it as
   a second point of evidence.

File a NOTE and a THEORY for each work read.

## Outcomes

- [CLAIM-1977](../claims.d/CLAIM-1977.md): works that prove a curve of attainable (memory, samples) or
  (memory, regret) pairs support it, and give the record its first
  computed frontiers; the dated note says for which problems. Works whose
  bounds are thresholds alone (memory below a level makes learning
  infeasible at any sample size, and above it costs nothing) are the
  corner point its `defeated_if` names, for those problems. Both kinds
  together would narrow the claim to the problems that trade, which is
  what the owner's choice on it needs.
- [CLAIM-1157](../claims.d/CLAIM-1157.md) says boundedness alone does not make two activities compete;
  a common budget, bottleneck or sequential dependence does. For each
  trade, say which coupling the proof uses. A trade with none of the three
  would be [CLAIM-1157](../claims.d/CLAIM-1157.md)'s defeater.
- [CLAIM-571](../claims.d/CLAIM-571.md) holds that reaching a target can cost more than holding it.
  A lower bound on the memory needed while learning that exceeds the
  memory to store the learned hypothesis (Raz's quadratic memory against
  a linear-size parity vector) would be a learning-theory instance of it,
  to be filed as a CASE that illustrates it.
- [QUESTION-105](../questions.d/QUESTION-105.md): a memory lower bound for a stated class is the least
  retention for the family "keep learning"; the dated note says which.
