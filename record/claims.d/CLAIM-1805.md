---
number: 1805
status: Proposed
formerly:
- CLAIM-tmpsratr
title: 'The security problem of in-context learning is that the channels through which a model learns and the channels through which it is governed can be inadequately differentiated, so the remedy is differentiated susceptibility, not insensitivity'
short_label: "Learning without obeying"
statement: >-
  A model must stay susceptible to its context to learn in context, but
  not every influence should have the same authority over it: a source's
  content can warrant changing what the model concludes (epistemic), how
  it investigates (procedural), what it does (volitional) or the rules
  governing those influences (constitutional), and these can be set
  independently; prompt injection is unauthorized engineering of
  susceptibility, and the achievement wanted is differentiated
  susceptibility, learning from a source's relevant content without
  granting it governing authority
role: thesis
warrant: interpretive
defeated_if: >-
  Evidence that in trained models epistemic and volitional susceptibility
  to a source cannot be separated, so that reducing a source's authority
  over action always reduces what the model learns from it in proportion.
version: 1
tags:
- self-governance
- representation-learning
date: '2026-12-04'
line:
- will-organization
- self-correction
rests_on:
- CLAIM-283
grounds:
- THEORY-2445
summary: >-
  A's, from §9 of the turn on in-context learning. It grounds on the
  expected reading of the instruction hierarchy and carries its Proposed
  standing. The wording is A's; adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations THEORY-2445 — Proposed, Rejected or new; entries this filing cites as open -->

# CLAIM-1805: The security problem of in-context learning is that the channels through which a model learns and the channels through which it is governed can be inadequately differentiated, so the remedy is differentiated susceptibility, not insensitivity

## A's susceptibilities

| Susceptibility | Question |
|---|---|
| Epistemic | Can the content change what the model concludes? |
| Procedural | Can it change how the model investigates? |
| Volitional | Can it redirect the model's activity? |
| Constitutional | Can it change the rules governing those influences? |

## Notes

- A retrieved document can rightly supply evidence without authority to
  change the task. A high-authority instruction is not thereby a reliable
  factual assertion. The record already keeps warrant and standing apart
  ([ADR-043](../decisions.d/ADR-043.md)).
- The instruction hierarchy ([THEORY-2445](../theory.d/THEORY-2445.md)) ranks sources by a single
  privilege, which governs the volitional channel. The claim asks for the
  four channels to be set separately per source.
- A relates it to attentional hijacking, an influence that changes which
  processes take precedence without changing beliefs. A ties it to the
  engineering and governance of susceptibility filed in the pull request filing the synthesis on the governance of becoming, of which
  a prompt injection is an unauthorized case.
