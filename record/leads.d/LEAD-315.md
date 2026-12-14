---
number: 315
status: Open
formerly:
- LEAD-tmpvevob
title: 'Build a dry-run retention diagnostic for luria: deterministic worklists from declared roots, reachability, cycles, revision chains, cross-tier dependencies, age and size, with an explanation of why each entry is kept'
version: 1
stage: idea
delegation: agent
urgency: medium
method:
- operationalization
- conceptual
tags:
- software-engineering
- databases
- design-rationale
date: '2026-11-26'
line:
- record-as-apparatus
- records-of-inquiry
presupposes:
- LEAD-289
advances:
- QUESTION-552
- CLAIM-1412
- CLAIM-1389
- CLAIM-1395
summary: >-
  A27 §13 (phases 1 and 2 of its incremental plan) and A29 §§17–19 of the
  exchange "Alignment consequences brainstorm" (ChatGPT, 2026-11-26): start
  "with graph analysis and non-destructive projections, not an automated
  semantic deletion system", as `luria gc --dry-run`, deterministic
  wherever possible, with language models used "only to generate
  candidates". "A collector should be able to say why it retained
  something, not merely why it recommended forgetting something." The
  command names are A's design proposals, not luria functionality. The
  wording is A's (ChatGPT, in the exchange of 2026-11-26); adopting it is
  the owner's call.
---
<!-- inactive-ok-file: CLAIM-1412 CLAIM-1389 CLAIM-1395 CLAIM-1448 CLAIM-1403 — Proposed; the claims and terms this would operationalize, filed 2026-11-26 -->

# LEAD-315: Build a dry-run retention diagnostic for luria: deterministic worklists from declared roots, reachability, cycles, revision chains, cross-tier dependencies, age and size, with an explanation of why each entry is kept

## What to build

A29 §19 separates analysis from transformation:

| Proposed command | Function |
|---|---|
| `luria gc roots` | Inspect and explain declared root sets |
| `luria gc trace` | Calculate maintenance reachability |
| `luria gc candidates` | Generate candidate dispositions |
| `luria gc explain CODE` | Explain what requires an entry to remain available |
| `luria gc cool CODE` | Change default availability without losing the object |
| `luria gc compact` | Propose consolidated representations |
| `luria gc verify` | Check declared preservation invariants |
| `luria gc restore CODE` | Recover an archived representation |

[LEAD-289](LEAD-289.md), filed from U17 to U19 of the same exchange, is the first
step: a tracing collector from luria's existing patterns and views, with a
worklist outside the closure of declared roots. This lead is the tool it
would grow into. The first version is the analysis half only, `roots`, `trace`,
`candidates` and `explain`, changing nothing (A27 §13's phase 1,
"Recommend candidates without modifying them").

## What it computes

All of it from the tree, without a model (A29 §17): reachability from
declared roots ([CLAIM-1412](../claims.d/CLAIM-1412.md)), strongly connected components (clusters
that cite only one another), revision chains, cross-tier dependencies
([CLAIM-1395](../claims.d/CLAIM-1395.md)), entry age and document size; and the retention
requirement each entry inherits from its uses ([CLAIM-1389](../claims.d/CLAIM-1389.md)), with
alternative support reported, not joined ([CLAIM-1448](../claims.d/CLAIM-1448.md)).

## Design choices A names

- **Explanation first.** `explain` says what keeps an entry: which roots
  reach it, through which relations, and what requirement each imposes.
- **Collect against a commit.** A29 §5: a cycle "could operate against a
  particular Git commit, produce a reviewable plan, and then revalidate its
  assumptions before that plan is merged", since a dependency added
  meanwhile can make a proposed cooling wrong.
- **Passes by scope.** A29 §5: opportunistic (entries touched by ordinary
  work), minor (recent additions), regional (one line), major (the whole
  record), compaction (consolidation).
- **Regions.** A29 §14: collect by a completed study or exchange, keeping
  its results, its evidence, its negative results, its open questions and
  its cross-region dependencies. The curation log already groups each
  exchange's filings, so the record has its regions.
- **Reversible operations first.** Tombstones, grace periods, snapshots,
  resurrection without a new identity and pins (A29 §12).
- **Borrow tools.** A29 §18 names NetworkX for graph analysis, git for
  snapshots, LLVM's pass design as a precedent for separately testable
  analysis and transformation passes, and libCacheSim for comparing cache
  policies on retrieval traces.

## What it would move

[QUESTION-552](../questions.d/QUESTION-552.md) needs a candidate list before it needs a policy; the
diagnostic is the cheapest way to see how many entries no root reaches.
Its own cost counts against it ([CLAIM-1403](../claims.d/CLAIM-1403.md)'s transition term).

## Note of 2026-12-13: Bacon, Cheng and Rajan (2004), read

Qualifies the regional and minor passes. "any algorithm that collects some
subset of objects independently is fundamentally making use of reference
counting" ([LIT-tmp94ci9](../literature.d/LIT-tmp94ci9.md), [NOTE-tmpc8jq2](../notes.d/NOTE-tmpc8jq2.md), §6.1): a pass over one region counts
references at the region's boundary, and a cluster of obsolete entries
spanning two regions is never found by regional passes, as the older-first
collector is incomplete because "cyclic garbage can permanently span
multiple macro-nodes" (§6.4). The design needs a periodic whole-record pass
(its "major" pass, then required rather than optional) or a train-like
rule that moves an entry referenced from another region into that region
(§6.3.2). The strongly connected components the diagnostic computes are the
right report for this.

## Note of 2026-12-13: Wilson (1992), read

Supports "collect against a commit", and names it. Reviewing a fixed commit
while filing goes on is snapshot-at-beginning: "the graph of reachable
objects is fixed at the moment garbage collection starts", which is "more
conservative": "no objects can be freed during collection" ([LIT-tmpel7o9](../literature.d/LIT-tmpel7o9.md),
[NOTE-tmp4uqhb](../notes.d/NOTE-tmp4uqhb.md), §3.4, pp. 22-23). "Revalidate its assumptions before that
plan is merged" is incremental update, which rechecks what was stored into
already-scanned objects (§3.5). Wilson's trade-off applies: snapshot is
simpler, update frees more.

## Note of 2026-12-13: Dijkstra, Lamport, Martin, Scholten and Steffens (1978), read

Supports and bounds "collect against a commit". A review of a fixed commit
is Dijkstra et al.'s coarse-grained case, the whole trace one atomic step
with respect to filings ([LIT-tmpq9pph](../literature.d/LIT-tmpq9pph.md), [NOTE-tmpha6tx](../notes.d/NOTE-tmpha6tx.md)). Revalidation before
merge is the cooperation they prove necessary once a plan meets a tree that
has moved on (§4, p. 970), and their bug, a reachable node "erroneously
appended to the free list" after shading was split from redirection (p.
972), is what follows when the check is separated from the change it
guards. Their correctness criteria, CC1 and CC2, are the form a `gc verify`
could check.

## Note of 2026-12-13: Kildall (1973), read

Supports the design ([LIT-tmpr8yno](../literature.d/LIT-tmpr8yno.md), [NOTE-tmpa3yrd](../notes.d/NOTE-tmpa3yrd.md)). Analysis kept apart
from transformation; a worklist that may run in any order and in
parallel (Corollary 1, p. 197); unreachability from declared entries as
the one outright candidate (§7, p. 201).

## Note of 2026-12-13: Weiser (1984), read

Supports ([LIT-tmpq1jm6](../literature.d/LIT-tmpq1jm6.md), [NOTE-tmp6egnq](../notes.d/NOTE-tmp6egnq.md)). A backward slice from an entry's
roots is what `explain` reports; worst-case assumptions for unknown code
(pp. 355-356) are the conservative default; and slicing 19 small
compilers "took approximately 36 hours of CPU time" (p. 356), the cost
this lead counts against itself.

## Note of 2026-12-13: Chaitin (1982), read

Supports and adds ([LIT-tmpf5bts](../literature.d/LIT-tmpf5bts.md), [NOTE-tmp7jf4l](../notes.d/NOTE-tmp7jf4l.md)). Iterate analysis and
transformation until stable, rebuilding after each change (§5); a cheap,
exactly safe pass before any judgement (removing low-degree nodes). Adds:
a `cool` ranking by recovery cost per conflict relieved, with entries
whose demotion "cannot help" excluded.

## Note of 2026-12-13: Pfenning and Platzer (2013), read

Supports and adds ([LIT-tmpqzqcl](../literature.d/LIT-tmpqzqcl.md), [NOTE-tmp2lth6](../notes.d/NOTE-tmp2lth6.md)). Analyses "may have to be
rerun after an optimization transformed the program" (L5 §7), which
supports collecting against a commit. Adds: a "needed" mode beside
`trace`, seeded from effects and propagated only through needed users.
