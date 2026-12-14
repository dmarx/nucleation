---
status: Proposed
title: 'Chaitin''s spill rule, by analogy, shows that the tier an entry is kept in is priced by what recovering it costs, but per unit of contention relieved, not by the entry''s own sum'
version: 1
form: analogy
grounds:
- THEORY-tmprh1iu
concludes:
- CLAIM-1403
tags:
- software-engineering
- information-retrieval
date: '2026-12-13'
line:
- records-of-inquiry
- record-as-apparatus
summary: >-
  Chaitin ([THEORY-tmprh1iu](../theory.d/THEORY-tmprh1iu.md)) demotes a value from registers to storage by
  its frequency-weighted cost of storing and reloading, lowered when it
  can be recomputed, which supports [CLAIM-1403](../claims.d/CLAIM-1403.md)'s pricing by recovery. But
  the rule divides by the number of conflicts the value has, so the price
  is relational, as [ARG-262](ARG-262.md) argues [CLAIM-1403](../claims.d/CLAIM-1403.md) must be where attention is
  not additive, and it adds two cases the claim's sum lacks: demotion that
  cannot help, and demotion at negative cost. The wording is the
  assistant's (Claude, in this session).
status_note: 'Proposed: an analogy across a capacity-limited allocator and a record''s attention; it narrows the claim it supports.'
---
<!-- inactive-ok-file: THEORY-tmprh1iu — Proposed; readings and arguments of the forgetting lead, cited with their standing -->

<!-- inactive-ok-file: CLAIM-1403 ARG-262 — Proposed; the claim concluded and the argument that narrows it the same way -->

# ARG-tmpx66c2: Chaitin's spill rule, by analogy, shows that the tier an entry is kept in is priced by what recovering it costs, but per unit of contention relieved, not by the entry's own sum

## The inference

[CLAIM-1403](../claims.d/CLAIM-1403.md) chooses an entry's tier by J_e(k), the sum of its
maintenance, retrieval noise, expected reactivation, expected loss and
transition costs, so that "what saves most reconstruction, not what is
used most often, earns easy reach". Chaitin ([LIT-tmpf5bts](../literature.d/LIT-tmpf5bts.md), §5, p. 100)
spills "that node, among those remaining, for which the cost of spilling
it divided by its current degree is as small as possible", the cost being
"the increase in execution time if it is spilled": definitions and uses
"weighted by its estimated execution frequency", less where "some
computations can be redone instead of spilling and reloading them".

## Critical questions

**In what respect are they alike, and is that the respect the conclusion
needs?** Both choose what leaves the fast tier while staying in force, by
what bringing it back would cost. Chaitin's cost is recurrence times
per-use reload cost, with reconstruction (recomputation) as a cheaper
alternative: [CLAIM-1403](../claims.d/CLAIM-1403.md)'s reactivation and transition terms, and its
"recurrence weighted by reconstruction cost".

**What relevant difference is there?** The register file is a hard
capacity; a record's hot tier is a soft one, priced by attention
(retrieval noise). And Chaitin's denominator, degree, counts the items a
value is live alongside: demoting a high-degree value relieves the most
contention. [CLAIM-1403](../claims.d/CLAIM-1403.md)'s J_e(k) has no such term; its body concedes the
fit fails unless noise is additive, and [ARG-262](ARG-262.md) restates the rule over
the working corpus. Chaitin's rule is a working, greedy version of that
corpus-level choice.

**What transfers, and what does not?** Transfers: pricing by recovery
cost, recomputation as an alternative to keeping, the rule that an item
whose demotion cannot relieve the constraint is never demoted (its cost
"to infinity", pp. 100-101), and demotion at negative cost when it
removes other work. Does not transfer: Chaitin's frequency weighting does
not separate the rare-but-costly from the frequent-but-cheap that the
claim's last clause protects, since one rare use and many cheap ones can
weigh alike; and the paper gives no evidence that cost/degree beats
alternatives.

## Verdict

Proposed: supports [CLAIM-1403](../claims.d/CLAIM-1403.md)'s pricing by recovery ([THEORY-tmprh1iu](../theory.d/THEORY-tmprh1iu.md)
bears on [CLAIM-1403](../claims.d/CLAIM-1403.md) by analogy, with no edge) and narrows its per-entry sum to a price
relative to the contention the entry adds.
