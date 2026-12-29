---
number: 497
status: Active
formerly:
- CASE-tmpujtz6
title: 'A threshold learner that keeps only its largest positive loses, when that witness is retracted, an inference its other observations supported'
short_label: "Threshold witness lost"
statement: >-
  A learner of a threshold rule 1[x ≤ θ] has seen positives at 2, 5 and 8
  and keeps only 8, which preserves every present inference (all x ≤ 8 are
  positive); when the observation at 8 is retracted, the original record
  still supports x ≤ 5 and the kept state supports nothing, so a
  condensation lossless under acquisition is not lossless under correction
version: 1
standing: stipulated
kind: construction
tags:
- learning-theory
- mathematics
- databases
date: '2026-12-09'
line:
- records-of-inquiry
- formal-apparatus
illustrates:
- CLAIM-1427
- CLAIM-1978
bears_on:
- QUESTION-105
summary: >-
  A7 §2 of the exchange "Paper Neighborhood Overview" (ChatGPT,
  2026-12-09), after A had read the record: "a geometric instance of the
  distinction [CLAIM-1427](../claims.d/CLAIM-1427.md) already establishes through logical forgetting".
  [CLAIM-1427](../claims.d/CLAIM-1427.md)'s own example is a pair of propositional records merged by
  forgetting P and separated by retracting P; this one is the same failure
  in a learning setting, and it is the n = 3 seed of the counting result
  [CLAIM-1978](../claims.d/CLAIM-1978.md). The wording is A's (ChatGPT, at A7 of the exchange
  "Paper Neighborhood Overview").
---

# CASE-497: A threshold learner that keeps only its largest positive loses, when that witness is retracted, an inference its other observations supported

## The case

A7 §2 sets the rule h_θ(x) = 1[x ≤ θ] with θ unknown: "Suppose we have
three positive observations, at \(x=2,5,8\). We can infer that every
\(x\leq8\) is positive. For this inference, retaining only the largest
observation is lossless."

Then the correction: the observation at 8 is retracted. The original
record {2, 5} still makes every x ≤ 5 positive. The kept state {8}, with 8
gone, makes nothing positive. A's caption: "The compressed record preserves
all present positive-label inferences, but cannot recover the strongest
remaining inference after its retained witness is retracted."

Held fixed: the rule class, positive observations only, the queries "is x
inferred positive?" for each x, and the correction "retract the
observation at a named point".

## What it can show

In [CLAIM-1427](../claims.d/CLAIM-1427.md)'s terms, the records {2, 5, 8} and {8} agree on every query
now and are told apart by one retraction followed by the query at 5, so a
condensation that merges them is not correction-safe for a family that
includes that retraction. Under insertions alone the two never come apart:
inserting y gives maxima max(8, y) in both. So the same condensation is
safe for one declared correction family and unsafe for another, which is
the point of [CLAIM-1427](../claims.d/CLAIM-1427.md)'s "for a declared family".

It is a stipulated construction: it shows that the failure occurs in a
learning setting, not how often it matters in practice. How much memory
each correction budget costs is [CLAIM-1978](../claims.d/CLAIM-1978.md).
