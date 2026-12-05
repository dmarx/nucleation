---
status: Proposed
promote_when: >-
  A reading of the work confirms that Wolpert and Macready state that
  averaged uniformly over all objective functions on a finite search
  space, any two non-revisiting black-box optimization algorithms have
  the same distribution of performance. Whether the account is right is
  not asserted.
title: 'Averaged over all objective functions, every black-box optimization algorithm performs equally well'
statement: >-
  Wolpert and Macready prove that, on a finite search space and averaged
  uniformly over all objective functions on it, any two black-box
  optimization algorithms that do not revisit points have the same
  distribution of performance after any number of evaluations, so an
  algorithm's advantage on one class of problems is paid for by a
  disadvantage on the rest.
version: 1
tags:
- learning-theory
- operations-research
date: '2026-12-05'
source:
- LIT-tmpzv9pz
summary: >-
  Wolpert and Macready, No free lunch theorems for optimization (1997).
  The account the record expects to draw from the work, attributed at
  the owner's direction of 2026-12-04 ("file anticipated readings from
  here forward. register the LITs deferred."). It is stated from the
  assistant's prior knowledge of the work. The work is unread, so the
  statement is unverified until read, and the record may build on it
  meanwhile: a claim resting on it carries its Proposed standing, and is
  a reason to read the work sooner (the owner, 2026-12-02). The wording
  is the assistant's (Claude, in this session); adopting it is the
  owner's call.
---
<!-- inactive-ok-file: LIT-tmpzv9pz CLAIM-1611 — Deferred or Proposed; the unread source and the entries the expected account is read against -->

# THEORY-tmpbsn9b: Averaged over all objective functions, every black-box optimization algorithm performs equally well

Wolpert and Macready (1997), IEEE Transactions on Evolutionary Computation 1(1), 67-82.

## The account, as expected

Wolpert and Macready prove that, on a finite search space and averaged
uniformly over all objective functions on it, any two black-box
optimization algorithms that do not revisit points have the same
distribution of performance after any number of evaluations, so an
algorithm's advantage on one class of problems is paid for by a
disadvantage on the rest.

This is the account the record expects to find. It is not quoted from
the work, which is unread.

## Bearing on the record

[CLAIM-tmpoyiik](../claims.d/CLAIM-tmpoyiik.md) rests on it: its second half, that no procedure for
developing organizations is universally optimal, is this theorem's form
for search, and the claim already grounds the work ([LIT-tmpzv9pz](../literature.d/LIT-tmpzv9pz.md)); this
THEORY belongs in its grounds. Through that claim it is what
[ARG-tmpxvsir](../arguments.d/ARG-tmpxvsir.md) uses to narrow [CLAIM-tmpvx5yr](../claims.d/CLAIM-tmpvx5yr.md) to a generality of capacity
rather than of optimal procedure. It is the limit the exchange (A8) sets
on [CLAIM-1611](../claims.d/CLAIM-1611.md) as extended to adaptive optimization.

## What it does not show

That the work states it, until the work is read; whatever rests on it is
as provisional as it is. The theorem averages uniformly over all
objective functions, most of which have no structure; on the structured
families real problems come from, algorithms do differ, so it limits
claims of universal superiority without ruling out effective adaptive
optimization. A well-known criticism is that the uniform average is
unrealistic, and later work restates the result for classes of functions
closed under permutation.
