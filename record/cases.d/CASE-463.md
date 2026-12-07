---
number: 463
status: Proposed
formerly:
- CASE-tmpwnh9a
title: 'Two strings and one spare token: the tokenizer that minimizes expected token count reverses with the workload'
statement: >-
  Over the alphabet {a, b, c, d} with a vocabulary budget of five tokens,
  so that one composite token is spare, and a workload that asks for the
  string ab with probability p and cd otherwise, no vocabulary gives both
  strings one token; the vocabulary with ab costs 2 − p expected tokens and
  the one with cd costs 1 + p, so the least expected token count is reached
  by cd below p = 1/2 and by ab above it, the two tying at p = 1/2; with a
  six-token budget, or a workload of one string, the reversal vanishes
version: 1
standing: stipulated
kind: construction
tags:
- representation-learning
- information-theory
- linguistics
date: '2026-12-05'
line:
- learned-structure
- formal-apparatus
illustrates:
- CLAIM-1846
summary: >-
  A2 §1 of the exchange "Universal Memory Schema Argument" (ChatGPT,
  2026-12-05), "A finite-vocabulary impossibility result", and its
  Proposition T.1, run by the assistant over every five-token vocabulary
  with composites up to four characters, with two controls. The run
  confirms A's figures. It is [CASE-439](CASE-439.md) read through a mapping, a token
  count put for a retained bit, and not independent evidence for the
  thesis [CASE-439](CASE-439.md) illustrates. Under this workload the first merge a
  frequency rule would make is also the optimal one, so the case does not
  separate frequency from value. The construction is A's (ChatGPT, at A2
  of the exchange "Universal Memory Schema Argument"); the run and the
  controls are the assistant's (Claude, in this session); adopting it is
  the owner's call.
---
<!-- inactive-ok-file: CASE-439 CLAIM-1611 — Proposed; the memory construction this one maps and the owner's thesis it instances -->

# CASE-463: Two strings and one spare token: the tokenizer that minimizes expected token count reverses with the workload

## The case

A2 §1: "Suppose a tokenizer has a vocabulary budget of five tokens. Four
are required to represent the individual characters, leaving space for
exactly one composite token." With V_A = {a, b, c, d, ab} and
V_B = {a, b, c, d, cd}, and "the string `ab` with probability \(p\), and
`cd` with probability \(1-p\)", A gives C_A(p) = 2 − p and C_B(p) = 1 + p,
and: "No tokenizer within the stipulated vocabulary budget can achieve a
single-token representation of both strings." A then states
"**Proposition T.1 — Workload-dependent tokenization.** Under a finite
vocabulary budget, there exist workloads whose individually optimal
tokenizations cannot be jointly realized within that budget."

A calls this "a direct analogue of Nucleation's Proposition 9.7". That
proposition is ChatGPT's own, in the manuscript sketch (A62 §9.19.2); the
record holds it as [CASE-439](CASE-439.md), a construction, and the thesis it serves is
the owner's [CLAIM-1611](../claims.d/CLAIM-1611.md).

## The run

Run with `python3 -I` on 2026-12-05 (the assistant's). Every vocabulary of
the four characters plus composites of length 2 to 4 over the alphabet is
enumerated; each workload string is segmented at least token count by
dynamic programming; the expected count is exact in fractions.

```python
def mincount(s, V):
    best = [0] + [None]*len(s)
    for i in range(1, len(s)+1):
        c = [best[j]+1 for j in range(i) if best[j] is not None and s[j:i] in V]
        best[i] = min(c) if c else None
    return best[len(s)]
```

| setting | vocabularies | p = 0, ¼, ⅖ | p = ½ | p = ⅗, ¾, 1 | one token for both strings |
|---|---|---|---|---|---|
| five tokens, ab or cd | 336 | {cd} alone; 1, 5/4, 7/5 | {ab} and {cd} tie at 3/2 | {ab} alone; 7/5, 5/4, 1 | 0 vocabularies |
| control (a): six tokens | 56,280 | {ab, cd}, 1 | {ab, cd}, 1 | {ab, cd}, 1 | 1 |
| control (b): ab only | 336 | {ab}, 1 | {ab}, 1 | {ab}, 1 | 1 |

At p = 0 and p = 1 under control (a) any second composite ties, since only
one string is asked. The most frequent adjacent pair, the first merge of a
frequency-based rule, is cd below ½, ab above it, and both at ½.

## What it can show

- **A2's arithmetic holds**, and the reversal at p = ½ is exact, with a
  tie there.
- **With the alphabet, the budget and the objective fixed, the best
  vocabulary depends on the workload**, and the controls locate the cause
  as in [CASE-439](CASE-439.md): a binding budget and demands it cannot jointly serve.
- **It adds nothing beyond [CASE-439](CASE-439.md) as evidence.** Put a token count for
  a one-bit retention error and the two constructions have one form. It
  instances the shared form ([CLAIM-1847](../claims.d/CLAIM-1847.md)) in a second substrate, and
  the owner's reading ([CLAIM-1846](../claims.d/CLAIM-1846.md)); it does not bear their weight.
- **It does not separate frequency from value** (A2 §5's point): here the
  frequency rule picks the optimum. A case for that needs a workload in
  which a rare string matters more than its count, which this one lacks.

Given its standing it cannot show that real tokenizers face budgets that
bind this way, nor anything about downstream performance: its only
objective is expected token count, which A3 §1 and [CLAIM-1848](../claims.d/CLAIM-1848.md) say is
not the downstream optimum.
