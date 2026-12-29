---
number: 110
status: Open
formerly:
- QUESTION-tmprdpkh
title: How should the cost of recovering a distinction from a representation be
  defined, relative to an encoding, a class of procedures and a success criterion?
short_label: "Recovery complexity?"
version: 2
history:
- version: 2
  date: '2026-10-21'
  note: note
tags:
- information-theory
- mathematics
date: '2026-10-15'
line: formal-apparatus
summary: >-
  A18's sixth candidate, "recovery complexity", filed as a question at A18's own
  suggestion rather than as a term. The exchange used the idea under five names
  and never fixed one.
---

<!-- pattern-ok-file: retired-citations THEORY-2659, THEORY-2661 — Proposed; filed by the lead's run of 2026-12-11 -->

# QUESTION-110: How should the cost of recovering a distinction from a representation be defined, relative to an encoding, a class of procedures and a success criterion?

## Why it is a question

A18: "We have discussed statistical distinguishability, information
retention, availability, reconstructibility, access cost, and action
feasibility. These shouldn't all be compressed into 'usable
information.'" Its schematic definition: C_ε(D | M) = inf over procedures
δ of the cost C(δ) such that P[δ(M) ≠ D] ≤ ε. It said what is missing:
"a distribution over tasks or inputs, a computational-cost model, and a
specification of the target variable."

[CLAIM-199](../claims.d/CLAIM-199.md)'s usable information fixes a rule class and asks what it can
extract. This asks for the cost of extraction as a quantity, so that
[CLAIM-304](../claims.d/CLAIM-304.md)'s infeasible case and [CLAIM-199](../claims.d/CLAIM-199.md)'s helpful garbling sit on one
scale.

An answer is a definition with those three parameters fixed, shown to
recover [CLAIM-199](../claims.d/CLAIM-199.md)'s rule-class case and [CLAIM-304](../claims.d/CLAIM-304.md)'s computational case as
special cases. Time-bounded Kolmogorov complexity and computational
learning theory are the nearest existing tools.

## Note of 2026-10-21: V-information fixes two of the three parameters

Xu, Zhao, Song, Stewart and Ermon 2020 ([LIT-1309](../literature.d/LIT-1309.md), [NOTE-1048](../notes.d/NOTE-1048.md)),
read in full on 2026-10-21. Their V-information fixes the class of
procedures (a predictive family V) and the success criterion (log loss),
and with V the one-coordinate rules it recovers [CLAIM-199](../claims.d/CLAIM-199.md)'s rule-class case
([THEORY-846](../theory.d/THEORY-846.md)). It has no cost of recovery: a procedure is in V or not.
[CLAIM-304](../claims.d/CLAIM-304.md)'s computational case would be V the efficient predictors, which
the paper names (its §3.3) and proves nothing about. Its PAC bound
([THEORY-840](../theory.d/THEORY-840.md)) makes the quantity estimable for a family of bounded
complexity, which is a cost of measuring it, not of recovering the
distinction. So it is one of the "nearest existing tools", not an answer.
The question stays Open.

## Note of 2026-12-09: the exchange "Paper Neighborhood Overview", A7 §5 and A8 §2

**A budget-vector form (A7 §5).** "Rather than define a single scalar
quantity immediately, define a **recovery resource region**": for a
distinction D, representation R, procedure family Π and tolerance ε, the
budgets b = (memory, time, queries, energy) for which some π in Π has cost
C(π) ⪯ b and Pr[π(R) ≠ D] ≤ ε. A says this "treats recoverability as an
upward-closed region of budgets when extra resources may be left unused,
rather than as a binary property", and states what it still lacks against
this question's answer condition: "it needs a precise distribution, cost
model, target variable and demonstrations of its claimed special cases."
It places [CLAIM-199](../claims.d/CLAIM-199.md), [CLAIM-304](../claims.d/CLAIM-304.md), [CLAIM-697](../claims.d/CLAIM-697.md), [CLAIM-571](../claims.d/CLAIM-571.md), [CLAIM-1157](../claims.d/CLAIM-1157.md) and
[CLAIM-1427](../claims.d/CLAIM-1427.md) in the region. The wording is A's (ChatGPT, at A7).

**The region is [CLAIM-585](../claims.d/CLAIM-585.md)'s kind of set** (the assistant's, Claude, in
this session; A did not cite it). [CLAIM-585](../claims.d/CLAIM-585.md) shows for transitions that the
sufficient budgets form an upward-closed set, the union of the up-sets of
the paths' peak vectors, with a Pareto frontier, which need not be convex. A7's
region is the same construction with procedures in place of paths: the
union over π of the up-sets of C(π). So [CLAIM-585](../claims.d/CLAIM-585.md)'s toy carries over word
for word: two recovery procedures costing (3, 1) and (1, 3) leave (2, 2)
outside the region though it has the same total, and no weighted total
describes the region. A18's scalar C_ε(D | M), an infimum of one cost,
is the region read through one weighting: an answer that is one number
must fix that weighting and say what it loses, or the answer is the
frontier. A also separates the peak memory to use a representation for a
query, M_use(R, q), from the memory to hold it and the least peak to build
it (A7 §6); the last two are [CLAIM-571](../claims.d/CLAIM-571.md)'s, and M_use is this question's
cost at a peak-memory coordinate.

**Inference dimension is relative to the questions (A8 §2).** A offers it
as "a concrete example of the kind of quantity Nucleation might need": "It
measures the redundancy available to a learner relative to its permitted
questions. Crucially, it is not an intrinsic property of the objects being
distinguished. It depends on the relations the learner can interrogate."
That makes the query family a parameter of recovery cost beside this
question's three (encoding, procedures, success criterion), or a part of
"a class of procedures". The paper that defines it, Kane, Lovett,
Moran and Zhang (FOCS 2017, "Active Classification with Comparison
Queries", arXiv 1704.03564), is not registered. The wording is A's (ChatGPT, at A8).

None of this meets the answer condition: no distribution, cost model or
target is fixed, and neither special case is recovered. [LEAD-466](../leads.d/LEAD-466.md) is
the work. The question stays Open.

## Note of 2026-12-11: Kane, Lovett, Moran and Zhang, read

Kane, Lovett, Moran and Zhang (FOCS 2017, [LIT-4126](../literature.d/LIT-4126.md)), now registered and
read in part ([THEORY-2659](../theory.d/THEORY-2659.md)), support the note of 2026-12-09 that
inference dimension is relative to the questions. The setting is "a
prescribed set of queries Q" (§2.2), and S ⟹ x holds when "answered
label queries of S and/or additional queries from Q(S) ... determine the
label of x" (§3). Change Q and the parameter changes: with labels alone
it is the star dimension; half-planes have it finite only with
comparisons. Their lower bound also needs a property of the family,
t-locality. Hopkins et al.'s lossless compression ([LIT-4007](../literature.d/LIT-4007.md)) and the
noise-tolerant learners of [LIT-4019](../literature.d/LIT-4019.md) ([THEORY-2661](../theory.d/THEORY-2661.md), "inference
dimension k with respect to comparison queries") take the same parameter.

So a recovery cost in the sense of this question depends on the query
family as well as on the encoding, procedures and success criterion.
Whether it is a fourth parameter or a part of "a class of procedures" is
[LEAD-466](../leads.d/LEAD-466.md)'s step 4; the reading says only that it cannot be left out. The
question stays Open.
