---
number: 2667
status: Proposed
formerly:
- THEORY-tmp89gzb
promote_when: >-
  A reading of Lieberman and Hewitt's CACM 1983 text (LIT-4177), or of
  a survey that describes their scheme from it, confirming the memo's
  design as the title states it: regions collected at a rate falling with
  their age, pointers from older to younger objects routed through entry
  tables so that condemning a region needs only younger memory scanned, and
  the age policy affecting the cost and timing of reclamation and not which
  objects are kept. Whether the lifetime premise holds is not asked.
title: 'A collector that condemns small regions less often as they age, routing the rare pointers from older to younger objects through entry tables, makes short-lived storage cheap without changing which objects are kept'
short_label: "Collect by memory age"
statement: >-
  Lieberman and Hewitt propose a real-time copying collector in which
  memory is divided into small regions tagged by generation, young regions
  are condemned often and old ones seldom on the stated but unmeasured
  hypothesis that young regions hold most garbage, and pointers forward in
  time, from older to younger objects, which only destructive stores
  create, are routed through per-region entry tables, so that condemning a
  young region needs only younger memory and its entry table scanned; the
  age policy changes the cost and timing of reclaiming unreachable objects,
  not which objects are kept, and the entry tables, like reference counts,
  keep cycles that cross generations until all younger regions are
  condemned together
version: 1
warrant: interpretive
defeated_if: >-
  The CACM 1983 text, or the authors' later account, showing that the
  scheme's age policy decides which reachable objects are kept (for
  instance, by discarding old objects unreached by a partial collection),
  or that entry tables record pointers from younger to older objects; a
  measurement of the lifetime premise does not bear on this account.
tags:
- software-engineering
date: '2026-12-13'
source:
- LIT-4175
bears_on:
- QUESTION-552
summary: >-
  Lieberman and Hewitt's design, read in their 1981 memo ([NOTE-2568](../notes.d/NOTE-2568.md)) as
  a stand-in for the CACM 1983 article ([LIT-4177](../literature.d/LIT-4177.md)). Interpretive: a
  proposal, argued and not measured; the memo calls its premise a
  "plausible assumption". Read for [LEAD-501](../leads.d/LEAD-501.md): it is the origin of
  [CLAIM-1361](../claims.d/CLAIM-1361.md)'s borrowing, and its entry tables qualify [CLAIM-1412](../claims.d/CLAIM-1412.md)
  ([ARG-333](../arguments.d/ARG-333.md)).
---
<!-- pattern-ok-file: retired-citations ARG-333 — Proposed; readings and arguments of the forgetting lead, cited with their standing -->
<!-- pattern-ok-file: retired-citations CLAIM-1361, CLAIM-1412 — Proposed; the claims the reading bears on -->

# THEORY-2667: A collector that condemns small regions less often as they age, routing the rare pointers from older to younger objects through entry tables, makes short-lived storage cheap without changing which objects are kept

## Source

Lieberman and Hewitt (1981), MIT A.I. Memo 569A, [LIT-4175](../literature.d/LIT-4175.md), read in
[NOTE-2568](../notes.d/NOTE-2568.md); the memo is an earlier version of their CACM 1983 paper,
[LIT-4177](../literature.d/LIT-4177.md).

## The account

Regions are condemned at a rate set by age: "Recently created regions will
contain high percentages of garbage, and will be garbage collected
frequently. Older regions will contain relatively permanent data, and will
be garbage collected very seldom" (§3, p. 6). Pointers mostly point back in
time, since "object creation operations like CONS can only create backward
pointers" (§4, p. 9), so "The idea is to allow objects to point backward any
number of generations, but keep track of forward pointers", through entry
tables; and "When an region R is condemned, only newer generations must be
scavenged" (§4, pp. 9-10). The policy is a matter of cost: choosing a
generation for an object "will have no effect upon the semantics of the
program, it will only affect the efficiency of garbage collection" (§10,
p. 19). The entry tables "are analogous to reference counts" and inherit
their "inability to deal with circular structures", met by condemning a
region together with all younger ones "from time to time" (§5, p. 12).

## What was actually shown

Nothing was measured. The premise is "the plausible assumption that the
proportion of garbage is higher in younger generations" (§8, p. 17), and
the paper lists the measurements that would decide it (§9, p. 18).

## What this does not say

It does not say that most objects die young; it assumes it. And it does
not say that age is evidence that an object may be discarded: age sets
how often a region is examined, and only unreachability frees an object.
