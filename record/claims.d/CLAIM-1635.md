---
number: 1635
status: Proposed
formerly:
- CLAIM-tmph0dv3
title: 'Some alignment risks are distinctively artificial, so model-level alignment is the hard part of the problem'
short_label: "Some AI risks are unique"
statement: >-
  Some alignment risks are distinctively artificial, failures of model
  generalization, learned objectives, strategic behaviour, unfamiliar
  capabilities and rapid scalable execution, and these are new in kind and
  separable from the organizational problems, which are ordinary
  governance; so the problem the word alignment names is not orthogonal to
  AI, and its hard part is model-level alignment
version: 1
role: counter
warrant: interpretive
defeated_if: >-
  A showing that the failures it lists are not separable from the
  organizational problem: that each arises from, or is remedied only
  through, the organization in which the model is trained and acts, so
  that solving them at the model while leaving that organization ungoverned
  does not remove them; or a showing that they occur, in the same
  mechanism, in organizations with no AI.
tags:
- philosophy-of-technology
- society-and-governance
- agency
date: '2026-12-02'
line:
- distributed-agency
works:
- organizational-origins-of-misalignment
objects_to:
- CLAIM-1398
bears_on:
- QUESTION-568
summary: >-
  The rival to the manuscript's thesis. A states it as an objection to its
  own manuscript at A71 §13.21.7 of the exchange "Branch · Branch ·
  Propose Executive Summaries" (ChatGPT, 2026-11-30 to 2026-12-01). The
  record named it, unanswered, in [CLAIM-1601](CLAIM-1601.md)'s body. It objects to the
  owner's [CLAIM-1398](CLAIM-1398.md), that the paperclip problem is orthogonal to AI
  alignment. No held entry or draft answers it, and [QUESTION-568](../questions.d/QUESTION-568.md) asks
  what reply the record can give. The list of risks is A's (ChatGPT, at
  A71 of the exchange "Branch · Branch · Propose Executive Summaries"),
  and the sharpening to "new in kind" and "ordinary governance" is the
  assistant's, from [CLAIM-1601](CLAIM-1601.md)'s body; adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1398 — Proposed; the thesis's ground this rival denies, and the material checked for a reply -->

# CLAIM-1635: Some alignment risks are distinctively artificial, so model-level alignment is the hard part of the problem

## The claim

A71 §13.21.7, "Objection: The account underestimates distinctively
artificial risks":

> Artificial intelligent processes can exhibit failures associated with
> model generalization, learned objectives, strategic behavior, unfamiliar
> capabilities and rapid scalable execution.
>
> These risks require investigation.

[CLAIM-1601](CLAIM-1601.md)'s body puts the rival at full strength: "That model-level
alignment is the hard, AI-specific part, and the organizational problems
are ordinary governance." Put that way, it denies the ground of the
manuscript's thesis. [CLAIM-1398](CLAIM-1398.md) [P, the owner] says the problem the
paperclip maximizer names "is orthogonal to AI alignment" and "already
afflicts society ... with no AI required". The rival grants that
organizations have such problems. It denies that these are the alignment
problem's hard part, and so denies that the problem is orthogonal to AI.
It also bears against [CLAIM-1400](CLAIM-1400.md) [P], since scale, speed and strategic
capability are properties of the optimizer and not of its jurisdiction.

## Why no draft answers it

- A71 §13.21.7's own reply concedes complementarity: "The organizational
  theory does not establish that they reduce to ordinary institutional
  failures." It argues "against the sufficiency of a model-centered
  framing", which the rival does not assert.
- A46 §1.12 says the organizational requirements "remain distinguishable
  even if substantial progress is made on" model-level problems. That
  makes them distinct, which the rival grants. It does not make them
  inseparable.
- A73 F6 refutes the sufficiency of model fidelity by four
  counterexamples. The rival does not claim sufficiency.

## What it does not say

It does not say the organizational problems are unreal or easy. [CLAIM-1398](CLAIM-1398.md)'s
own "What it does not say" keeps the AI-specific failures inside the larger
problem, and this rival denies that they belong there.

## Note of 2026-12-05: Krier (2026), read

<!-- pattern-ok-file: retired-citations CLAIM-1701, THEORY-2549 — Proposed; the readings filed from Krier (2026) and the entries this note sets beside it -->

Krier (2026), read in full ([NOTE-2450](../notes.d/NOTE-2450.md)), tells against this rival, by argument and not data. He treats misgeneralization and reward hacking, two of the families listed, as "a standard statistical robustness and specification failure that can be addressed with better RL and training environments (on the model side) and better scaffolds and sandboxes (on the deployment side)" (p.18), and finds reward hacking in bureaucracies too (pp.11, 21). That denies "new in kind" for those families and puts part of the remedy outside the model. It does not meet the first defeater as written: he keeps a model-side remedy, so he does not show the failures are "remedied only through" the organization. The opposition runs through [CLAIM-1701](CLAIM-1701.md), which [THEORY-2549](../theory.d/THEORY-2549.md) corroborates and which objects to this claim; no ARG is filed, since no status rests on it. No change to the claim.
