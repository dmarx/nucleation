---
number: 2445
status: Proposed
formerly:
- THEORY-tmphg210
promote_when: >-
  A reading of the work confirms that Wallace and colleagues train a model
  to follow lower-privileged instructions only where aligned with higher-
  privileged ones, improving robustness to prompt injection with little
  capability loss. Whether the account is right is not asserted.
title: 'Training a model to rank instructions by source privilege makes it more robust to prompt injection while keeping its capabilities'
short_label: "Privilege cuts injection"
statement: >-
  Wallace and colleagues propose an instruction hierarchy in which system
  messages outrank user messages and both outrank tool outputs and other
  third-party content, and train a model on synthetic data to follow
  lower-privileged instructions only where they are aligned with higher-
  privileged ones and otherwise to ignore them, finding substantially
  greater robustness to prompt injection and jailbreaks, including attack
  types not seen in training, with little loss of general capability
version: 1
tags:
- representation-learning
- self-governance
date: '2026-12-04'
source:
- LIT-3517
summary: >-
  Wallace et al., the instruction hierarchy (2024). The account the record
  expects to draw from the work, attributed at the owner's direction of
  2026-12-04 ("file anticipated readings from here forward. register the
  LITs deferred."). It is stated from the assistant's prior knowledge of
  the work. The work is unread, so the statement is unverified until read,
  and the record may build on it meanwhile: a claim resting on it carries
  its Proposed standing, and is a reason to read the work sooner (the
  owner, 2026-12-02). The wording is the assistant's (Claude, in this
  session); adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1805 — Proposed, Rejected or new; entries this filing cites as open -->

# THEORY-2445: Training a model to rank instructions by source privilege makes it more robust to prompt injection while keeping its capabilities

Wallace et al., the instruction hierarchy (2024).

## The account, as expected

Wallace and colleagues propose an instruction hierarchy in which system messages outrank user messages and both outrank tool outputs and other third-party content, and train a model on synthetic data to follow lower-privileged instructions only where they are aligned with higher-privileged ones and otherwise to ignore them, finding substantially greater robustness to prompt injection and jailbreaks, including attack types not seen in training, with little loss of general capability.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

It is a trained case of differentiated susceptibility: the model stays open to what a tool output says while denying its instructions authority ([CLAIM-1805](../claims.d/CLAIM-1805.md)). Its ranking is by source, a single scale of privilege. [CLAIM-1805](../claims.d/CLAIM-1805.md) separates four susceptibilities a source can have, of which the hierarchy governs one.

## What it does not show

That the work states it, until the work is read; whatever rests on it is as provisional as it is. A ranking by privilege does not separate epistemic warrant from practical authority: a high-privilege instruction is not thereby a reliable assertion.
