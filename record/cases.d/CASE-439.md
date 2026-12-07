---
number: 439
status: Active
formerly:
- CASE-tmp6mjgp
title: 'One retained bit of two fair bits: the best memory reverses with the workload'
statement: >-
  A memory that must keep one bit of two independent fair bits X₁ and X₂,
  for queries that ask X₁ with probability p and X₂ otherwise, can serve
  neither query exactly while serving the other; keeping X₁ has expected
  error (1 − p)/2 and keeping X₂ has p/2, so the best memory is X₂ below
  p = 1/2 and X₁ above it, and at p = 1/2 the two tie with every encoder
  that splits one state from the other three, which bounds both errors at
  1/4; with two bits, or with X₂ = X₁, the reversal vanishes
version: 2
history:
- version: 2
  date: '2026-12-07'
  note: >-
    Active in the promotion review of 2026-12-07 (ADR-tmp0ao99; the
    curation entry of 2026-12-07 08:56), at the owner's word: "promote the
    652". A manuscript's argument works it in, so its wording is adopted,
    and the review found nothing on the record against holding it.
standing: stipulated
kind: construction
tags:
- information-theory
- design-rationale
- databases
date: '2026-12-02'
line:
- record-as-apparatus
- learning-and-inquiry
works:
- organizational-origins-of-misalignment
illustrates:
- CLAIM-1611
summary: >-
  A62 §§9.19.2 to 9.19.3 of the exchange "Branch · Branch · Propose
  Executive Summaries" (ChatGPT, 2026-11-30 to 2026-12-01), its
  "finite-retention construction" and Proposition 9.7, run by the
  assistant: all sixteen one-bit encoders enumerated, with two controls.
  The run confirms A's numbers and adds that the optimum is not unique at
  p = 1/2, where encoders that keep neither bit tie with those that keep
  one. It is an instance of [ARG-278](../arguments.d/ARG-278.md)'s first step that needs no
  observation-class criterion and so none of [CLAIM-535](../claims.d/CLAIM-535.md)'s scope. The
  construction is A's; the run and the tie are the assistant's (Claude,
  in this session); adopting it is the owner's call.
---
<!-- inactive-ok-file: ARG-278 — Proposed; the thesis this illustrates and the route it instances -->

# CASE-439: One retained bit of two fair bits: the best memory reverses with the workload

## The case

A62 §9.19.2: "Consider a memory architecture required to retain a
representation of two independent fair binary variables X₁ and X₂.
Suppose the architecture can retain only one bit." Demand A asks X₁,
demand B asks X₂. "No one-bit deterministic representation can satisfy
both demands exactly across all four possible combinations": both bits
recoverable from one would distinguish four states with two values.

§9.19.3: "Suppose future inquiries request X₁ with probability p and X₂
with probability 1 − p." Keeping X₁ gives R_A(p) = (1 − p)/2, keeping X₂
gives R_B(p) = p/2. "Both representations are implementable under the
same resource budget. The preferred one changes with the demand
distribution."

## The run

Run with `python3 -I` on 2026-12-02 (the assistant's). Every encoder
f: {0,1}² → {0,1} is enumerated (16), and for each the Bayes decoder's
error on X₁ (e₁) and on X₂ (e₂) is computed in exact fractions; the risk
at workload p is p·e₁ + (1 − p)·e₂.

```python
def errors(states, prob, enc, query):   # Bayes error of query(s) from enc(s)
    err = F(0)
    for z in set(enc[s] for s in states):
        mass = {}
        for s in [s for s in states if enc[s] == z]:
            mass[query(s)] = mass.get(query(s), F(0)) + prob[s]
        err += sum(mass.values()) - max(mass.values())
    return err
```

| | encoders | exact on both | achievable (e₁, e₂) | min over f of max(e₁, e₂) |
|---|---|---|---|---|
| one bit, X₁ ⊥ X₂ fair | 16 | 0 | (0, ½), (¼, ¼), (½, 0), (½, ½) | ¼ |
| control (a): two bits | 256 | 24 | includes (0, 0) | 0 |
| control (b): one bit, X₂ = X₁ | 16 | 8 | (0, 0), (½, ½) | 0 |

Optimal one-bit encoders by workload:

| p | least risk | optimal encoders |
|---|---|---|
| 0, ¼, ⅖ | p/2: 0, ⅛, ⅕ | keep X₂ (or its negation) |
| ½ | ¼ | 12 of 16: keep X₁, keep X₂, and the eight that split one state from three (AND, OR and their kin) |
| ⅗, ¾, 1 | (1 − p)/2: ⅕, ⅛, 0 | keep X₁ (or its negation) |

Under both controls the least risk is 0 at every p, so there is nothing
to reverse.

## What it can show

- **A62's arithmetic holds,** and the reversal at p = ½ is exact.
- **What the memory should keep depends on the workload,** with the
  budget, the data and the decoder fixed. The negative controls locate the
  cause: the reversal needs both a binding budget and demands the budget
  cannot jointly serve.
- **One addition (the assistant's).** At p = ½ the optimum is not unique,
  and it includes encoders that keep neither bit. AND gives errors ¼ on
  both queries, the minimax choice. So "keep one demand's distinction" is
  not even the shape of every best memory: a compromise that serves
  neither demand exactly can be as good, which is a second sense in which
  no one encoding is privileged.

Given its standing, it cannot show that real workloads bind a budget this
way, or that a memory's budget is a fixed number of bits; the budget is
stipulated, which is the gap the audit names. It needs no observation-class
criterion, so it instances [ARG-278](../arguments.d/ARG-278.md)'s first step without the stretch
of [CLAIM-535](../claims.d/CLAIM-535.md) that its critical question 1 records.
