---
number: 1637
status: Active
formerly:
- CLAIM-tmpilo6f
title: 'The apparatus can move the joint frontier with the model fixed'
statement: >-
  Two organizations using the same model, with the same cost of answering a
  question once it is supplied, can differ in which questions they can
  formulate, answer and evaluate together within a budget, because the
  formulation, evaluation and incorporation their apparatus supplies enter
  the same composition of costs; so changing the apparatus can move the
  joint frontier with the model fixed, and per-model answer benchmarks at
  one budget do not fix what an organization using the model can do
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
  An error in the construction (two organizations with the same model and
  answering cost, one completing the inquiry within the budget and the
  other not, the difference made up by formulation cost alone); or a
  showing that the organization's costs compose so that the joint frontier
  is fixed by the model's answering costs whatever the formulation costs.
tags:
- operations-research
- philosophy-of-technology
- epistemology
date: '2026-12-02'
line:
- learning-and-inquiry
- realizability
works:
- organizational-origins-of-misalignment
rests_on:
- CLAIM-1115
- CLAIM-1190
- CLAIM-761
uses:
- TERM-160
summary: >-
  A48 §2.12.1 and its editorial note "The formal result about joint
  realizability has substantial implications for LLM evaluation", in the
  exchange "Branch · Branch · Propose Executive Summaries" (ChatGPT,
  2026-11-30 to 2026-12-01), from the manuscript sketch: [CLAIM-1115](CLAIM-1115.md)'s
  construction 1 relabelled, with the consequence for model-centric
  evaluation that no entry states. The run, and the correction that equal
  improvements on either side are interchangeable under the additive
  rule, are the assistant's (Claude, in this session). Outline item F4 of
  the work organizational-origins-of-misalignment. The wording is A's
  (ChatGPT, at A48 of the exchange "Branch · Branch · Propose Executive
  Summaries"); adopting it is the owner's call.
---

<!-- inactive-ok-file: CLAIM-1009 CLAIM-1156 — Proposed; the owner's answer frontier, and a different separation -->

# CLAIM-1637: The apparatus can move the joint frontier with the model fixed

## The claim

A48 §2.12.1: "Consider two research organizations employing identical
language models. Both models can produce an adequate answer to question q
in four units of computational and evaluative work when the question is
appropriately supplied. The first organization requires six additional
units of work to reconstruct the distinctions and context necessary to
formulate q. The second maintains an acquired representation through which
q can be formulated in two units of work. Suppose the total per-inquiry
budget is eight units." Then: "The conditional answering capabilities of
their language models are identical. Their effective inquiry capabilities
differ." And: "The second intervention changes the capabilities realized
through the organization without requiring any change to the model."

The editorial note draws the consequence. The measurement question is not
only "How well does the model answer questions?" but "Which questions can
an organization formulate, investigate, evaluate and incorporate through
the resources and arrangements available to it?", and "This second object
cannot generally be recovered from the first." Memory "can therefore
change the joint inquiry frontier without changing the model."

## What it rests on

- [CLAIM-1115](CLAIM-1115.md): at one budget, the questions and the answers do not fix the
  joint pairs. Its construction 1 is this one with other numbers.
- [CLAIM-1190](CLAIM-1190.md): joint realizability is a third failure site, not reducible
  to forming queries or producing answers.
- [CLAIM-761](CLAIM-761.md): a stabilized constraint is stored work. The second
  organization's maintained representation is such a constraint, paid for
  once and cheapening every later formulation.

The joint frontier is [TERM-160](../terms.d/TERM-160.md)'s; its origin is the owner's call for an
answer frontier ([CLAIM-1009](CLAIM-1009.md)).

## The check

Run with `python3 -I` on 2026-12-02 (sequential composition, cF + cA ≤ B;
the script is short enough to give):

```python
# F4: A48 s2.12.1. Joint feasibility under sequential composition: cF + cA <= B.
def feasible(cF, cA, B): return cF + cA <= B
B = 8
rows = [("org 1 (reconstructs context)", 6, 4),
        ("org 2 (maintained representation)", 2, 4),
        ("org 1, model improved 4->3", 6, 3),
        ("org 1, formulation improved 6->4", 4, 4)]
print("B =", B)
for lab, cF, cA in rows:
    print(f"  {lab:36s} cF={cF} cA={cA} total={cF+cA} feasible={feasible(cF,cA,B)}")
# least model improvement that makes org 1 feasible, and least formulation improvement
print("  org 1: largest feasible cA with cF=6:", max([a for a in range(0,9) if feasible(6,a,B)], default=None))
print("  org 1: largest feasible cF with cA=4:", max([f for f in range(0,9) if feasible(f,4,B)], default=None))
# control: when formulation is cheap, a model improvement is what moves the frontier
print("control: cF=2, cA=7 ->", feasible(2,7,B), "; model 7->6 ->", feasible(2,6,B), "; formulation 2->1 ->", feasible(1,7,B))
# control: parallel composition (max) instead of sequential: org 1 feasible already
print("composition rule: org 1 under max(cF,cA)<=B ->", max(6,4) <= B)
# per-model benchmark at one budget: both orgs' model answers q at cost 4 <= 8: indistinguishable
print("per-model answer test at B=8: org1", 4 <= B, "org2", 4 <= B)
# equal-size reductions under the additive rule are interchangeable
for d in (1,2):
    print(f"equal reduction d={d}: model ->", feasible(6,4-d,B), "; formulation ->", feasible(6-d,4,B))
```

| organization, B = 8 | cF | cA | total | feasible |
|---|---|---|---|---|
| 1, reconstructs context | 6 | 4 | 10 | no |
| 2, maintained representation | 2 | 4 | 6 | yes |
| 1, model improved 4 → 3 | 6 | 3 | 9 | no |
| 1, formulation improved 6 → 4 | 4 | 4 | 8 | yes |
| per-model answer test, both | – | 4 | 4 | yes; the two are indistinguishable |

Every number of A's reproduces. Controls: with cF = 2 and cA = 7 (total
9), a one-unit model improvement makes the inquiry feasible (as does a
one-unit formulation improvement), so the model can be the lever; and
under parallel composition, max(cF, cA) ≤ B, organization 1 is feasible
already, so the result needs [CLAIM-1115](CLAIM-1115.md)'s declared rule.

## A correction to A's asymmetry

A's "An improvement in the first model's conditional answering cost from
four units to three does not make the inquiry jointly feasible. An
improvement in the formulation procedure from six units to four does"
compares a one-unit step with a two-unit step. Under the additive rule
equal steps are interchangeable: a reduction of 1 on either side fails, and
of 2 on either side succeeds (the script's last lines). What the
construction shows is not that formulation is the stronger lever, but that
it is a lever outside the model which an answer benchmark does not see.
The claim is stated accordingly. The correction is the assistant's
(Claude, in this session).

## What it does not say

- That model improvements do not matter: the first control is a case where
  they are enough.
- That the lever is memory. A48 ties the construction to memory
  architecture; the claim holds for any part of the apparatus that cuts
  formulation, evaluation or incorporation costs.
- [CLAIM-1156](CLAIM-1156.md)'s separation, by the state answering leaves behind, is a
  different one: there the answers are the same and the post-state
  differs; here the model is the same and the attainable pairs differ.
