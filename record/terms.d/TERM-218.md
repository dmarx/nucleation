---
number: 218
status: Active
formerly:
- TERM-tmpsff7q
title: 'Justificatory debt'
statement: >-
  justificatory debt, of a practice or system at a time: the future
  epistemic burden imposed on later agents by failures to keep the grounds
  of present decisions, reconstruction, uncertainty, deference, lost
  options and concentrated dependence, which can accumulate while every
  decision is sound; where the grounds can no longer be recovered at any
  cost it is justificatory loss
version: 2
history:
- version: 2
  date: '2026-12-07'
  note: >-
    Active in the promotion review of 2026-12-07 (ADR-tmp0ao99; the
    curation entry of 2026-12-07 08:56), at the owner's word: "promote the
    652". A manuscript's argument works it in, so its wording is adopted,
    and the review found nothing on the record against holding it.
tags:
- design-rationale
- ethics
- software-engineering
date: '2026-12-02'
line:
- organizational-normativity
- records-of-inquiry
summary: >-
  A's coinage, A5 §5 of the exchange "Philosophical Discourse on Care
  Transfer" (ChatGPT, 2026-12-02), by analogy with technical debt; A7 §XII
  develops it into six burdens and splits off justificatory loss. Its
  growth over time is A's conjecture, drawn as a curve A labels
  "Conceptual illustration, not empirical data"; [LEAD-346](../leads.d/LEAD-346.md) would
  measure it. The wording is A's (ChatGPT, at A5 of the exchange
  "Philosophical Discourse on Care Transfer"); adopting it is the owner's
  call.
---
<!-- inactive-ok-file: CLAIM-1405 — Proposed; cited as a neighbour -->

# TERM-218: Justificatory debt

## Definition

A5 §5: "Technical debt concerns, broadly speaking, the future costs
imposed by present technical decisions. Justificatory debt concerns the
future epistemic burdens imposed by failures to preserve the grounds of
those decisions." It differs from technical debt in that it "can
accumulate even when every technical decision is sound", and it is not
removed but moved: "The burden has not been eliminated. It has been
externalized onto future agents."

A7 §XII names six burdens:

| Form of burden | Consequence |
|---|---|
| Reconstructive labor | Others must repeat inquiry already undertaken. |
| Epistemic uncertainty | Others must act without knowing why existing arrangements are in place. |
| Deference | Others must accept judgments they are unable to evaluate. |
| Lost optionality | Potentially beneficial changes become too difficult to assess. |
| Concentrated dependence | The organization becomes reliant on particular individuals. |
| Irrecoverable knowledge loss | The original grounds can no longer be established. |

## Debt and loss

The last row breaks the metaphor. A7: "Ordinary debt can generally be
repaid. Some losses of justificatory knowledge cannot." Hence: "One might
therefore distinguish *justificatory debt* from *justificatory loss*." The
term keeps debt for the recoverable burden and loss for the part no later
effort recovers. A5 §5 had already said "In its more serious forms,
justificatory debt becomes effectively irrecoverable".

A7 adds a distributive reading: the agent who skips the record "might
enjoy the immediate benefits of accelerated delivery while the costs are
borne by future engineers, operational personnel, or customers", which
makes documentation "a matter of **fairness in the distribution of
epistemic labor across persons and time**".

## Neighbours

[CLAIM-303](../claims.d/CLAIM-303.md) prices the same transfer from the payer's side: filing "moves
work across time" and is worth it "only when expected reuse covers it".
Justificatory debt is that reconstruction cost when it falls on someone
else. [CLAIM-1405](../claims.d/CLAIM-1405.md) holds that who pays the cost of making a thing legible is
an allocation; the debt is one such allocation, made by default.
