---
number: 2615
status: Proposed
formerly:
- THEORY-tmpp8u2h
promote_when: >-
  A second reading of the paper, or a reanalysis of its data, confirms that
  the four-context system of instructed character and characteristic
  choices, between subjects at about 450 respondents a context, gives a
  Contextuality-by-Default value of about 0.45 on the correct responses and
  about 0.28 on all responses, with 99.99% bootstrap intervals excluding
  zero, while the marginals shift between contexts.
title: 'Instructed matching is CbD-contextual despite large signalling'
statement: >-
  Respondents who each make one pair of choices, a character and a
  characteristic of it from a story they are told to match, form a rank-4
  cyclic system that signals heavily and is still contextual by the
  Contextuality-by-Default criterion, because the instruction makes the
  within-context correlations near perfect with an odd sign pattern
version: 2
warrant: empirical
defeated_if: >-
  A reanalysis of the same data, or a replication of the same design at a
  comparable sample, in which the CbD value's 99.99% interval includes
  zero on the correct-response system. A direct-influence model that fits
  the data outside CbD's definition of direct influence does not meet this
  condition; it disputes what the verdict means, not the verdict.
tags:
- contextuality
- cognition
- mathematical-statistics
date: '2026-12-08'
source:
- LIT-3099
corroborates:
- CLAIM-037
bears_on:
- QUESTION-001
summary: >-
  Cervantes and Dzhafarov (2018), [LIT-3099](../literature.d/LIT-3099.md), read in [NOTE-2504](../notes.d/NOTE-2504.md). The
  result is theirs; that on the correct responses the verdict turns on the
  marginals alone is their own expression 4, and that this makes the
  instruction, not the content, the source of the effect is the reading's.
  The value and the interval were recomputed from the paper's tables.
history:
- version: 2
  date: '2026-12-22'
  note: >-
    bounds CLAIM-325: the claim's "What it does not say" and defeated_if
    cite the work as a limit (ADR-tmpfindg point 3; the bearing sweep,
    two readers agreeing).
bounds:
- CLAIM-325
---
<!-- pattern-ok-file: retired-citations CLAIM-037 — Proposed; the claim this account corroborates -->

# THEORY-2615: Instructed matching is CbD-contextual despite large signalling

Cervantes and Dzhafarov (2018), [LIT-3099](../literature.d/LIT-3099.md), read in [NOTE-2504](../notes.d/NOTE-2504.md).

## The account

Four groups of about 450 Mechanical Turk respondents each see one pair of
choices from Andersen's *The Snow Queen*: one of two characters, one of
two characteristics, chosen to match the story. Coded ±1, the four
choices form the Bell layout, a rank-4 cyclic system. The marginals
shift strongly between contexts (P(Kind) is 0.841 in one context and
0.374 in another), so the classical CHSH test cannot be applied. The
Contextuality-by-Default criterion, which subtracts the summed marginal
shifts, still finds the system contextual: 0.452 on the correct
responses, 99.99% bootstrap interval [0.226, 0.668]; 0.279 on all
responses, [0.008, 0.506].

## What could have come out otherwise

The marginals. With the correlations at their maximum, the
correct-response system is contextual exactly when the summed marginal
shifts are below 2; the authors show a correct-response system with
every shift 0.07 larger that is noncontextual.

## What it does not show

That pragmatic or meaning judgements are contextual: the content is
instructed matching. That the effect survives where respondents set the
correlations themselves. Nor does it settle whether richer
direct-influence models, outside CbD's definition, explain the data
([CASE-053](../cases.d/CASE-053.md) records that dispute).

## Bearing

On [CLAIM-037](../claims.d/CLAIM-037.md), independent evidence that a criterion allowing signalling
is needed to find contextuality in behavioural data at all: the system
signals, and only the CbD criterion can give it a verdict. On
[QUESTION-001](../questions.d/QUESTION-001.md), the existence of contextual judgement data off pragmatic
content.
