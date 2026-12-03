---
number: 131
status: Active
formerly:
- CASE-tmp8jhbm
title: 'The graph that asserted an unmade inference'
statement: >-
  The graph that asserted an inference nobody made: filing one claim as
  supporting another made the record's link fixer write that the other
  rested on it, and the record answered by adding a relation
version: 3
history:
- version: 2
  date: '2026-11-07'
  note: >-
    Line nucleating-argument replaced by record-as-apparatus, at the split of that
    line (ADR-082). No other change.
- version: 3
  date: '2026-11-25'
  note: >-
    Gains the line scholarly-publishing (atlas scope 15) under ADR-
    tmpd3ckn: the entry is in that scope's core fiber in the hyperarticle
    atlas v0.3 (scratch/atlas/atlas-v0.3.md), and each atlas scope is
    documented as a line. No other change.
standing: documented
kind: specimen
tags:
- design-rationale
- epistemology
date: '2026-10-22'
line:
- record-as-apparatus
- scholarly-publishing
illustrates:
- CLAIM-181
summary: >-
  The record's own history, as A18 of the exchange of 2026-10-22 read it at
  the owner's prompting (U18): "the pre-existing representation didn't
  merely omit information; it positively misrepresented an inference". It
  is a move the grammar could not hold, caught and answered by amending the
  grammar. Not shown: that such moves are always caught.
---
<!-- inactive-ok-file: CLAIM-181 — Proposed; claims, questions, terms and readings cited as open, nothing here rests on their being settled -->
<!-- inactive-ok-file: ARG-096 CASE-253 CLAIM-666 — filed from the exchange "luria experiment design", Proposed or Deferred; cited in the note of 2026-11-12 -->

# CASE-131: The graph that asserted an unmade inference

## The case

On 2026-10-15, while porting the LEGO material, a claim ([CLAIM-310](../claims.d/CLAIM-310.md)) was
filed with `supports: CLAIM-296`, because it gave evidence for [CLAIM-296](../claims.d/CLAIM-296.md).
`luria link --fix` wrote the converse, `rests_on`, onto [CLAIM-296](../claims.d/CLAIM-296.md). That
said [CLAIM-296](../claims.d/CLAIM-296.md) could not stand without the new claim, which was false:
[CLAIM-296](../claims.d/CLAIM-296.md) had been argued before it existed. The relation was removed
before the merge. [ADR-044](../decisions.d/ADR-044.md) added `corroborates`, for evidence one claim
gives another without the other depending on it, and kept it out of the
`argument` chain. [CLAIM-310](../claims.d/CLAIM-310.md) now corroborates [CLAIM-296](../claims.d/CLAIM-296.md).

## What it shows

The owner, at U18: "when we've encountered representational challenges,
we've generally interpreted those as a symptom of a represntational
weakness of the record and used that opportunity to mature the luria
configuration, featureset, or both." A18 found this the strongest
documented instance: "the pre-existing representation didn't merely omit
information; it positively misrepresented an inference."

So it is the kind of move [CLAIM-181](../claims.d/CLAIM-181.md) says is "either forced into one or
lost", and it was neither: it was forced, noticed because the forcing
produced a false statement, and the grammar was amended. That is the
evidence [CLAIM-419](../claims.d/CLAIM-419.md) rests on. It is also [CLAIM-181](../claims.d/CLAIM-181.md)'s evidence, since
the grammar did force the move before it was amended.

## What it does not show

That forcing is always noticed. This one was noticed because the false
converse was written somewhere visible. A move forced into a shape that
produces nothing false would leave no trace.

## Note of 2026-11-12: the case as the seed of a benchmark, and what a migration should keep, from "luria experiment design"

Every evaluation of governed schema change in the exchange "luria experiment design" (2026-11-10, https://chatgpt.com/share/6af35bfc-35f8-83e9-a63d-d594703eabda) starts from this case,
and A's account of it is accurate: A27, A29 and A39 Study D (start before
[ADR-044](../decisions.d/ADR-044.md), score the semantic property, not the field name); A31 and A39
§5 D5 (three agents who meet the misfit from different sides); A36 E8 (an
object, a representational and a governance failure); and A45 §4, which
writes four versions of it: the relation exists and is misfiled; it is
absent; it is proposed and the acceptance procedure rejects new relations;
and the review procedure has been altered so it no longer catches false
inferred dependencies. [CASE-253](CASE-253.md) gathers the design.

A25 drew a further consequence: "Preserving the original graph exactly
would preserve the false dependency in CASE-131." That is filed as
[CLAIM-666](../claims.d/CLAIM-666.md), with [ARG-096](../arguments.d/ARG-096.md). This case's "What it does not show" is
also A25's methodological point: a schema history "cannot tell us how many
contributions were misclassified or abandoned because they did not fit".

## Note of 2026-11-25: read as an atlas's failed transition, from "Hyper article interpretation"

<!-- inactive-ok-block: CLAIM-1297 ARG-250 CLAIM-1337 — new; the atlas thesis, the argument from this case, the owner's class-stability thesis and the route lead -->
ChatGPT, at A49 of the exchange "Hyper article interpretation"
(2026-11-25), takes this case as "an unusually good persisted example" of
its atlas thesis ([CLAIM-1297](../claims.d/CLAIM-1297.md)): two views of one argument, the
supporting claim's and the supported claim's, described one relation
incompatibly until `corroborates` was added. A's account of the case is
accurate. [ARG-250](../arguments.d/ARG-250.md) holds what the case shows for that thesis, an
existence result for progress by a distinction that restores
compatibility, and not more. A47 counts it among the distinctions that
keep a class stable ([CLAIM-1337](../claims.d/CLAIM-1337.md)), and A61 makes it the first post of
its first blog series, "The Knowledge Graph That Lied" ([LEAD-281](../leads.d/LEAD-281.md)
checks that route against the record's edges). The note is the
assistant's (Claude, in this session). No status change.

## Note of 2026-12-02: read as an individuated representational obstruction, from "Propose Executive Summaries"

A34 §17.5 and A35 §19.5 of the exchange "Propose Executive Summaries"
(ChatGPT, 2026-11-30) use this case as the manuscript's instance of a
developmental mechanism. That mechanism is the owner's at U16: obstructions
are individuated by rate differences, and stabilized responses accumulate
as constraints. A35: "This was not merely a defect in the wording of a
particular entry. It was an inadequacy in the representational arrangement
through which that entry became consequential." It sets out the local
responses that would have left the cause in place: "Participants could
avoid filing certain evidence, explain its intended significance in prose
or manually correct inappropriate consequences. Such responses would leave
the generating relation intact." Then: "An obstruction was recognized at
the level of the organization producing it, rather than exclusively at the
level of its particular manifestation. The response acquired a persistence
exceeding that of the episode motivating it."

The facts A tells agree with the case: a supports relation whose converse
said rests_on, answered by `corroborates` under [ADR-044](../decisions.d/ADR-044.md). The reading adds
one point and is short of another:

- **It adds** that the misfit was a class, not an incident. A35 calls
  it "the generating relation", which is the case's "What it shows" put in
  developmental terms.
- **It is short of** the individuation the exchange's own account asks
  for. A34 §7.3 asks for a relation that "persists across changes in
  particular manifestations". The case records one manifestation, caught
  before merge. The class was inferred from the grammar's shape, not from
  recurrences. So the case shows an obstruction anticipated from one
  instance, not individuated across turnover. Rate differences, which A
  puts at the centre, play no part in it.

Its use as the manuscript's instance of constitutional learning, filed
from the same exchange, is subject to that limit. The wording is the
assistant's (Claude, in this session); adopting it is the owner's call.
