---
status: Proposed
title: 'Lieberman and Hewitt''s entry tables, by analogy, show that tracing from roots frees self-citing clusters across tiers only when a review traces every tier at once'
statement: >-
  A generational collector that condemns one region at a time treats the
  pointers into it from older regions, kept in entry tables, as roots, and
  so counts references at the boundary and keeps a cycle that crosses
  generations until all younger regions are condemned together; a record
  reviewed tier by tier, with references from other tiers taken as roots,
  is alike in that respect, so tracing from roots frees a self-citing
  cluster of obsolete entries that spans tiers only in a review that traces
  every tier at once. This supports CLAIM-1412's case against counting and
  narrows it to whole-record traces
version: 1
form: analogy
grounds:
- THEORY-tmp89gzb
concludes:
- CLAIM-1412
tags:
- software-engineering
- databases
date: '2026-12-13'
line:
- records-of-inquiry
- record-as-apparatus
summary: >-
  A qualification of [CLAIM-1412](../claims.d/CLAIM-1412.md) from Lieberman and Hewitt ([NOTE-tmp388wa](../notes.d/NOTE-tmp388wa.md)):
  tracing escapes counting's blindness to self-supporting clusters only
  when it is whole; a partial, tier-by-tier review counts at its edges.
  The general form is Bacon, Cheng and Rajan's ([THEORY-tmpdwqgx](../theory.d/THEORY-tmpdwqgx.md),
  [ARG-tmpu0zl4](ARG-tmpu0zl4.md)); this is its first statement, at the origin of
  generational collection. The claim's own standing lives on [CLAIM-1412](../claims.d/CLAIM-1412.md).
  The wording is the assistant's (Claude, in this session); adopting it is
  the owner's call.
---
<!-- inactive-ok-file: THEORY-tmp89gzb — Proposed; readings and arguments of the forgetting lead (LEAD-tmp7hpp8), cited with their standing -->
<!-- inactive-ok-file: CLAIM-1412 CLAIM-1395 THEORY-tmpdwqgx ARG-tmpu0zl4 TERM-186 — Proposed; the claim this argument concludes, and entries it cites -->

# ARG-tmpr4cl2: Lieberman and Hewitt's entry tables, by analogy, show that tracing from roots frees self-citing clusters across tiers only when a review traces every tier at once

## The inference

[CLAIM-1412](../claims.d/CLAIM-1412.md) sets tracing from roots against counting references: "An entire
cluster of obsolete claims might cite one another extensively. Reference
counting would regard all of them as highly connected. Root-based tracing
would recognize that none contributes". Lieberman and Hewitt
([THEORY-tmp89gzb](../theory.d/THEORY-tmp89gzb.md)) show where a tracer that works one part at a time loses
this: their entry tables "are analogous to reference counts in keeping
track of references to a region", and so "would inherit the same inability
to deal with circular structures"; the remedy is "to synchronize the
condemnation operations, to assure that condemning a region implies
condemning all regions younger than the condemned region", done "only from
time to time" (§5, p. 12).

## Critical questions

- **In what respect are they alike, and is that the respect the
  conclusion needs?** Both examine one part (a region; a tier, [TERM-186](../terms.d/TERM-186.md))
  while treating references from outside it as roots. A cluster whose
  members cite each other across the boundary is then kept by the outside
  references alone. That is the respect the conclusion needs.
- **What relevant difference is there?** A record's tiers are of
  availability, not of age, and [CLAIM-1412](../claims.d/CLAIM-1412.md)'s roots are declared
  activities, not the whole of what refers. A review of one tier that took
  every citing entry in other tiers as a root would be the collector's
  case; one that traced only from declared roots across all tiers would
  not, but it is then the whole-record trace.
- **What transfers, and what does not?** Transfers: a partial review that
  takes cross-boundary references as roots keeps cross-boundary clusters,
  and only an occasional whole trace frees them. This bears on [CLAIM-1395](../claims.d/CLAIM-1395.md)'s
  cross-tier index, which would act as such roots. Does not transfer: the
  collectors' assumption that cross-generation cycles are few ("Because of
  locality of reference, we expect the number of such cross-generation
  circular structures to be small", §5, p. 12), which a record, whose
  entries cite across tiers as a matter of course, need not meet.
