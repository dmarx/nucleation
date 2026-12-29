---
number: 2381
status: Proposed
formerly:
- THEORY-tmp20tll
promote_when: >-
  A reading of the work confirms that Topkis states that the optimal
  solutions of a problem on a lattice whose objective has increasing
  differences in the decision and a parameter form a sublattice whose
  greatest and least elements are nondecreasing in the parameter. Whether
  the account is right is not asserted.
title: 'Optimal solutions rise with a parameter that complements the decision'
short_label: "Topkis's theorem"
statement: >-
  Topkis proves that the optimal solutions of a submodular minimization on a
  lattice (equivalently, a supermodular maximization) form a sublattice, and
  that where the objective has increasing differences in the decision and a
  parameter, so that a higher parameter raises the return to a higher
  decision, the greatest and least optimal solutions are nondecreasing in
  the parameter, a monotone comparative statics that needs no
  differentiability, concavity or uniqueness of the optimum
version: 1
tags:
- mathematics
- operations-research
- economics
date: '2026-12-02'
source:
- LIT-3370
summary: >-
  Topkis, Minimizing a Submodular Function on a Lattice (1978). The account
  the record expects to draw from the work, attributed at the owner's
  direction of 2026-12-02 ("and yes, go ahead and write expected readings
  where they're still needed"). It is stated from the assistant's prior
  knowledge of the work. The work is unread, so the statement is unverified
  until read, and the record may build on it meanwhile: a claim resting on
  it carries its Proposed standing, and is a reason to read the work sooner
  (the owner, 2026-12-02). The wording is the assistant's (Claude, in this
  session); adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-940 — Deferred or Proposed; the unread source and the entries the expected account is read against -->

# THEORY-2381: Optimal solutions rise with a parameter that complements the decision

Donald M. Topkis, "Minimizing a Submodular Function on a Lattice",
Operations Research 26(2), 1978, [LIT-3370](../literature.d/LIT-3370.md).

## The account, as expected

Topkis studies the minimization of a submodular function over a lattice. He
shows that the set of minimizers is itself a sublattice, so that, where it
is nonempty and suitably compact, it has a greatest and a least element. He
then lets the problem depend on a parameter drawn from a partially ordered
set and shows that when the objective has the complementarity property in
the decision and the parameter (decreasing differences for the minimization,
increasing differences for the equivalent maximization) and the feasible
sets rise with the parameter, the greatest and least optimal solutions are
nondecreasing in it. The result, usually called Topkis's monotonicity
theorem, gives comparative statics from order alone: no derivative, no
concavity and no unique optimum is assumed.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

Two held claims use the theorem as a step of their proofs. [CLAIM-1203](../claims.d/CLAIM-1203.md) (a
longer deadline can favour shallower inquiry) shows its objective
supermodular in depth and deadline under log-concave readiness and concludes
by Topkis's theorem that the best depth never falls as the deadline
lengthens; its counterexample is where that hypothesis fails. [CLAIM-940](../claims.d/CLAIM-940.md)
(information-bottleneck refinability is closed under products) uses the
theorem to show that the split of the budget can be chosen nondecreasing.
Both rest on the account rather than being independently corroborated by it,
so the relation it merits is in their `grounds`, a change to held claims
that this filing leaves to the lead and the owner. The theorem is standard
mathematics, so the dependence adds little risk; what the expected reading
adds is the provenance the audit A79-A85 item 3.10 found missing.

[CLAIM-1598](../claims.d/CLAIM-1598.md) does not need it: its result is proved by induction on the
horizon and uses no lattice structure. The outline places the account at
Chapter 2 step 9.

## What it does not show

That the work states it, until the work is read; whatever rests on it is as
provisional as it is. The ordinal generalization, to quasi-supermodular
objectives with a single-crossing condition, is Milgrom and Shannon's
(1994), and the textbook statement is Topkis's book of 1998; a proof that
needs only those conditions does not need this paper. The paper's other
subject, algorithms for minimizing a submodular function, is not part of the
account.
