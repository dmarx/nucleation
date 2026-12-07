---
number: 440
status: Active
formerly:
- CASE-tmpbgx9i
title: 'Signal-only against substantive realization under detection'
statement: >-
  A producer is paid 12 whenever an evaluator observes a quality signal;
  substantive work supplies quality and the signal at cost 10, signal-only
  work supplies the signal alone at cost 2, so signal-only work earns 10
  against 2; if the evaluator detects signal-only work with probability p
  and pays nothing for it, signal-only work earns 12(1 − p) − 2, and
  substantive work pays strictly better once p > 2/3, the cost difference
  over the reward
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
- economics
- epistemology
- game-theory
date: '2026-12-02'
line:
- gamed-evaluators
- formal-apparatus
works:
- organizational-origins-of-misalignment
summary: >-
  A79 §3.3–3.4 of the exchange "Branch · Branch · Propose Executive
  Summaries" (ChatGPT, 2026-11-30 to 2026-12-01), "A separating
  construction" and "Increasing evaluator capacity can change the
  productive incentives". A79's own caption marks it as an "illustrative
  derivation, not an empirical estimate", assuming "fixed production
  costs, no false rejection of adequate work and a risk-neutral producer".
  The assistant reran it and varied those assumptions (below). What it
  shows about [CLAIM-1393](../claims.d/CLAIM-1393.md)'s first remedy is [ARG-279](../arguments.d/ARG-279.md). The construction
  is A's (ChatGPT, at A79 of the exchange "Branch · Branch · Propose
  Executive Summaries"); adopting it is the owner's call.
---

<!-- inactive-ok-file: CLAIM-1393 CLAIM-1397 CLAIM-1405 CLAIM-1534 — Proposed; the claim it supports and its neighbours -->

# CASE-440: Signal-only against substantive realization under detection

## The construction

A79 §3.3:

| Realization | Actual quality q | Observed signal s | Production cost |
|---|---:|---:|---:|
| Substantive realization | 1 | 1 | 10 |
| Signal-only realization | 0 | 1 | 2 |

"Suppose the producer receives a reward of 12 whenever the evaluator
observes" s = 1. Then U_substantive = 2 and U_signal = 10. "The evaluator can
operate exactly according to its declared procedure. The inadequacy arises
because its observational equivalence class contains realizations with
different substantive adequacy."

§3.4: "Suppose the evaluator acquires an independent means of detecting the
signal-only realization with probability" p. "Detected inadequacy receives
no reward." Then U_signal(p) = 12(1 − p) − 2. Substantive work is strictly
better when 12(1 − p) − 2 < 2, that is p > 2/3.

## The rerun (the assistant)

Run with `python3 -I`, exact fractions. Its core:

```python
R, cq, cs = 12, 10, 2
U_sub = lambda f=0: R * (1 - f) - cq      # f: false rejection of substantive work
U_sig = lambda p: R * (1 - p) - cs
pstar = lambda f=0: Fraction(cq - cs, R) + f
```

- **The threshold** is p* = (c_q − c_s)/R = 2/3. At p = 1/2, 2/3 and 3/4,
  signal-only work earns 4, 2 and 1 against substantive work's 2.
- **False rejection raises it.** If substantive work is wrongly rejected
  with probability f, p* = (c_q − c_s)/R + f, which is 0.767 at f = 0.1.
- **Forging cost lowers it.** If the signal costs as much as the thing
  (c_s = c_q), p* = 0. This is the second remedy, reading signals costly to
  forge ([CLAIM-1397](../claims.d/CLAIM-1397.md)), in the same formula.
- **Risk aversion lowers it.** A producer with constant absolute risk
  aversion 0.5, facing the signal-only lottery, prefers substantive work
  from p = 0.133. So A79's risk-neutral threshold is the conservative case.

## What it can show

The construction is stipulated, so it shows a possibility. Raising detection
alone, with the reward and the costs fixed, can reverse which realization
pays. It does not show:
- that detection at p > 2/3 can be had, or at what cost;
- who pays for it (A79 sends this to "Nucleation's economics of stored
  work"; [CLAIM-1405](../claims.d/CLAIM-1405.md) asks the same);
- that any producer faces these numbers.

[CLAIM-1534](../claims.d/CLAIM-1534.md) holds the reviewer's side: with a fixed review budget, more
production lets more inadequate work escape. There, the share of adequate
work q is fixed. In this construction q responds to detection, so the two
together would make [CLAIM-1534](../claims.d/CLAIM-1534.md)'s q depend on its review budget.
