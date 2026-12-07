---
number: 1619
status: Active
formerly:
- CLAIM-tmp3m05m
title: 'A service can become more legible while becoming less correctable'
statement: >-
  In the model of CLAIM-557, reading a discrepancy's legibility as the
  observer's ability to tell the present configuration from every one that
  meets the norm, and its correctability as some such configuration's
  reachability within the acting budget, the discrepancies that are
  legible and not correctable form a set that grows with the observing
  budget and shrinks as the acting budget grows; so an organization whose
  observing budget rises while its acting budget falls becomes more legible
  and less correctable at once, and the first is no evidence of the second
version: 2
history:
- version: 2
  date: '2026-12-07'
  note: >-
    Active in the promotion review of 2026-12-07 (ADR-tmp0ao99; the
    curation entry of 2026-12-07 08:56), at the owner's word: "promote the
    652". A manuscript's argument works it in, so its wording is adopted,
    and the review found nothing on the record against holding it.
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the derivation: under nested probe families and reversible
  peak-cost moves (CLAIM-557's conditions), a case in which a larger
  observing budget or a smaller acting budget removes a discrepancy from
  the legible-and-not-correctable set; or a showing that the reading
  fails, that legibility and correctability as CLAIM-523, TERM-064 and
  TERM-085 mean them are not monotone in the observing and acting budgets
  respectively, so that the model's result does not bear on them. Not
  defeated by deadlines or authorization, which correctability includes and
  the model leaves out (see the body), nor by systems where the two budgets
  are one resource, the diagonal of the pair.
tags:
- self-governance
- epistemology
- individuation
date: '2026-12-02'
line:
- self-correction
- realizability
- will-organization
works:
- organizational-origins-of-misalignment
rests_on:
- CLAIM-557
- CLAIM-523
complements:
- CLAIM-462
- CLAIM-570
- CLAIM-1225
uses:
- TERM-064
- TERM-085
summary: >-
  A75 §1.3 of the exchange "Branch · Branch · Propose Executive
  Summaries" (ChatGPT, 2026-11-30 to 2026-12-01): from [CLAIM-557](CLAIM-557.md)'s two
  budgets, "An intelligent service can become increasingly legible to its
  consumer while becoming less correctable", calling the result "a formal
  precursor to the later distinction between legibility and
  correctability in [CLAIM-523](CLAIM-523.md)". A does not say how the two meet; the
  reading of [CLAIM-523](CLAIM-523.md)'s terms into the model and the derivation are the
  assistant's, scoped to the model. The wording is A's (ChatGPT, at A75 of
  the exchange "Branch · Branch · Propose Executive Summaries"); adopting
  it is the owner's call.
---

# CLAIM-1619: A service can become more legible while becoming less correctable

## The claim

A75 §1.3, after [CLAIM-557](CLAIM-557.md) ("Increasing the observing budget can refine the
first equivalence. Increasing the acting budget can coarsen the second
equivalence"): "An intelligent service can become increasingly legible to
its consumer while becoming less correctable. Its memory can preserve
enough information to distinguish several alternative organizations, while
its execution environment no longer permits movement between them.
Conversely, an organization can possess extensive transformative capacity
without being able to appropriately distinguish the circumstances
determining how it should be exercised. These are independent
obstructions."

## The derivation

Fix [CLAIM-557](CLAIM-557.md)'s configurations, observing budget o with indistinguishability
~_o, acting budget a with mutual reachability ≈_a. Let F be the
configurations that meet a norm and x a present configuration outside F.

- **Legible at o**: no fitting configuration is indistinguishable from x,
  [x]_o ∩ F = ∅. The observer can tell that x is not what the norm asks.
- **Correctable at a**: some fitting configuration is reachable from x,
  [x]_a ∩ F ≠ ∅.

As o grows, [x]_o only shrinks ([CLAIM-574](CLAIM-574.md), under nested probes), so
legibility is gained and never lost. As a grows, [x]_a only grows
([CLAIM-581](CLAIM-581.md), under peak costs and reversible moves), so correctability is
gained and never lost. Hence the set of discrepancies legible and not
correctable is monotone up in o and down in a. Moving o up and a down at
once, as [CLAIM-557](CLAIM-557.md) notes [CLAIM-577](CLAIM-577.md)'s spend-matching rule does to a while o
is untouched, moves the organization from correctable-and-illegible
toward legible-and-uncorrectable.

Checked with `python3 -I` on 2026-12-02, on A75's four-configuration
partitions (A, B, C, D), with the fitting set {D} the assistant's:

```python
obs = {0: [[0,1,2,3]], 1: [[0,1],[2,3]], 2: [[0],[1],[2],[3]]}  # ~_o refines
act = {0: [[0],[1],[2],[3]], 1: [[0,1],[2,3]], 2: [[0,1,2,3]]}  # ~_a coarsens
cls = lambda part, x: next(set(g) for g in part if x in g)
F, S = {3}, [0, 1, 2]
res = {(o, a): {x for x in S if not (cls(obs[o], x) & F)
                and not (cls(act[a], x) & F)} for o in obs for a in act}
print(all(res[p] <= res[q] for p in res for q in res
          if p[0] <= q[0] and p[1] >= q[1]))   # True
```

The legible-and-not-correctable set, by budget pair:

| o \ a | 0 | 1 | 2 |
|---|---|---|---|
| 0 | none | none | none |
| 1 | A, B | A, B | none |
| 2 | A, B, C | A, B | none |

At (o, a) = (0, 2) every discrepancy is correctable and none legible; at
(2, 0) every one is legible and none correctable. The set is monotone
across the grid.

## What it adds

[CLAIM-523](CLAIM-523.md) holds that legibility and correctability can fail separately.
[CLAIM-557](CLAIM-557.md) holds that the two budgets can move separately. Neither says
that the budgets index those two achievements, so that one can rise while
the other falls with nothing in the first to warn of the second. [CLAIM-462](CLAIM-462.md)
says effectiveness is no evidence of correctability; this says legibility
is not either.

## What it does not say

- Not that it holds of a service's governance outside the model. Reading
  [TERM-064](../terms.d/TERM-064.md)'s legibility as distinguishability and [TERM-085](../terms.d/TERM-085.md)'s
  correctability as reachability drops what [TERM-085](../terms.d/TERM-085.md) includes besides
  reaching: finding, authorizing and coordinating a plan, and the deadline.
  Carrying the result to an organization's governance is an analogy, and
  the claim is scoped to the model.
- Not that a recognized discrepancy is a normatively relevant one:
  [CLAIM-523](CLAIM-523.md) says none of the three achievements establishes that the
  demand is justified.
