---
number: 2506
status: Proposed
formerly:
- THEORY-tmpcgnra
promote_when: >-
  A reading of the work confirms that Gonçalves and Warnick show that a
  perfectly identified transfer function does not in general fix a
  network's dynamical structure, and give necessary and sufficient
  conditions, in terms of prior structural knowledge, for
  reconstruction. Whether the account is right is not asserted.
title: 'A network''s transfer function does not fix its internal structure without prior structural knowledge'
statement: >-
  Gonçalves and Warnick find that the input-output transfer function of
  a linear time-invariant network, even known exactly, does not in
  general determine its dynamical structure function, the causal network
  among its measured states, and give necessary and sufficient
  conditions on prior knowledge of the structure under which it does,
  met for example when each measured state is driven by an input of its
  own that acts on nothing else
version: 1
tags:
- control-theory
- causality
- mathematics
date: '2026-12-05'
source:
- LIT-3574
bears_on:
- QUESTION-086
summary: >-
  Gonçalves and Warnick, Necessary and sufficient conditions for
  dynamical structure reconstruction of LTI networks (2008). The account
  the record expects to draw from the work, attributed at the owner's
  direction of 2026-12-04 ("file anticipated readings from here forward.
  register the LITs deferred."). It is stated from the assistant's prior
  knowledge of the work. The work is unread, so the statement is
  unverified until read, and the record may build on it meanwhile: a
  claim resting on it carries its Proposed standing, and is a reason to
  read the work sooner (the owner, 2026-12-02). The wording is the
  assistant's (Claude, in this session); adopting it is the owner's
  call.
---
<!-- inactive-ok-file: LIT-3574 — Deferred or Proposed; the unread source and the entries the expected account is read against -->

# THEORY-2506: A network's transfer function does not fix its internal structure without prior structural knowledge

Gonçalves and Warnick (2008), IEEE Transactions on Automatic Control 53(7), 1670-1674, [LIT-3574](../literature.d/LIT-3574.md).

## The account, as expected

The dynamical structure function of a linear network describes how each
measured state causally drives the others and how inputs enter, and is
richer than the transfer function from inputs to outputs. Many dynamical
structures share one transfer function, so identifying the system's
behaviour perfectly from data leaves its internal causal network
undetermined. The paper states exactly how much must be known in advance for
the structure to be recoverable: a count of known entries per column of the
structure, which is met in particular when every measured state has a
dedicated input that perturbs it alone. Without such knowledge, or such
targeted inputs, reconstruction is impossible in principle, not merely hard.
This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

It gives independent support to [CLAIM-414](../claims.d/CLAIM-414.md): two networks that agree in every
input-output trajectory can differ in internal structure, and the difference
is exposed only by specified interventions, inputs aimed at single nodes,
not by passive observation of the matched behaviour.

It bears on [QUESTION-086](../questions.d/QUESTION-086.md), whose paired systems match in behaviour: it is a
theorem of that form for linear networks, saying which interventions
suffice. It is the work [LEAD-398](../leads.d/LEAD-398.md) sets against [CLAIM-522](../claims.d/CLAIM-522.md), whose state
interventions cannot locate maintenance while interventions on production
mechanisms can; whether node-targeted inputs correspond to interventions on
mechanisms is the lead's question.

The lead removed this reading's `corroborates` edge to [CLAIM-414](../claims.d/CLAIM-414.md) on 2026-12-05: a non-identifiability result for linear networks parallels [CLAIM-414](../claims.d/CLAIM-414.md)'s matched trajectories, but concerns wiring, not which process maintains a constraint, so it is an analogy, and under the read-and-file skill an analogy gets a note and no edge (as [CLAIM-522](../claims.d/CLAIM-522.md)'s dated note of 2026-12-05 says of the same result).

## What it does not show

That the work states it, until the work is read; whatever rests on it is as
provisional as it is.

The result is for linear time-invariant systems and a particular notion of
structure among measured states; carrying it to nonlinear systems, or to
constraints that turn over, is not done in the paper.
