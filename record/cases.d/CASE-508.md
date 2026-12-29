---
number: 508
status: Active
formerly:
- CASE-tmpysroz
title: simple-substrate steps a blocking check down to advisory
short_label: "Advisory label check"
version: 1
standing: documented
kind: specimen
tags:
- design-rationale
- software-engineering
date: '2026-12-17'
illustrates:
- CLAIM-2040
line:
- records-of-inquiry
- self-correction
summary: >-
  In December 2026 simple-substrate's project record moved norms up the
  ladder of compilation (a module map from prose to a guard test, checks
  from a profile file to entries with standing) and, the same day, moved
  one down: a blocking check that every entry carry a label became
  advisory, because labels are optional and the check had treated one as
  an invariant. Relayed from that record's OBS-029; the wording is the
  assistant's (Claude, in this session).
---

<!-- pattern-ok-file: retired-citations CLAIM-2040 — Proposed; the claim the case illustrates -->

# CASE-508: simple-substrate steps a blocking check down to advisory

## The case

simple-substrate (github.com/dmarx/simple-substrate, main at commit
99ebeda85d4d828a86d3a702e94bb3a8c580b5e6) keeps its norms at several
levels: habit, convention, an entry with standing, a generated artifact,
an advisory check, a blocking check. In the same stretch of work:

- **Climbs.** The handoff document's map of modules went from prose to a
  test that fails when a module is missing from it. The record's checks
  went from a list in a profile file to entries with status, adoption
  basis and grounds for standing down ([CASE-506](CASE-506.md)).
- **A descent.** A check that every entry carry a display label blocked
  contributions. Labels in that record are optional data, and an entry
  without one is displayed by a configured fallback. The check was
  stepped down to advisory, which keeps the nudge and stops the block.
  The ground recorded was that the check enforced, as an invariant,
  something the record's own grammar left optional.

A standing-down there must record its grounds; adoption needs an
adoption basis.

## What it can show

That a record working the ladder deliberately meets both directions within
one day: a norm can sit too high as well as too low. It does not show
what evidence should prompt a descent in general; the ground here was a
mismatch between the check and the grammar, found by reasoning, not a
count of workarounds. One record, one day: it illustrates [CLAIM-2040](../claims.d/CLAIM-2040.md)
and bears none of its weight.
