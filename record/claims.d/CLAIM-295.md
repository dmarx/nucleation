---
number: 295
status: Active
status_note: >-
  On 2026-10-29: The informational clauses are carried by CLAIM-294 and
  CLAIM-300, both Active. The computational clause has only A10's
  illustrative example, and a state built for the tasks could carry the
  same dependency index, which is exactly what the defeat condition asks
  to be shown or ruled out.

  On 2026-11-18: Rechecked after CLAIM-294's revisions of 2026-11-11
  (stale text and a bears_on edge) and CLAIM-300's line bookkeeping of
  2026-11-07. Neither touches the computational clause, which still has
  only A10's illustrative example: nothing shows a decision a bounded
  agent can make with a kept history that it could not make with a state
  built for the same tasks and carrying the same dependency index.
formerly:
- CLAIM-tmp7t44x
title: 'Records of justification widen sufficiency'
statement: >-
  A record of an inquiry's justifications adds nothing for decisions its
  current state already suffices for: what it can add is a wider family of
  decisions for which what is kept suffices, and decisions a bounded agent
  can make that it otherwise could not
version: 4
history:
- version: 2
  date: '2026-10-29'
  note: >-
    The defeat condition is brought to say what the title says
    (seventh status review). Version 1's condition began with A10's:
    across well-specified families of source-reappraisal,
    model-revision and audit tasks, representations that keep source
    and inferential history give no positive net decision value over
    current-state representations built for the same tasks, once
    storage, upkeep and computation are counted. That tests whether
    keeping the history is worth its cost, which the title does not
    assert and "What it does not say" disclaims; it is QUESTION-098's.
    The second disjunct, on computational value, is kept. Title and
    status unchanged.
- version: 4
  date: '2026-11-19'
  note: metadata
role: thesis
warrant: interpretive
defeated_if: >-
  A demonstration that the computational value is always recoverable at equal
  cost from a state sufficient for the same tasks, so that a kept history lets
  a bounded agent make no decision that a state built for those tasks could
  not. The informational clauses stand or fall with CLAIM-294 and CLAIM-300.
tags:
- epistemology
- design-rationale
date: '2026-10-15'
line:
- records-of-inquiry
works:
- cost-structure-of-possibility
- from-obstruction-to-reorganization
- organizational-origins-of-misalignment
rests_on:
- CLAIM-294
- CLAIM-300
complements:
- CLAIM-250
summary: >-
  A10's conclusion, with A5's second claim and A10 §5's three values of history:
  informational, computational and option value. It places [CLAIM-250](CLAIM-250.md) without settling
  it. [CLAIM-250](CLAIM-250.md) says what accountable inquiry ought to preserve; this says what
  preserving it could buy. The cases make the first half exact ([CLAIM-294](CLAIM-294.md),
  [CLAIM-300](CLAIM-300.md)). The second half, that real inquiries change their questions in
  ways that make the purchase worth its cost, is not shown.
bears_on:
- QUESTION-108
- QUESTION-112
---
<!-- inactive-ok-file: THEORY-tmpmbuf0 — Proposed; readings and arguments of the forgetting lead (LEAD-tmp7hpp8), cited with their standing -->

# CLAIM-295: Records of justification widen sufficiency

## The claim

A10 closed: "The central insight is that justificatory history is not
extra information beyond a sufficient state. Its potential value lies in
expanding the set of decisions for which the retained state is
sufficient, or making those decisions computationally feasible."

It separated three comparisons, "not automatically additive":

- **Informational value.** What a narrower state discarded: R*_Q(S) −
  R*_Q(H). Zero when S is sufficient for Q ([CLAIM-300](CLAIM-300.md)).
- **Computational value.** What a bounded agent gains from a
  representation that makes relations easy to reach: R^(r)_Q(S) −
  R^(r)_Q(J). It can be positive "without adding information". A10's
  example: forty dependents of a challenged premise among ten thousand
  claims, found by reverse reachability in an index and by search in a
  flat archive.
- **Option value.** The expected gain when future families differ from
  the one the state was optimized for ([QUESTION-112](../questions.d/QUESTION-112.md)).

A5's second claim is the specific mechanism: "When conclusions depend on
distinguishable sources, assumptions, and inferential steps, preserving
those dependencies can enable targeted reconsideration after a premise
or source is challenged." [CASE-086](../cases.d/CASE-086.md) and [CASE-090](../cases.d/CASE-090.md) illustrate the two operations
this supports, tracing descendants of a defeated premise and reopening
an alternative whose defeater is defeated.

## Where it stands against [CLAIM-250](CLAIM-250.md)

A10 §7: [CLAIM-250](CLAIM-250.md) is "a proposal about what accountable inquiry ought to
preserve". This claim concerns what preserving it can buy. "These four
propositions can support one another without being reduced to one
another." A10 kept the fallback in view: if a latent sufficient state
does as well once costs are counted, the record's structure "might still
be justified by inspectability, auditing, and shared human–agent
coordination, rather than by superior predictive updating."

## What it does not say

- Not that topology is enough ([CLAIM-293](CLAIM-293.md)).
- Not that history is always worth keeping. A10: the argument "only
  establishes an option value for retained information. It does not imply
  retaining everything is worth its cost." That is [CLAIM-303](CLAIM-303.md) and [QUESTION-098](../questions.d/QUESTION-098.md).
- Not that a record that keeps justifications is correct ([CLAIM-299](CLAIM-299.md)).

## Note of 2026-10-29: filed with its concessions

[CLAIM-293](CLAIM-293.md) is granted against reading this claim as saying a graph of
justifications is enough, and the body has said "Not that topology is
enough" since the claim was filed. The title says what a kept record can
add, not how to revise with it.


## Note of 2026-12-13: Harman (1986), read

Harman, Change in View ([LIT-tmprudn6](../literature.d/LIT-tmprudn6.md)), read in [NOTE-tmpkk6ug](../notes.d/NOTE-tmpkk6ug.md)
([THEORY-tmpmbuf0](../theory.d/THEORY-tmpmbuf0.md)), bears on the computational clause for minds, by argument,
not test. A record of justifications would widen the revisions a reasoner
could make (the foundations theory's answer in Karen's case), but for fully
accepted beliefs, "It is more efficient not to try to retain these
justifications" (p. 42), and though "it would be useful to have a record of one's
reasons for various beliefs, this would involve too much record keeping"
(p. 115). For working hypotheses in an open inquiry he keeps the record
(p. 50). So for a bounded mind he holds the wider family worth its cost only
while an inquiry is open. It neither meets nor tests the `defeated_if`. The
note is the assistant's (Claude, in this session).
