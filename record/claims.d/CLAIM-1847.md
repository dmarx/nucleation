---
number: 1847
status: Proposed
formerly:
- CLAIM-tmpgbsxq
title: 'Memory schemas and tokenizers are two instances of one principle: no fixed substantive representation is optimal apart from its demands, consumers and transformation costs'
short_label: "No one best encoding"
statement: >-
  Under finite resources and heterogeneous demands, no fixed substantive
  representational organization can in general be presumed optimal
  independently of the activities it supports, the capabilities of its
  consumers and the costs of maintaining and transforming it; memory
  schemas and tokenizers are two instances of this one principle, neither
  a restatement of the other
version: 1
role: thesis
warrant: interpretive
defeated_if: >-
  A substrate of representation (a vocabulary, a schema, an abstraction
  library) in which the budget binds and the demands differ, yet one fixed
  organization is optimal for every workload and every consumer class
  admitted, so that the principle fails while CLAIM-152's and CLAIM-455's
  conditions are not met there; or a showing that the memory and tokenizer
  cases share no condition beyond the word "representation", so that
  calling them instances of one principle explains nothing either case
  does not explain alone.
tags:
- representation-learning
- information-theory
- design-rationale
date: '2026-12-05'
line:
- learned-structure
- formal-apparatus
rests_on:
- CLAIM-152
- CLAIM-455
grounds:
- CASE-439
- CASE-463
summary: >-
  A2 §7 of the exchange "Universal Memory Schema Argument" (ChatGPT,
  2026-12-05), its "Representational nonuniversality principle", filed as
  A's reading of the owner's U2 and an alternative to [CLAIM-1846](CLAIM-1846.md), the
  owner's reading, under which the tokenizer thesis is the memory thesis
  restated. By [ADR-075](../decisions.d/ADR-075.md)'s test, applied in the body, it passes no route as
  stated: it is exhausted by its components and the mapping. It is filed
  only so that the owner can choose between the readings; if the owner
  does not choose it, [ADR-075](../decisions.d/ADR-075.md) withdraws it before merge. The wording is
  A's (ChatGPT, at A2 of the exchange "Universal Memory Schema Argument");
  adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations ARG-278 — Proposed; the memory construction, the owner's thesis, the context-relative ranking, the developmental claim and the route, cited for what each says -->

# CLAIM-1847: Memory schemas and tokenizers are two instances of one principle: no fixed substantive representation is optimal apart from its demands, consumers and transformation costs

## The claim

A2 §7 sets memory and tokenization side by side (primitive: "Record or
entity" against "Token"; grammar: "Ontology" against "Vocabulary and
segmentation rules"; amendment: "Schema migration" against "Vocabulary or
segmentation revision") and states:

> **Representational nonuniversality principle.** Under finite resources
> and heterogeneous demands, no fixed substantive representational
> organization can in general be presumed optimal independently of the
> activities it supports, the capabilities of its consumers, and the costs
> of maintaining and transforming it.

"Memory schemas and tokenizers are two instances of this more general
problem." A2 limits it at once: "The finite-vocabulary construction proves
a restricted impossibility result. ... It does not prove that every
adaptive tokenizer will outperform a fixed one, or that universal
byte-level encodings are impossible."

## Alternatives

This entry and [CLAIM-1846](CLAIM-1846.md) are **alternative readings** of the owner's
U2, "extend this to argue that, equivalently, no universally optimal
tokenizer exists", filed both, the owner to choose:

- **[CLAIM-1846](CLAIM-1846.md) (the owner's):** the tokenizer thesis is [CLAIM-1611](CLAIM-1611.md)
  restated.
- **This one (A's):** both are instances of one principle, and neither
  restates the other. A2 opens with "a tokenizer is itself a memory
  schema", which favours the owner's reading, but closes with the
  principle, which is this one.

## Its components

- **Demands (activities).** [CLAIM-152](CLAIM-152.md) (Active, demonstrated): a
  sufficiency-based boundary is relative to its target, so "no boundary
  drawn this way is universal". [CASE-439](../cases.d/CASE-439.md) and [CASE-463](../cases.d/CASE-463.md) are the two
  substrates' budget constructions; each reverses at p = ½.
- **Consumers.** [CLAIM-455](CLAIM-455.md) (Active, demonstrated): for one bounded
  observer, legibility regimes "are ordered only relative to a task".
- **Transformation costs.** [CLAIM-571](CLAIM-571.md) (Active) and [CLAIM-1639](CLAIM-1639.md) (Proposed)
  hold that reaching or migrating to an organization has its own cost;
  the principle names the cost but nothing here derives from it.
- Nearest held generalization: [CLAIM-754](CLAIM-754.md) (Proposed), no scalar ranks
  learners independently of context.

## [ADR-075](../decisions.d/ADR-075.md)'s test (the assistant's)

- **Independent hypothesis: fails.** "Can in general be presumed" is
  existential: it is false only where no counterexample exists, and the
  components supply counterexamples in both substrates. No coherent case
  has [CLAIM-152](CLAIM-152.md), [CLAIM-455](CLAIM-455.md) and the constructions hold and the principle
  fail.
- **Derived result: fails.** It follows from the components, but by
  existential generalization, which is trivial.
- **Explanatory integration: fails as stated.** The one thing it adds is
  "two instances of this more general problem". That would integrate if
  it named a condition the two substrates share and predicted that a
  substrate meeting it behaves alike; A2's table pairs terms without such
  a condition. The nearest candidate is the condition the two runs share,
  a binding budget of primitives facing demands that no one allocation
  serves jointly; stated so, it is [CASE-439](../cases.d/CASE-439.md)'s form and adds no claim.

So it is a recap with a label. It is kept only as the alternative to the
owner's reading. If the owner picks this reading, a narrower statement
that names the shared condition should replace it; if not, it is
withdrawn before merge and its text goes into the batch's curation entry.

## What it leaves open

[ARG-278](../arguments.d/ARG-278.md)'s step 2, that requirements develop through use, has no
counterpart here: the principle speaks of heterogeneous demands, not of
demands that arise through the representation's own use, so it does not
carry [CLAIM-1611](CLAIM-1611.md)'s developmental part.
