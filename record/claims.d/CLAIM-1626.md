---
number: 1626
status: Proposed
formerly:
- CLAIM-tmp9p5na
title: 'Published CIRL fixes the reward parameter, and extending it does not say which changes are warranted'
short_label: "CIRL fixes the reward"
statement: >-
  Cooperative inverse reinforcement learning as published treats assistance
  as reducing the assistant's uncertainty about a reward parameter that is
  fixed, so it does not represent the development of the distinctions,
  capacities and commitments through which a purpose becomes determinate;
  and although a rich enough state-transition model could represent
  changing preferences, representing a change does not supply an account of
  which changes are warranted, so the residue the organizational account
  adds is the warrant and governance of the change, not its representation
version: 1
role: thesis
warrant: interpretive
defeated_if: >-
  A published formulation of CIRL or of its extensions in which the
  assistant's own influence on how the human's reward develops is
  modelled together with a criterion, internal to the formalism, that
  separates warranted from unwarranted changes of that reward; or an
  argument that which changes of preference are warranted is fixed by the
  preference dynamics themselves, so that representing them settles it.
tags:
- philosophy-of-technology
- ethics
- game-theory
date: '2026-12-02'
line:
- distributed-agency
- organizational-normativity
works:
- organizational-origins-of-misalignment
rests_on:
- CLAIM-470
- CLAIM-1430
bears_on:
- QUESTION-485
grounds:
- THEORY-2399
summary: >-
  A46 §1.8 and A48 §2.5.3 of the exchange "Branch · Branch · Propose
  Executive Summaries" (ChatGPT, 2026-11-30 to 2026-12-01), from the
  manuscript sketch, stated narrowly as the audit of A46–A48 (item 5.2)
  asked: A itself concedes that "A sufficiently rich state-transition model
  could represent changing preferences", so what is left is the warrant of
  the change. The sketch's one engagement with the alignment discourse's
  strongest positions; outline item F2 of the work
  organizational-origins-of-misalignment. Hadfield-Menell et al. 2016
  (arXiv 1606.03137) is to be registered as LIT (outline item F70). The
  wording is A's (ChatGPT, at A48 of the exchange "Branch · Branch ·
  Propose Executive Summaries"); adopting it is the owner's call.
---

<!-- pattern-ok-file: retired-citations CLAIM-1430 — Proposed; the held claims on shaped demand and on the warrant of a producer's influence -->

# CLAIM-1626: Published CIRL fixes the reward parameter, and extending it does not say which changes are warranted

## The claim

A48 §2.5.3, on Hadfield-Menell et al. (2016): "The framework consequently
recognizes that assistance can involve information acquisition and
communication, rather than merely optimization of an externally supplied
reward. The model's uncertainty concerns an underlying reward parameter."
Against it: "The difference is between uncertainty concerning an
antecedently specified object and the development of the organization
through which the object of specification becomes determinate."

A46 §1.8 grants the advance ("This is an important advance over treating
an externally supplied numerical reward as an adequate specification") and
puts the difference in "what it takes the process of cooperation to
develop": "There is a distinction between discovering a requirement that
was previously unknown to a participant and transforming the organization
through which the requirement itself becomes determinate."

## Why it is stated narrowly

A does not claim an impossibility. A48 §2.5.3: "This is not an
impossibility claim about reinforcement learning or the expressive power of
reward-based formalisms. A sufficiently rich state-transition model could
represent changing preferences, capabilities, representations and
commitments." And: "A model of changing preferences, for example, does not
establish the normative adequacy of the process through which those
preferences change."

So the claim has two parts of different strength. That the published game
takes the reward parameter as fixed is a report of the formalism, to be
checked against the paper once it is registered. That an extension
representing change still lacks an account of which changes are warranted
is the interpretive part, and it is where the record already stands:

- [CLAIM-1430](CLAIM-1430.md): what people choose is evidence that a system serves them
  only so far as the system lacks influence over those choices. An
  assistant that helps a purpose develop has that influence, so the
  developed preference cannot certify the development.
- [CLAIM-470](CLAIM-470.md): an inquiry can revise what an answer could be; developing a
  purpose is such a revision, not a search within a fixed answer space.
- [CLAIM-725](CLAIM-725.md) (Active) puts the same gap one level down: a satisfaction
  condition does not carry its warrant. [CLAIM-1608](CLAIM-1608.md) puts it at the
  producer: capture and developmental assistance differ in "the warrant
  and governance of the producer's influence".

## What it does not say

- That CIRL is wrong, or that reward-based formalisms cannot represent
  development.
- That the extensions published since 2016 (assistance games, the
  off-switch game) all fix the parameter. The claim is about the 2016
  formulation; the extensions are to be checked when registered (F70).

## Note of 2026-12-02: grounded on an expected reading

Added `grounds: THEORY-2399`, an expected reading filed at the owner's direction of 2026-12-02 ("go ahead and write expected readings where they're still needed"). Its first clause is what the reading holds of CIRL: assistance as a cooperative game in which the robot learns a fixed human reward. Under [ADR-167](../decisions.d/ADR-167.md) the reading's Proposed standing carries to this entry, and the dependence marks the work as one to read sooner. The edge is the assistant's (Claude's).

## Note of 2026-12-08: Hadfield-Menell et al. (2016), read

Support for the first clause, through the existing `grounds`. Read in [NOTE-2540](../notes.d/NOTE-2540.md) for [LEAD-343](../leads.d/LEAD-343.md). The paper's parameter is "static" by definition ("Θ a set of possible static reward parameters, only observed by H", Definition 1, p.4), sampled once, and the conclusion asks for "machines that provably converge to the right purpose as they go along" (p.8), a purpose already determinate and waiting to be learned. Its expected reading, [THEORY-2399](../theory.d/THEORY-2399.md), is confirmed by the reading. The second clause, that representing a change does not say which changes are warranted, is not touched by this paper, which does not represent change at all. The wording is the assistant's (Claude, in this session).
