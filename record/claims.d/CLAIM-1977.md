---
number: 1977
status: Proposed
formerly:
- CLAIM-tmp56iur
title: 'Resource-bounded learning trades queries, memory, computation, query language and adaptive rounds against one another, so its object is the frontier of what is jointly achievable'
short_label: "Learning's Pareto front"
statement: >-
  The theory of learning under resource bounds, from enriched-query and
  bounded-memory active learning to streaming bandits, active clustering,
  language generation in the limit and lifelong memory, is one area of
  resource-constrained acquisition and preservation of knowledge whose
  branches each bound a different resource: oracle interactions, persistent
  memory, computation, the complexity of the permitted query language, and
  adaptive rounds or passes; so a learning problem is better characterized
  by the achievable Pareto frontier over that resource vector than by a
  bound on each resource taken separately
version: 1
status_note: >-
  The unification rests on A's map of eight branches drawn from a partial,
  two-hop citation traversal, and A computes no frontier for any problem;
  whether the five resources trade off at all in a given problem, rather
  than each binding alone, is not shown.
role: thesis
warrant: interpretive
defeated_if: >-
  A learning problem from these branches in which the resources do not
  trade: each bound is attained independently of the others, so the
  frontier is a single corner point and separate analysis loses nothing;
  or branches whose results are not bounds on any of the five resources,
  so the vector does not span the area.
tags:
- learning-theory
- operations-research
date: '2026-12-09'
line:
- learning-and-inquiry
- realizability
summary: >-
  A4 §9, "A unifying perspective across the citation network", in the
  exchange "Paper Neighborhood Overview" (ChatGPT, 2026-12-09), after
  following the forward citations of Hopkins, Kane, Lovett and Moshkovitz
  (COLT 2021) at the owner's U2. A disclaims it: "This is my proposed
  synthesis of the literature, not an established general theorem." The
  record holds the general form inside [CLAIM-1197](CLAIM-1197.md) (several resources with no
  declared exchange leave a Pareto frontier), and [CLAIM-1157](CLAIM-1157.md) and [CLAIM-560](CLAIM-560.md)
  say why the frontier need not collapse. The wording is A's (ChatGPT, at A4
  of the exchange "Paper Neighborhood Overview").
---
<!-- pattern-ok-file: retired-citations CLAIM-1197 — Proposed; cited for the general form this claim specializes -->
<!-- pattern-ok-file: retired-citations THEORY-2660, ARG-329 — Proposed or Rejected; filed by the lead's run of 2026-12-11 -->

# CLAIM-1977: Resource-bounded learning trades queries, memory, computation, query language and adaptive rounds against one another, so its object is the frontier of what is jointly achievable

## The claim

A4 §9: "After expanding the neighborhood, I would characterize the larger
research area as **resource-constrained acquisition and preservation of
knowledge**. The different branches can be understood as optimizing
different resources." Its table pairs each branch with a resource and a
guarantee: enriched-query learning, "Expert interactions"; lossless
compression, "Stored observations"; streaming bandits, "Memory and
exploration"; active clustering, "Pairwise oracle interactions"; language
generation, "Historical examples"; lifelong learning, "Stored facts";
query-language design, "Expressiveness of questions"; agnostic active
learning, "Labels".

"One possible mathematical framework would consider a resource vector"
R(A) = (Q(A), M(A), T(A), C(A), B(A)): "number of oracle interactions",
"persistent memory", "computational cost", "complexity of the permitted
query language", "number of adaptive rounds or passes". "Rather than
analyzing these resources separately, one could seek the achievable Pareto
frontier for a particular learning problem."

The paper A read is one point of evidence for a trade: logarithmic oracle
interactions with constant memory, while "Unlabeled sample consumption and
runtime still scale roughly with inverse error" (A2 §3), and A4 §4's
streaming-bandit bound, whose regret exponent falls with the number of
passes B, is another.

## How it sits in the record

- [CLAIM-1197](CLAIM-1197.md) requires, for a scalar optimal learning policy, "one valuation
  over outcomes ... with resource costs on its scale", and its body says
  that "where they are several resources with no declared exchange, a
  Pareto frontier is the most there is". This claim is that case for
  learning theory, with the resources named.
- [CLAIM-1157](CLAIM-1157.md) holds that boundedness does not make two activities compete:
  "a common budget, a common bottleneck or a sequential dependence supplies
  the coupling". The frontier is non-trivial only where such a coupling
  joins the resources; A asserts the trade-offs and does not show the
  coupling for any pair.
- [CLAIM-560](CLAIM-560.md) shows two budget-indexed filtrations of one architecture that
  "both grow with the budget and neither determines the other". It is the
  record's instance of the independence a frontier needs: a scalar budget
  would collapse what it keeps apart.

## What it does not say

Not that any frontier is known. A's survey bounds each resource in its own
branch; it gives no problem for which two of the five are traded on one
curve, and A4 itself calls its traversal "a selected two-hop traversal, not
a complete bibliometric crawl".

## Note of 2026-12-11: Hopkins, Kane, Lovett and Moshkovitz, read

The body cites Theorem 15 of Hopkins, Kane, Lovett and Moshkovitz (COLT
2021, [LIT-4007](../literature.d/LIT-4007.md)) as "one point of evidence for a trade". Read
([NOTE-2561](../notes.d/NOTE-2561.md), [THEORY-2660](../theory.d/THEORY-2660.md)), it is not: its query bound,
O(b(6k) log(1/(εδ))), is the same as Theorem 14's with no memory bound,
and is information-theoretically optimal; bounded memory costs only the
time to compress. Samples and time scale with 1/ε in both theorems, and
the paper proves no lower bound on either. So for queries and memory,
on classes with a finite lossless compression scheme, the bounds are
"attained independently of the others" and the frontier is "a single
corner point", the case this claim's `defeated_if` names. For samples
and time the paper says nothing either way, and for classes with finite
inference dimension and no known scheme, bounded memory is open
(Appendix C.1). [ARG-329](../arguments.d/ARG-329.md) files the rejected inference.

Whether one corner-point problem defeats the claim, a thesis about the
area, or narrows it to the problems where a coupling is shown, is the
owner's call. The assistant's lean: narrow, since the claim's own
`status_note` already says that whether the resources trade "in a given
problem" is not shown, and this is a problem in which two of them do
not. Status unchanged.
