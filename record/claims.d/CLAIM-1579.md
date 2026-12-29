---
number: 1579
status: Proposed
formerly:
- CLAIM-tmpbhlwx
title: Low error should be measured in utility, not distribution
short_label: "Measure error in utility"
statement: >-
  For choosing which capability to acquire, a model of how an inquiry's
  question distribution will move is in error only so far as it
  misprices capabilities: a model can misplace probability among
  questions on which the capability's excess readiness is the same and
  lose nothing, and a model nearer the true distribution can misprice
  more, so "low error" in the owner's sense is low error in predicted
  utility, not in the distribution
version: 1
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the worked example; or a use of the model, other than
  choosing among capabilities, that the owner's sense of intelligence
  requires and that turns on the distribution itself.
tags:
- cognition
- epistemology
- mathematics
date: '2026-11-29'
line:
- learning-and-inquiry
- readiness
- formal-apparatus
rests_on:
- CLAIM-1575
bears_on:
- QUESTION-558
summary: >-
  The assistant's, filling a gap in the owner's [CLAIM-1580](CLAIM-1580.md), which asks
  for a model that maps the current distribution of questions to the one
  brought about "to low error" without saying error in what. The worked
  example has a model four times further from the true distribution, in
  total variation, than another, and yet with no error in the utility it
  predicts. The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---

# CLAIM-1579: Low error should be measured in utility, not distribution

## The gap

The owner's [CLAIM-1580](CLAIM-1580.md) asks for a model that maps the current
distribution of questions to the distribution brought about "to low
error". Error can be measured in the distribution itself, or in what the
distribution is used for. By [CLAIM-1575](CLAIM-1575.md), what it is used for is
pricing a capability p:

  U(p) = Σ_q μ_{E∪p}(q) · excess_p(q).

## The example

Checked with `python3 -I`.
- Three questions. A capability's excess readiness over what is already
  held is 0.3 on q1, 0.3 on q2 and 0 on q3. The true distribution brought
  about is (0.6, 0.2, 0.2).
- **Model a** predicts (0.2, 0.6, 0.2). It is wrong about q1 against q2,
  a total-variation distance of 0.4. Its predicted utility is exact,
  because the excess is the same on q1 and q2.
- **Model b** predicts (0.5, 0.2, 0.3). It is nearer, at a distance of
  0.1. It misprices the capability by 0.03, because it moves mass onto q3,
  where the capability adds nothing.

So the nearer model is the worse one for the choice, and the further one
is perfect for it.

## What follows

"Low error" in the owner's claim is best read as low error in predicted
utility, summed over the capabilities the inquirer is choosing among.
That is a weaker demand than knowing where the inquiry goes. It needs
only to know where it goes in respects that would change which
capability to acquire. An intelligent inquirer, on this reading, can be
badly wrong about its future questions in every respect its choices do
not turn on.

## Note of 2026-12-04: the turns on developmental intelligence in pretraining and in self-play

A's inquiry-frontier study ([LEAD-360](../leads.d/LEAD-360.md)) cites this claim as the
reason to score developmental prediction in utility as well as in
distribution, and measures both.
