---
number: 1632
status: Active
formerly:
- CLAIM-tmpf9yhl
title: 'Persistent commitments make independently realizable transactions interfere'
statement: >-
  Where a demand expires with its transaction, later transactions can be
  realized independently; where a demand establishes a commitment that
  outlasts it, the producer must accommodate that commitment in later
  transactions, so transactions each realizable alone can become jointly
  unrealizable, and whether they do depends on the commitment's timescale
  relative to that of the transactions; this is a mechanism by which a
  service's accumulated portfolio comes to carry conflicts among its
  demands that no single transaction contains, which are frustration
  where what a commitment holds cannot be shared at any budget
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
warrant: interpretive
defeated_if: >-
  A producer whose transactions each realizable alone remain jointly
  realizable however long the commitments they leave persist and however
  they overlap in time; or a showing that the frustration a long-lived
  service meets among its demands arises only between demands present in
  one transaction, so that persistence adds none.
tags:
- operations-research
- society-and-governance
- complex-systems
date: '2026-12-02'
line:
- distributed-agency
- realizability
works:
- organizational-origins-of-misalignment
rests_on:
- CLAIM-1599
- CLAIM-347
bears_on:
- QUESTION-555
summary: >-
  A50 §3.16.3 of the exchange "Branch · Branch · Propose Executive
  Summaries" (ChatGPT, 2026-11-30 to 2026-12-01), from the manuscript
  sketch: the step that links the owner's portfolio account
  ([CLAIM-1599](CLAIM-1599.md)) to frustration ([CLAIM-347](CLAIM-347.md)), and the bridge from the
  sketch's Section 3 to its Section 4. The construction in the body, which
  the audit of A50 (item 5.7) found missing, is the assistant's (Claude, in
  this session). Outline item F8 of the work
  organizational-origins-of-misalignment. The wording is A's (ChatGPT, at
  A50 of the exchange "Branch · Branch · Propose Executive Summaries");
  adopting it is the owner's call.
---

<!-- inactive-ok-file: CLAIM-1599 — Proposed; the owner's portfolio account, and rate differences as structure -->

# CLAIM-1632: Persistent commitments make independently realizable transactions interfere

## The claim

A50 §3.16.3: "Suppose a consumer's demand expires when a particular
transaction is completed. If subsequent demands are independent, the
producer may need to maintain few relationships among them. Now suppose the
demand establishes a commitment extending across several transactions. The
producer must consider its consequences when responding to later
requirements. As commitments overlap, the organization can encounter
situations in which activities that were independently realizable become
mutually constraining." And: "The persistence of commitments creates the
possibility of interference among transactions that would otherwise be
independent. The timescale of the commitment becomes consequential relative
to the timescale of its individual realizations."

## What it rests on

- [CLAIM-1599](CLAIM-1599.md), the owner's (U16 of "Propose Executive Summaries"): a
  service becomes complex through the portfolio it keeps over its horizon.
  A34 §5.4's conditions on it, "persistence, heterogeneity and coupling",
  name persistence without the mechanism; this claim supplies it.
- [CLAIM-347](CLAIM-347.md): frustration is the downward-closed complex of jointly
  satisfiable demands, with the minimal conflicts as its minimal non-faces.
  Two transactions each satisfiable alone and not together are such a
  minimal non-face, created by the commitment and absent without it.
- The timescale clause is [CLAIM-331](CLAIM-331.md)'s temporal facet of levels (Active):
  the commitment is slower than the transactions it conditions. That
  recurring interference is then individuated by the rate difference is
  [CLAIM-478](CLAIM-478.md)'s (Proposed) and is not claimed here.

## A construction (the assistant's)

[CASE-212](../cases.d/CASE-212.md)'s complex with a time index, at its smallest. Capacity 1 per
period; each transaction needs 1 unit in its own period; a commitment
reserves k units for L periods after the transaction that made it. Run with
`python3 -I` on 2026-12-02:

```python
# F8 (assistant's construction): capacity 1 per period; transaction t needs 1 unit in its period.
# A commitment from an earlier transaction reserves k units for L periods after it.
def jointly_realizable(times, need=1.0, cap=1.0, reserve=0.0, last=0):
    use = {}
    for t in times:
        use[t] = use.get(t, 0) + need
        for s in range(t+1, t+1+last):
            use[s] = use.get(s, 0) + reserve
    return all(v <= cap + 1e-12 for v in use.values()), use
for lab, kw in [("no persistence (demand expires)", dict(reserve=0.0, last=0)),
                ("commitment 0.5 for 1 period", dict(reserve=0.5, last=1)),
                ("commitment 0.5 for 1 period, transactions 2 apart", None),
                ("commitment 0.0 lasting 3 (empty commitment)", dict(reserve=0.0, last=3))]:
    if kw is None:
        ok, use = jointly_realizable([1,3], reserve=0.5, last=1)
    else:
        ok, use = jointly_realizable([1,2], **kw)
    print(f"{lab:52s} each alone: {jointly_realizable([1])[0] and jointly_realizable([2])[0]}  together: {ok}  load={dict(sorted(use.items()))}")
```

| transactions at | commitment | each alone | together |
|---|---|---|---|
| 1 and 2 | none (the demand expires) | yes | yes |
| 1 and 2 | 0.5 for 1 period | yes | no (load 1.5 at period 2) |
| 1 and 3 | 0.5 for 1 period | yes | yes (the commitment has lapsed) |
| 1 and 2 | an empty commitment lasting 3 | yes | yes |

The pair {1, 2} becomes a minimal conflict only when the commitment both
binds and outlasts the gap between transactions, which is A's "relative to
the timescale of its individual realizations".

## What it does not say

- That persistence always produces interference: A50 itself says
  "If subsequent demands are independent", and the third and fourth rows
  show persistence without it.
- That the interference is frustration rather than scarcity. In the
  construction a capacity of 1.5 relieves it, so it is scarcity in
  [CASE-212](../cases.d/CASE-212.md)'s terms. It becomes frustration when what the commitment holds
  is not more of the same resource but a configuration the later demand
  cannot share, as [CASE-212](../cases.d/CASE-212.md)'s triple is met by no configuration at any
  budget. The claim's last clause is conditioned accordingly; the audit's
  lead did not draw the line, and the construction is what showed it.
