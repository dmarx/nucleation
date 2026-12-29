---
number: 126
status: Open
formerly:
- QUESTION-tmpkzu6g
title: 'Does an organization''s actual allocation of authority track the demands that bind its feasible adaptation, or does it systematically privilege something else?'
short_label: "Authority tracks need?"
version: 2
history:
- version: 2
  date: '2026-11-04'
  note: >-
    Vocabulary only, under ADR-070: the influence governance grants is
    cited to grant (TERM-101) and conferral (TERM-103), not the
    Superseded TERM-053. The question is unchanged.
tags:
- self-governance
- agency
date: '2026-10-18'
line: distributed-agency
summary: >-
  A35 §3.2 of the exchange of 2026-10-17, worded there: "Does the
  organization's actual allocation of authority track the demands that
  constrain its feasible adaptation, or does it systematically privilege
  something else?" The dual of the frustration residual ([CLAIM-365](../claims.d/CLAIM-365.md))
  picks out, by its multipliers λ, the combination of demands that binds;
  the operator model's weights w are the influence governance actually
  grants (TERM-101; TERM-053's endorsement before ADR-070). A35: "these dual multipliers are not endorsement
  weights." An answer measures both in one organization and says whether
  w follows λ, and if not what it follows instead.
---
<!-- pattern-ok-file: retired-citations TERM-053 — Superseded by ADR-070 (conferral, TERM-103; grant, TERM-101); cited as the term of its time -->

# QUESTION-126: Does an organization's actual allocation of authority track the demands that bind its feasible adaptation, or does it systematically privilege something else?

## Why it is a question

A35 §3.2, after deriving the dual of the local residual: "The optimizing
λ identifies a particularly difficult combination of requirements.
Importantly, these dual multipliers are not endorsement weights. They are
mathematical certificates of difficulty or infeasibility. Nucleation's
w_i, by contrast, represent influence granted by the actual governance
organization." Then the question, and A35's gloss: "That is where the
geometry of optimization meets the geometry of volition."

Two quantities, one organization:

- **What binds.** The maximizing λ of Φ_r = max_{λ∈Δ}[Σλ_iε_i −
  r‖Σλ_ig_i‖_*] ([CLAIM-365](../claims.d/CLAIM-365.md)). It is a property of the demands and the
  admissible set, computable by an outside solver.
- **What is granted.** The influence w_i a demand's process holds, in the
  sense of conferral ([TERM-103](../terms.d/TERM-103.md), formerly [TERM-053](../terms.d/TERM-053.md)): any effect of other processes on its share of future
  influence, and a grant where governance confers it through a maintained rule ([TERM-101](../terms.d/TERM-101.md)). [CLAIM-283](../claims.d/CLAIM-283.md) holds the gap between precedence claimed and
  authority granted; A34 restated it as p_i − w_i, "a candidate indicator
  of frustrated precedence".

A40 §4: "The weights assigned by actual governance need not coincide with
the multipliers identifying the most difficult combination of
constraints. That divergence is a candidate source of avoidable
frustration." That is [CLAIM-357](../claims.d/CLAIM-357.md)'s governance-induced frustration seen
from the weights.

It is open because nothing says what w should follow. Tracking λ is not
obviously right: governance may weight a demand because it matters, not
because it binds, and [CLAIM-283](../claims.d/CLAIM-283.md)'s own caution applies, that "a good
organization may correctly prevent an unreliable process from taking
control" (A34). And w can be captured: on [CLAIM-297](../claims.d/CLAIM-297.md), authority updated on
the interpretation it helped make dominant amplifies without fidelity, so
the "something else" may be the dominant interpretation itself.

## What would count as an answer

In a model or a system where both are measurable (A39's case study 2,
[CASE-099](../cases.d/CASE-099.md) with demands and an oracle, is one), the relation between w_t and
the binding λ_t over training: whether w follows λ, lags it, or follows
something identifiable instead (incumbency, agreement with the dominant
interpretation, loss scale), and whether divergence predicts governance
regret Γ. A negative finding counts: that w and λ are unrelated and Γ is
explained without reference to either.
