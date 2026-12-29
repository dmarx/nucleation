---
number: 1845
status: Proposed
formerly:
- CLAIM-tmpxhsf7
title: "How often an activity is observed under an organization is no evidence of its value apart from that organization's costs"
short_label: "Rare use isn't low value"
statement: >-
  Where which activities are undertaken depends on what they cost under the
  organization that performs them, the observed frequency of an activity
  reflects that organization as well as the activity's value: an activity can
  be rare because it is unimportant or because the organization makes it
  expensive, so a rule that decides which primitives to acquire from observed
  use, weighted by the work they would save or not, can pass over the primitive
  whose acquisition would most raise the value realized, and each acquisition
  it makes lowers the frequency of what it passed over, so the organization
  specializes around what it already makes cheap
version: 1
role: thesis
warrant: interpretive
defeated_if: >-
  A showing that, in the systems the claim is about, the choice of activities
  does not respond to their cost under the organization, so that observed
  frequency is fixed by the activities' value alone; or that a rule using
  observed frequency cannot, in such systems, rank below another primitive
  one whose acquisition would raise the value realized more. Not defeated by
  systems whose workload is fixed from outside, which the claim leaves
  aside.
tags:
- learning-theory
- representation-learning
date: '2026-12-05'
line:
- learning-and-inquiry
- record-as-apparatus
- readiness
rests_on:
- CLAIM-1766
complements:
- CLAIM-1594
- CLAIM-1746
summary: >-
  A7 §11.1 of the exchange "Universal Memory Schema Argument" (ChatGPT,
  2026-12-05), its Proposition VII, "Endogenous demand selection". [CLAIM-1766](CLAIM-1766.md)
  holds that a configuration making some operations cheaper inclines the
  organization to perform them; [CLAIM-1594](CLAIM-1594.md) that reuse frequency prices only
  one ground for keeping an entry; [CLAIM-1746](CLAIM-1746.md) that a learner can raise its
  observed success by moving toward questions it already answers well. None
  says that observed frequency is confounded with the organization's own
  costs as evidence of value, which is what this claim adds. The assistant
  ran a two-activity construction (below). The wording is A's (ChatGPT, at
  A7 of the exchange "Universal Memory Schema Argument"); adopting it is the
  owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1766, CLAIM-1746 — Proposed; the premise and the neighbours this claim is set beside -->

# CLAIM-1845: How often an activity is observed under an organization is no evidence of its value apart from that organization's costs

## The claim

A7 §11.1 (lines 2806-2830 of the exchange): "A representational primitive
makes a particular class of activity inexpensive. That activity becomes more
common. Its increased prevalence supplies further evidence that the
corresponding primitive deserves representational investment." Hence "The
observed distribution of activity may thus reflect the organization through
which activity was previously made possible, rather than the independent
distribution of activities that would have been valuable", and "An activity
can be rare because it is unimportant. It can also be rare because the
existing organization makes it prohibitively expensive. If acquisition
decisions rely exclusively on observed activity, an architecture can
systematically neglect the primitives needed to make its currently
inaccessible activities realizable." A states it as "**Proposition VII —
Endogenous demand selection.** A representational organization can influence
the distribution of activities used to evaluate its adequacy, creating
self-reinforcing specialization that need not reflect independently justified
priorities", and calls it "a proposed organizational mechanism" whose
application to language-model services "requires empirical investigation".

The premise is A7 §11's selection rule, Pr(q | z) ∝ exp(β[V(q) − C(q; z)]),
with V the independently assigned value of an activity and C its cost under
organization z: "Even if the underlying valuation V remains unchanged, a
change in organizational costs can change the distribution of activities
actually pursued." That is [CLAIM-1766](CLAIM-1766.md)'s inclination, given a functional
form.

## A construction (the assistant's)

Two activities, A with V = 1 and C = 1, B with V = 3 and C = 5, β = 1. Two
candidate primitives: one lowers A's cost to 0, the other B's to 1. The
script, run with `python3 -I`:

```python
import math
V={'A':1.0,'B':3.0}
C0={'A':1.0,'B':5.0}
def dist(C):
    w={q:math.exp(V[q]-C[q]) for q in V}; s=sum(w.values()); return {q:w[q]/s for q in w}
def net(C):
    p=dist(C); return sum(p[q]*(V[q]-C[q]) for q in V)
p0=dist(C0)
print("before: freq", {q:round(p0[q],3) for q in p0}, "net value per period", round(net(C0),3))
cand={'A':dict(C0,A=0.0),'B':dict(C0,B=1.0)}
for q,Cn in cand.items():
    saving=C0[q]-Cn[q]
    print(f"primitive for {q}: observed-frequency x saving = {p0[q]*saving:.3f};",
          "freq after", {k:round(v,3) for k,v in dist(Cn).items()},
          "net value per period after", round(net(Cn),3))
```

Output:

```
before: freq {'A': 0.881, 'B': 0.119} net value per period -0.238
primitive for A: observed-frequency x saving = 0.881; freq after {'A': 0.953, 'B': 0.047} net value per period after 0.858
primitive for B: observed-frequency x saving = 0.477; freq after {'A': 0.119, 'B': 0.881} net value per period after 1.762
```

B is observed 11.9% of the time, and only because it is expensive. A rule
that prices a primitive by observed use times the work it saves, the rule
[CLAIM-308](CLAIM-308.md) makes the filing criterion, ranks A's primitive first (0.881
against 0.477). B's primitive realizes about twice the value per period
(1.762 against 0.858). Acquiring A's primitive drops B's frequency from 11.9%
to 4.7%, so the next count favours A further. That is the self-reinforcement
A describes, in a model that is stipulated, not measured.

## Admission ([ADR-075](../decisions.d/ADR-075.md))

The claim is admitted by a derivation, and the construction above is a
witness. Its premises hold: the selection rule realizes [CLAIM-1766](CLAIM-1766.md)'s
inclination, and the cost-weighted rule is [CLAIM-308](CLAIM-308.md)'s. The conclusion,
that observed-frequency pricing can rank the less valuable primitive first,
is stated by none of [CLAIM-1766](CLAIM-1766.md), [CLAIM-1594](CLAIM-1594.md), [CLAIM-1746](CLAIM-1746.md) or [CLAIM-308](CLAIM-308.md).
[CLAIM-308](CLAIM-308.md)'s guarantee does not contradict it: that guarantee compares
filing costs on the sequence of uses that occurred, and does not price
the uses a filing would have brought about (see the dated note of
2026-12-05 on [CLAIM-308](CLAIM-308.md)).

## What it does not say

- That frequency is no evidence. A7: "The distribution of observed sequences
  can be an appropriate source of evidence about the value of potential
  primitives. But it need not exhaust that value." Where the workload is
  fixed from outside, as when a tokenizer is trained once on a corpus that
  its own costs did not shape, the confound does not arise. The claim is
  about organizations whose use responds to their own costs: a governed
  record, an interactive service.
- That a tokenizer trained on interaction logs is subject to it. A gives no
  such loop for tokenizers, and none is on the record.
- What the independent valuation V is, or who sets it. A7 §14.2 calls for
  "independently declared demands, capability floors, obligations or
  alternative trajectories". The claim needs some such standard and does
  not supply one.
