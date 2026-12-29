---
number: 1747
status: Proposed
formerly:
- THEORY-tmp9qlii
title: 'LLM groups fail to surface unshared facts'
short_label: "LLM groups miss facts"
statement: >-
  Li, Naito and Shirado report that on 65 hidden-profile tasks, multi-agent
  LLM groups pool distributed facts poorly (30.1% after discussion against
  80.7% for one agent with every fact), that the loss lies in surfacing
  unshared facts rather than integrating them, since forced full disclosure
  nearly restores accuracy, and that a two-stage exchange-then-decide
  protocol raises accuracy on a subset of the tasks.
version: 1
tags:
- social-science
- complex-systems
- anthology-candidate
date: '2026-11-12'
source:
- LIT-2294
promote_when: >-
  the reported accuracies (30.1% vs 80.7%; Reveal-All 92.6% and 98.2%;
  protocol 0.80/0.73/0.74 on 18 tasks) are checked against the paper's
  abstract and Tables 6 and 7, and the attribution of the failure to
  surfacing is checked against §6.3.
bears_on:
- QUESTION-459
corroborates:
- CLAIM-346
- CLAIM-403
summary: >-
  The central account of [LIT-2294](../literature.d/LIT-2294.md), read in [NOTE-1862](../notes.d/NOTE-1862.md). Proposed until its
  promote_when is met.
---

# THEORY-1747: LLM groups fail to surface unshared facts

## The account

Li, Naito and Shirado report that on 65 hidden-profile tasks, multi-agent LLM groups pool
distributed facts poorly (30.1% after discussion against 80.7% for one agent with every fact),
that the loss lies in surfacing unshared facts rather than integrating them, since forced full
disclosure nearly restores accuracy, and that a two-stage exchange-then-decide protocol raises
accuracy on a subset of the tasks.

## Note of 2026-12-05: Krier (2026), read

Qualifies Krier, no edge. Krier (2026), read in full ([NOTE-2450](../notes.d/NOTE-2450.md)), prescribes differentiated agents with isolated contexts and separation of duties (pp.4, 22). This reading's finding, that LLM groups fail to surface unshared facts, is a cost of that partition he does not weigh: isolating contexts limits collusion and also limits pooling.
