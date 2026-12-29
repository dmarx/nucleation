---
number: 507
status: Active
formerly:
- CASE-tmpnkam0
title: "simple-substrate's verification CI, with its run record still missing"
short_label: "CI without run records"
version: 1
standing: documented
kind: specimen
tags:
- epistemology
- philosophy-of-science
- software-engineering
date: '2026-12-17'
illustrates:
- CLAIM-342
bears_on:
- QUESTION-285
- QUESTION-097
line:
- distributed-agency
- record-as-apparatus
summary: >-
  simple-substrate's continuous integration verifies every contribution to
  its project record, and the provider's run record measures how long each
  step took; nothing kept those measurements past the logs' expiry, and a
  decision of December 2026 adds a telemetry record to keep them, with
  admission keyed to the provider's identifiers. The rungs of [QUESTION-285](../questions.d/QUESTION-285.md)
  are present or missing separately in it, the stable record being the one
  missing. Relayed from that record's OBS-031; the wording is the
  assistant's (Claude, in this session).
---

# CASE-507: simple-substrate's verification CI, with its run record still missing

## The case

simple-substrate (github.com/dmarx/simple-substrate, main at commit
99ebeda85d4d828a86d3a702e94bb3a8c580b5e6) publishes its project record
only through a CI job that replays each contribution and checks the
result. [QUESTION-285](../questions.d/QUESTION-285.md)'s achievements are each present or missing
separately:

| achievement | in the case |
|---|---|
| relational event | a CI run on a pushed commit |
| measurement | the provider's Actions record of each step's duration and outcome |
| stable record | **missing**: nothing outlives the provider's log retention (its OBS-030) |
| use | the project's workstream WS-013 bounds verification time; its OBS-032 used durations from 16 runs, gathered by hand, to find that verification cost scales with chain length times record size, and a code change cut a 61-step replay from 464 s to 160 s |
| inquiry | its inquiry INQ-001 and decision DEC-010, under which the project record may change what the collector measures |

**Admission.** DEC-010 (Active) has the collector admit an event only under
identities the provider assigns (run, attempt, job, step), refuse a
conflicting payload for an identity already held, and record a correction
as a new event. The project record may revise what is collected; it may
not revise what a run reported. As of commit 99ebeda the collector is
decided, not built.

**Self-test.** Every publication replays the contribution chain from a
trusted base and compares the outcome with what the contributor
submitted. WS-013 may reduce that cost; its scope says no check may be
weakened to do so.

**Observation and intervention.** The telemetry record only observes.
Changes are made by code pull requests, kept apart from filings (its
GL-007), and judged against the telemetry's baseline.

## What it can show

A system in which the stable-record rung is added on purpose, after the
rungs on either side of it existed, so that what it changes about use can
be seen: before it, the scaling finding needed measurements gathered by
hand from a record that expires. It is engineered and small, and the
collector is not yet built, so it shows the rungs' separability and a
design for answerability, not a result. Its admission rule is an instance
of [CLAIM-342](../claims.d/CLAIM-342.md)'s condition: evidence whose arrival does not pass through the
interpretation it tests.
