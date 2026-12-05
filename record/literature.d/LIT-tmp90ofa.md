---
status: Active
status_note: >-
  read 2026-12-05 ([NOTE-tmpgu2hc](../notes.d/NOTE-tmpgu2hc.md)) from arXiv 2612.04824v1; worth reading
  as a controlled test of whether recording why each failure happened
  improves an agent supervisor's trust updates over recording only that
  it failed, with the answer that the record helps unevenly alone and
  decisively when an explicit rule applies it ([THEORY-tmpwzios](../theory.d/THEORY-tmpwzios.md))
title: 'Causal Claim-to-Trust Graph: Calibrating Long-Horizon Trust from Claim-Level Failure Provenance'
version: 1
history:
- version: 1
  date: '2026-12-05'
  note: >-
    Filed and read the same day, at the owner's request of 2026-12-05
    ("go ahead, file and read it"), after the owner pointed to it as
    concurrent work bearing on whether recorded provenance of schema
    changes helps (QUESTION-458). Identifier, title, authors and date
    from the arXiv abstract page; the arXiv API was rate-limited and was
    not retried. Read in full from the arXiv PDF v1 by the lead
    (NOTE-tmpgu2hc). Not held on the record or in any open pull request.
tags:
- causality
- design-rationale
- anthology-candidate
date: '2026-12-05'
published: '2026-12-03'
arxiv: '2612.04824'
first_author: 'Jayshree'
keywords:
- 'trust calibration'
- 'multi-agent systems'
- 'failure provenance'
- 'causal attribution'
- 'LLM supervision'
implementations: []
summary: >-
  Jayshree, Sharma, Agrawal and Jiang (2026), arXiv:2612.04824 (cs.AI),
  carrying an AAAI notice. A supervisor LLM keeps trust in specialist
  subagents across episodes. On CausalTrustBench (200 base tasks, each
  failed four ways with matched outcomes: missing context, tool failure,
  out-of-specialty routing, persistent reasoning weakness), outcome-only
  memory over-penalizes transient failures and under-reacts to persistent
  ones. A claim-level graph that records each failure's cause improves
  regret and under-distrust over outcome memory but does not consistently
  beat skill-conditioned memory; an explicit update rule driven by the
  true cause cuts regret about sixfold relative to the graph alone, and
  with an inferred cause keeps part of the gain. Task success does not
  change: the benefit is in oversight decisions.
---

# LIT-tmp90ofa: Causal Claim-to-Trust Graph: Calibrating Long-Horizon Trust from Claim-Level Failure Provenance

Jayshree, Sharma, Agrawal and Jiang (2026), arXiv:2612.04824.

## Key takeaways

- The same observed failure calls for different trust updates depending on
  its cause. Outcome-only memory cannot tell them apart, and is miscalibrated
  in both directions.
- A recorded cause, handed to the model, is used unevenly. Applied by an
  explicit rule, it does most of the work: the record buys the
  distinction, and the rule turns it into the right magnitude.
- Recording lineage alone (parent links) made almost no difference.
- The gain is in oversight decisions, not task accuracy.

## Standing in the record

Filed as concurrent work on the second half of [QUESTION-458](../questions.d/QUESTION-458.md), whether
coupling a change to its recorded reason and to executable checks does work.
It is a parallel from agent supervision, not a study of schema evolution.
