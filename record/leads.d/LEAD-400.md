---
number: 400
status: Open
formerly:
- LEAD-tmpatqtg
title: 'Compare parametric, representational and combined adaptation of one pretrained model at matched budgets, with a size control, by what each costs to reach a declared target'
version: 1
stage: idea
delegation: agent
urgency: medium
method:
- empirical
tags:
- learning-theory
- representation-learning
- untried
date: '2026-12-05'
line:
- learning-and-inquiry
- learned-structure
advances:
- CLAIM-1595
- CLAIM-1637
- CLAIM-1839
summary: >-
  A7 §16's Experiment A of the exchange "Universal Memory Schema Argument"
  (ChatGPT, 2026-12-05), "Organizational substitution", with the controls A6
  §13 names. It would test whether changing a model's representational
  organization can stand in for parametric adaptation at a known cost, which
  [CLAIM-1595](../claims.d/CLAIM-1595.md) and [CLAIM-1637](../claims.d/CLAIM-1637.md) hold for an apparatus and the medical tokenizer
  studies A cites suggest without matched budgets. The wording is A's
  (ChatGPT, at A7 of the exchange "Universal Memory Schema Argument");
  adopting it is the owner's call.
---
<!-- inactive-ok-file: CLAIM-1595 CLAIM-1637 — Proposed or Open; the entries this lead would advance or cites -->

# LEAD-400: Compare parametric, representational and combined adaptation of one pretrained model at matched budgets, with a size control, by what each costs to reach a declared target

## Design

A7 §16 (lines 3102-3116 of the exchange): "Compare several adaptation
pathways starting from a common pretrained model."

| Experimental condition | Vocabulary | Adaptation |
|---|---|---|
| Baseline | Original | Standard fine-tuning |
| Parametric adaptation | Original | Additional domain pretraining |
| Representational adaptation | Domain-adapted | Matched embedding and training budget |
| Combined adaptation | Domain-adapted | Additional domain pretraining |
| Size control | Expanded with matched nonspecialized tokens | Matched training |

"The principal outcome should be the data, compute and parameter investment
required to achieve a declared target performance."

A6 §13 (line 1991) adds the controls: "One necessary control would be
to distinguish improvements attributable to the tokenizer from those
attributable to new embeddings, increased parameter counts, additional
training or imported domain knowledge. A second would be to evaluate both
familiar and newly reachable workloads."

## What it would settle and what it would not

It would say whether, and at what cost, a representational change does work
that parametric adaptation would otherwise do, the substitution A reads into
the medical studies (Sachidananda et al. 2021, Singh et al. 2022, MEDVOC,
K-Tokeniser), none of which the record has read. It would not show that the
encompassing organization learned ([CLAIM-1595](../claims.d/CLAIM-1595.md)'s sense). A designer changes
the vocabulary here, which [CLAIM-1738](../claims.d/CLAIM-1738.md) would call installation.

Marked untried: the record has read nothing that runs this design. The
studies A cites compare fewer arms and do not match budgets.
