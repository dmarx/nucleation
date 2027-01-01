---
number: 404
status: Open
formerly:
- LEAD-tmpx11vu
title: 'Read the tokenizer priority papers to tell apart input-dependent segmentation, vocabulary revision in training and restructuring after capability gains'
short_label: "Read tokenizer papers"
version: 1
stage: idea
method:
- reading
tags:
- representation-learning
- learning-theory
date: '2026-12-05'
line:
- learned-structure
- learning-and-inquiry
advances:
- CLAIM-1846
- CLAIM-1847
- CLAIM-1848
- CLAIM-1611
blocked_on: >-
  The works are not yet registered, and a delegated reading waits on the
  owner's go-ahead.
summary: >-
  A3 §9 of the exchange "Universal Memory Schema Argument" (ChatGPT,
  2026-12-05) names six papers "to investigate in depth and integrate
  into the repository"; one, Xu et al. (2020), is held and read. This
  lead reads the other five, with A3 §4's three mechanisms as what the
  reading must tell apart. The list and the three mechanisms are A's; the
  lead's questions are the assistant's (Claude, in this session). The
  wording is A's (ChatGPT, at A3 of the exchange "Universal Memory Schema
  Argument"); adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations ARG-278 — Proposed; the owner's thesis, the developmental claim and the route whose step 2 the reading would test -->

# LEAD-404: Read the tokenizer priority papers to tell apart input-dependent segmentation, vocabulary revision in training and restructuring after capability gains

## What it would do

A3 §9: "If I were selecting six papers to investigate in depth and
integrate into the repository, I would prioritize these". The table's
titles are lost in the transcript; its closing links give them in order:
Xu et al. (2020), Rajaraman et al. (2024), Hiraoka et al. (2021), Schmidt
et al. (2024), Dynamic Chunking / H-Net, Ellis et al., DreamCoder. Xu et
al. is held and read ([LIT-1309](../literature.d/LIT-1309.md); [THEORY-846](../theory.d/THEORY-846.md)). Read the other five:

| paper (A's label) | A's stated contribution | what the reading must settle |
|---|---|---|
| Rajaraman, Jiao & Ramchandran 2024, transformers under Markov data | "Tokenization reorganizes predictive computation" | whether it gives a tokenizer instance of [CLAIM-455](../claims.d/CLAIM-455.md): information-equivalent inputs that a bounded learner uses differently |
| Hiraoka et al. 2021, joint optimization with the downstream model | "Task-relative and model-relative tokenization" | whether the best tokenization differs by task with the model fixed, or by model with the task fixed |
| Schmidt et al. 2024, more than compression | "Compression is insufficient as an optimization criterion" | [CLAIM-1848](../claims.d/CLAIM-1848.md)'s evidence: whether model and training budget are held fixed |
| H-Net (dynamic chunking, 2025) | "Learned representational hierarchies" | which of the three mechanisms below it is |
| Ellis et al., DreamCoder | "Co-development of representational language and capability" | which mechanism, and whether its library is revised (entries dropped or split) or only grown |

## The three mechanisms it must tell apart

A3 §4: "Dynamic segmentation alone does not establish the full
developmental thesis. Input-dependent segmentation, vocabulary revision
during training, and persistent restructuring in response to newly
acquired capabilities are distinct mechanisms."

1. **Input-dependent segmentation:** the boundaries vary with the input
   under fixed parameters. Not development.
2. **Vocabulary revision during training:** the primitives change on a
   schedule (A3 names a vocabulary curriculum).
3. **Restructuring after capability gains:** the primitives change
   because, and after, the model acquired a capability that makes other
   primitives better. Only this is the tokenizer counterpart of
   [CLAIM-1611](../claims.d/CLAIM-1611.md)'s fourth part and of [ARG-278](../arguments.d/ARG-278.md)'s step 2, that requirements
   develop through use.

For each paper, the reading says which mechanism it shows, and for
mechanism 3 whether the change was caused by the capability or only
followed it. A finding of mechanism 3 would bear on [ARG-278](../arguments.d/ARG-278.md)'s step 2 and
on [CLAIM-1639](../claims.d/CLAIM-1639.md) in a second substrate; finding only 1 and 2 would leave
the developmental part of the owner's reading ([CLAIM-1846](../claims.d/CLAIM-1846.md)), which
A's reading ([CLAIM-1847](../claims.d/CLAIM-1847.md)) does not carry, without outside support.

## Done when

Each of the five is registered, read with a NOTE, and its finding
filed as a THEORY where it holds one; each reading names the mechanism.
