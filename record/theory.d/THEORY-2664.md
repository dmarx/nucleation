---
number: 2664
status: Proposed
formerly:
- THEORY-tmp0lsym
promote_when: >-
  A second survey or handbook of garbage collection that states, as this
  one does, that a collector reclaims only objects unreachable from the
  root set because no legal sequence of program actions can reach them,
  and that every collection strategy trades the space held by unreclaimed
  garbage against the work of detecting it; or that finds either wrong.
  The survey's other results (barrier families, generational figures) are
  not asked.
title: 'A garbage collector frees what no legal future action can reach, and every strategy trades space for detection work'
statement: >-
  Wilson presents garbage collection as reclaiming what is unreachable from
  a root set, which is safe because no legal sequence of program actions
  can reach such an object again, by a criterion more conservative than a
  compiler's liveness; every strategy postpones detection to do it less
  often and so holds garbage longer, a space-time trade-off whose real cost
  is locality; incremental collectors keep a tricolor invariant by read or
  write barriers and leave floating garbage for the next cycle; and
  generational collectors remember only old-to-new pointers, because
  new-to-old ones are the common direction
version: 1
warrant: interpretive
defeated_if: >-
  A collection strategy that reclaims garbage no later than it becomes
  unreachable while doing no more detection work than one that postpones
  it, so that the trade-off is not general; or a collector that safely
  reclaims objects a legal sequence of program actions could still reach.
tags:
- software-engineering
date: '2026-12-13'
source:
- LIT-4178
bears_on:
- QUESTION-552
summary: >-
  Wilson's survey (IWMM 1992, [NOTE-2570](../notes.d/NOTE-2570.md)), as an account of a
  collector's guarantee and of what collecting costs. Interpretive: a
  survey's synthesis, its figures cited from other studies. Read for
  [LEAD-501](../leads.d/LEAD-501.md): its premise that garbage cannot be reached again is what
  fails in a record ([CLAIM-1412](../claims.d/CLAIM-1412.md), [ARG-339](../arguments.d/ARG-339.md)), and its account of which
  pointers generational collectors remember qualifies [CLAIM-1395](../claims.d/CLAIM-1395.md)'s
  borrowing ([ARG-332](../arguments.d/ARG-332.md)).
---
<!-- pattern-ok-file: retired-citations ARG-332, ARG-339 — Proposed; readings and arguments of the forgetting lead, cited with their standing -->
<!-- pattern-ok-file: retired-citations CLAIM-1412, CLAIM-1395 — Proposed; the claims the reading bears on -->
<!-- pattern-ok-file: retired-citations CLAIM-1403 — not in force; entries this reading runs parallel to, moved here from their dated notes in the sweep of 2026-12-21 -->

# THEORY-2664: A garbage collector frees what no legal future action can reach, and every strategy trades space for detection work

## Source

Wilson (1992), [LIT-4178](../literature.d/LIT-4178.md), read in [NOTE-2570](../notes.d/NOTE-2570.md).

## The account

"Any object that is not reachable from the root set is garbage, i.e.,
useless, because there is no legal sequence of program actions that would
allow the program to reach that object" (§1.2, p. 3). The criterion is
"somewhat more conservative" than a compiler's, which may count a value
dead "at the point that it can never be used again" (§1.2, p. 2).

"All garbage collection strategies involve similar space-time
tradeoffs—garbage collections are postponed so that garbage detection work
is done less often, and that means that space is not reclaimed as quickly"
(§2.7, p. 16); the cost that matters is locality, since reclaimed space is
"likely to have been paged out" by the time it is reused.

Incremental collectors keep "the invariant that no black object hold a
pointer directly to a white object" (§3.1, p. 18) by a read barrier or a
write barrier, snapshot-at-beginning or incremental update, and leave
floating garbage that "is guaranteed to be collected at the next cycle"
(§3, p. 17). Generational collectors locate "all references from old to new
memory" (§4.2, p. 29) and not the reverse, because "there are typically
many more pointers from new to old than from old to new".

## What was actually shown

Nothing new is proved; the paper surveys and argues. The generational
figures (80 to 98 percent of new objects die young) are cited from other
studies. The trade-off is argued from the cost components of §2.6, not
derived.

## What this does not say

That reachability is the right notion of liveness for anything but a
running program with a complete root set; when the premise fails, as when
new roots can appear around unreachable objects, the guarantee does not
follow.

## Parallels

- [CLAIM-1403](../claims.d/CLAIM-1403.md): every collection strategy trades space for detection work, "garbage collections are postponed so that garbage detection work is done less often" (§2.7, p. 16); deferring review trades detection work against carrying cost, which for the claim is attention in contexts that do not need the entry.
- [CLAIM-1440](../claims.d/CLAIM-1440.md): Wilson puts the cost of unreclaimed garbage in locality rather than space, since by the time space is reclaimed "it's likely to have been paged out" (§2.7, p. 16); the record's counterpart is the owner's point that retired and idle content "still impacts retrieval cost and discoverability": what is kept crowds the working set.
