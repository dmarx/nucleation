---
number: 190
status: Superseded
superseded_by:
- ARG-028
formerly:
- CLAIM-tmpkld6a
title: 'Anchoring measures cannot certify drift fell'
statement: >-
  The anchoring measures are computed in the grammar that shapes the
  argument, so by themselves they cannot certify that drift fell: drift must
  also be judged under standards the record did not supply
version: 2
history:
- version: 2
  date: '2026-10-28'
  note: >-
    Moved to ARG-028 under ADR-061: its subject is whether the
    anchoring measures support CLAIM-185 and CLAIM-186, which is a claim
    about support. The argument's premise, the measures, is filed as
    CASE-183, and the objections to CLAIM-185 and CLAIM-186 are now
    the argument's conclusions. The text below is unchanged.
role: counter
warrant: interpretive
tags:
- design-rationale
- epistemology
date: '2026-10-12'
line: nucleating-argument
works:
- from-obstruction-to-reorganization
rests_on:
- CLAIM-181
- CLAIM-264
- CLAIM-266
summary: >-
  An evaluation counter to the persistence and growth-rate claims,
  distinct from [CLAIM-181](CLAIM-181.md). [CLAIM-181](CLAIM-181.md) says the record shapes the argument.
  This says it also shapes the measures. Inbound references per code and
  turns per anchor are counted in the record's own grammar, so by
  [CLAIM-149](CLAIM-149.md) they cannot also certify that what they encourage reduced
  drift. Proposed from the synthesis review.
grounds:
- CASE-071
---
<!-- inactive-ok-file: ARG-028 — Proposed; the argument this claim moved to under ADR-061 -->
<!-- inactive-ok-file: CLAIM-185 CLAIM-186 — Proposed; open, the theses this objection was to and the argument now concludes -->
<!-- inactive-ok-file: CLAIM-206 CLAIM-217 — Proposed; cited in a note of 2026-10-12 as open, for what each holds, not as settled -->

# CLAIM-190: Anchoring measures cannot certify drift fell

## The claim

The nucleating-argument line proposes measures for its claims: inbound
references per code, to tell an anchor from a structure that merely
persists ([QUESTION-038](../questions.d/QUESTION-038.md), [CLAIM-179](CLAIM-179.md)), and turns per filed entry, set against
drift ([CLAIM-186](CLAIM-186.md)). Each is computed in the record's grammar: codes,
relations and statuses.

[CLAIM-149](CLAIM-149.md), on the pragmatic-transport line, says "a probe family that
supplies a transformation's training signal cannot also certify what the
transformation preserves: preservation must be shown under probes that
were not used to train it." The record's grammar is the training signal
for the argument. It rewards coding, linking and announcing changes. A
measure built from the same grammar will register more coding, linking and
announcing, whether or not the argument drifted less by the participants'
own standards. [CLAIM-142](CLAIM-142.md) says observational equivalence is relative to the
probes, and these probes are the record's.

This is distinct from [CLAIM-181](CLAIM-181.md). [CLAIM-181](CLAIM-181.md) is about how the record shapes
what the argument becomes. This is about how the record shapes what its
success looks like.

## What would answer it

Inbound-reference counts and turns per anchor agree with drift judged
blind, by raters using the exchange's own standards, on stretches held out
from the grammar's influence: for example, re-derivations and unannounced
changes of thesis coded before the record existed.

## Note of 2026-10-12: a documented case, and an open dispute about raters

[CASE-071](../cases.d/CASE-071.md), filed in PR [#121](https://github.com/dmarx/nucleation/issues/121), is now a ground of this claim.
Translations picked by a neural metric are rated better by that metric and
its neighbours, and human raters find them no better. It is [CLAIM-149](CLAIM-149.md)'s
point made by selection rather than training. Its limit: it is machine
translation scored for accuracy, not an argument scored for drift. This
claim's remedy, drift "judged blind, by raters using the exchange's own
standards", treats raters as the criterion. That is [CLAIM-217](CLAIM-217.md)'s
position, [CLAIM-206](CLAIM-206.md) holds that human judgements are one probe family
among others, and the dispute is open.

## Note of 2026-10-13: premises re-pointed to their general forms

This claim needed only probe-relative equivalence and the point that training probes cannot certify, not the account of translation it was
filed under. Under [ADR-040](../decisions.d/ADR-040.md) that content is filed separately as [CLAIM-264](CLAIM-264.md) and [CLAIM-266](CLAIM-266.md), in
the formal-apparatus line, and this claim's `rests_on` now names
[CLAIM-264](CLAIM-264.md) and [CLAIM-266](CLAIM-266.md) in place of [CLAIM-142](CLAIM-142.md) and [CLAIM-149](CLAIM-149.md). The body's citations of [CLAIM-142](CLAIM-142.md) and [CLAIM-149](CLAIM-149.md) stand: they
are where the record first argued the point. The change is that setting
pragmatic-transport aside no longer takes this premise with it.

## Note of 2026-10-28: moved to [ARG-028](../arguments.d/ARG-028.md)

Under [ADR-061](../decisions.d/ADR-061.md) a claim that a measure cannot show a thesis is the argument
from the measure to the thesis, with the failing critical question in its
body. This claim is now [ARG-028](../arguments.d/ARG-028.md), from [CASE-183](../cases.d/CASE-183.md) to [CLAIM-185](CLAIM-185.md) and
[CLAIM-186](CLAIM-186.md), form evidence, Proposed, and its title is the answer there to
"Does the measure measure what it is said to?".

## Note of 2026-12-07: out of from-obstruction-to-reorganization, which its successor holds

Re-read at the owner's request under [ADR-tmpwc5v5](../decisions.d/ADR-tmpwc5v5.md) as revised on 2026-12-07 (a
citation of a Superseded entry passes to its successor): the manuscript cites [ARG-028](../arguments.d/ARG-028.md), not this entry (08-results §15, 11-threats); the curation entry of 2026-11-20 names this entry only as the origin of [ARG-028](../arguments.d/ARG-028.md)'s open question. The passage
draws on nothing that [ARG-028](../arguments.d/ARG-028.md) does not hold, and [ARG-028](../arguments.d/ARG-028.md) is a member of from-obstruction-to-reorganization, so
this entry leaves the work. The note is the assistant's (Claude, in this
session).

## Note of 2026-12-07: from-obstruction-to-reorganization restored

At the owner's word of 2026-12-07: "retiring in the status should be
sufficient without modifying field values like this that might be useful
for reconstructing provenance". This entry was a member of from-obstruction-to-reorganization
before it was superseded, so the work is restored to its `works:` as
provenance. The work's page leaves it out by status ([ADR-tmpwc5v5](../decisions.d/ADR-tmpwc5v5.md)). Its
successor remains the in-force member that the work's citations pass to.
The note above that took the work out is left as written. The note is the
assistant's (Claude, in this session).
