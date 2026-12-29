---
number: 453
status: Proposed
formerly:
- CASE-tmpjffl6
title: 'A proposed scheme merge that the record had already rejected, caught at filing by the decision that rejected it'
short_label: "Re-proposed scheme merge"
statement: >-
  On 2026-12-05 A, auditing the record's configuration, proposed merging
  POSTMORTEM and RETRO into one review scheme with a kind field; ADR-115
  had considered that design on 2026-11-21 and rejected it, at the
  owner's request and with its reason; A's audit did not find the
  decision, and the filing's search of the record's decisions did, so
  the proposal went into the record as a lead weighed against the
  reasons it would have to answer, rather than as a fresh recommendation
version: 1
standing: documented
kind: specimen
tags:
- design-rationale
- databases
date: '2026-12-05'
line:
- record-as-apparatus
bears_on:
- QUESTION-458
- QUESTION-579
summary: >-
  The owner's, on 2026-12-05, during the filing of the exchange
  "Consolidate Luria Config": "I think you mentioned you were looking
  for examples that illustrated how persisting decisions alongside
  schema changes was helpful. I think this probably illustrates the
  idea." The case is the owner's observation; its account of what
  happened is the assistant's (Claude, in this session), from the
  filing.
---

# CASE-453: A proposed scheme merge that the record had already rejected, caught at filing by the decision that rejected it

## What happened

- **2026-11-21.** [ADR-115](../decisions.d/ADR-115.md) adds the RETRO scheme beside POSTMORTEM at the
  owner's request, and rejects the alternative "Keep one scheme and add a
  kind field": "One scheme, two meanings, and the index would mix
  incidents with routine reviews. The owner asked for two schemes." The
  rejection is recorded in the decision that made the schema change.
- **2026-12-05.** A, in the exchange "Consolidate Luria Config" (A1 §3),
  reads the configuration, finds the two schemes "almost identical", and
  proposes exactly that design: one REVIEW scheme with a closed kind
  vocabulary, the differences expressed with `required_when`. A cites no
  decision on the question.
- **The same day.** Filing the exchange, the assistant searched the
  record's decisions for the ideas it states (the read-and-file skill,
  step 2) and found [ADR-115](../decisions.d/ADR-115.md)'s rejected alternative. The proposal was filed
  as [LEAD-374](../leads.d/LEAD-374.md), which sets A's case beside [ADR-115](../decisions.d/ADR-115.md)'s reasons and asks
  whether a kind with its own index answers them.

## What it shows

The schema alone (two schemes, nearly identical) invites the merge; the
decision says why it was not made, and who asked. Because the decision is
a typed, citable entry the schema change cites, a later proposal could be
checked against its reasons and the proposal recast as a question those
reasons must answer.

## What it does not show

- The decision did not stop the proposal: A, reading the repository,
  missed it. It did its work only because a filing step searches the
  decisions. A record whose decisions are kept but not searched would not
  have caught it.
- One case, and the reasons caught may be outweighed: the lead leaves the
  merge open.
- Whether argumentation-governed or performance-gated schema evolution
  would have caught it too: a system that keeps the rationale with the
  change (DILIGENT keeps decisions with reasons) might have.

## Note of 2026-12-05: Jayshree et al., read

Jayshree, Sharma, Agrawal and Jiang, "Causal Claim-to-Trust Graph" (2026), read in full ([THEORY-2476](../theory.d/THEORY-2476.md); [NOTE-2449](../notes.d/NOTE-2449.md)). It is a parallel from agent supervision, filed with no edge. Two of its findings have counterparts in this case.

- **Where the gain shows.** In the paper, a recorded cause applied by a rule changed the supervisor's oversight decisions and left task success where it was. Here the recorded decision changed what was filed: a lead to weigh, not a recommendation. A's audit itself was unchanged.
- **How it fails.** The paper's supervisors most often misread missing context, a failure whose cause is something absent from the record they are given. A's proposal failed the same way: [ADR-115](../decisions.d/ADR-115.md) was absent from what A had read. What caught it was a step that looked for the decision, the filing's search, not the decision's mere existence.

The paper's own limit applies: its gain needed the cause to be known, and a misread cause did harm. The wording is the assistant's (Claude, in this session).
