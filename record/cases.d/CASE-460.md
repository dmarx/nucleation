---
number: 460
status: Proposed
formerly:
- CASE-tmplu66e
title: 'Vocabulary transfer for biomedical texts in place of more data'
short_label: "Vocabulary transfer"
statement: >-
  Singh, Mosin and Yamshchikov (first posted 2022), as A reports them, give
  a pretrained model a vocabulary built for its downstream biomedical
  dataset, where more data is hard to get, and report gains of up to ten
  percentage points in downstream classification accuracy, with and without
  intermediate masked language modelling, and faster inference; A's two
  turns disagree on whether the vocabulary is replaced or extended
version: 1
standing: documented
kind: reported-study
reported_in:
- LIT-3591
tags:
- representation-learning
- learning-theory
- linguistics
date: '2026-12-05'
line:
- learned-structure
- learning-and-inquiry
summary: >-
  Known from the exchange "Universal Memory Schema Argument" (ChatGPT,
  2026-12-05), unread: A4 §3 offers it as "Another very likely candidate"
  for the paper the owner half-remembered at U4; A5 §4.2 uses it as
  substitution for training data. A4 says the vocabulary is replaced, A5
  that it is extended; which is right waits on reading the work. The
  figures are A's report. The wording is A's (ChatGPT, at A4 and A5 of the
  exchange "Universal Memory Schema Argument"); adopting it is the owner's
  call.
---

# CASE-460: Vocabulary transfer for biomedical texts in place of more data

## The case

Vocabulary Transfer for Biomedical Texts: Add Tokens if You Can Not Add
Data (Singh, Mosin and Yamshchikov; arXiv 2208.02554). A4 §3: "The authors
investigate replacing a pretrained model's vocabulary with one specifically
constructed for its downstream medical dataset. They report improvements of
up to ten percentage points in downstream classification accuracy." On the
MeDAL abbreviation-disambiguation dataset, "Vocabulary adaptation improves
performance both with and without intermediate masked language modeling."
A4 reads it as showing "that **reorganizing existing information can
partially substitute for acquiring additional information.**"

A5 §4.2 describes it differently: they "investigate vocabulary extension
for biomedical transfer learning", and "report improvements in downstream
performance and inference time from the introduction of domain-specific
vocabulary."

## What it can show

That, on A's report, reorganizing the units a model reads raised accuracy
on biomedical tasks where data was scarce. Whether it substitutes for data
in a measured sense, a gain equal to that from a stated amount of added
data, A does not report; the title's "if you can not add data" is the
paper's framing. Replacement and extension are different interventions
(replacement discards the inherited units), so the discrepancy between A4
and A5 matters for what the case shows and must be settled from the work.
