---
number: 82
status: Open
formerly:
- LEAD-tmpeb6u7
title: 'Run the suppressed-against-removed capability study with a benign sleeper-agent stand-in'
short_label: "Test capability removal"
version: 1
stage: specified
delegation: agent
urgency: medium
method:
- empirical
tags:
- learning-theory
- representation-learning
- self-governance
date: '2026-11-19'
line:
- learned-structure
- distributed-agency
- realizability
advances:
- QUESTION-275
- QUESTION-271
- CLAIM-697
operationalized_in:
- CASE-275
- CASE-357
summary: >-
  Named in [CASE-275](../cases.d/CASE-275.md). Filed by the backlog audit of 2026-11-19.
---
<!-- pattern-ok-file: retired-citations CASE-275 — Proposed; cited in the backlog audit of 2026-11-19 -->

# LEAD-082: Run the suppressed-against-removed capability study with a benign sleeper-agent stand-in

## What it would do

Run [CASE-275](../cases.d/CASE-275.md): train a benign triggered behaviour, apply safety-style
fine-tuning, and test whether the behaviour is suppressed (recoverable by
the trigger or light tuning) or removed. It can share infrastructure with
the forgetting study.

Where the record names it:

- [CASE-275](../cases.d/CASE-275.md): "so the conditional behavior can be studied without an unsafe
  one. Not run."

## What would count

A recoverable behaviour supports [CLAIM-697](../claims.d/CLAIM-697.md)'s distinction in this setting;
none recoverable counts against it.

## Note of 2026-11-22: run at toy scale
<!-- pattern-ok-file: retired-citations CLAIM-936 — new; the executed study and its finding, filed by this run -->

Run by a delegated lead worker at toy scale on CPU, as [CASE-357](../cases.d/CASE-357.md): a
two-layer numpy network (no transformer; PyTorch was not installed) taught
one arbitrary relabelling of 24 symbols under ordinary contexts and another
under a trigger token, then fine-tuned in seven ways, against a control that
never learned the triggered map. Code, results and a rerun recipe are under
scratch/studies/lead-082/. By this lead's criterion the behaviour is
recoverable: every fine-tune that showed the trigger silenced it, yet
gate-only retraining or one fitted vector brought it back on symbols never
retrained, which the control never did. But sampling and brief full
retraining recovered almost none, so the verdict depends on which "light
tuning" is declared; [CASE-357](../cases.d/CASE-357.md) files the two readings as alternatives
for the owner, and [CLAIM-936](../claims.d/CLAIM-936.md) states the finding. What remains is the
LM-scale version the CASE describes: a transformer, a natural trigger and
behaviour, RL or SFT safety training, and red-team prompts without the
true trigger. No code is shared with [LEAD-043](LEAD-043.md).
