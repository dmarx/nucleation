---
number: 564
status: Open
formerly:
- QUESTION-tmpicnor
title: "Is migrating a record's grammar a transition whose least peak cost exceeds what holding the grammar costs, so that an effort budget set by use loses migrations?"
short_label: "Is schema change costly?"
version: 1
tags:
- design-rationale
- operations-research
date: '2026-12-02'
line:
- record-as-apparatus
- realizability
summary: >-
  A10 of the exchange "Propose Executive Summaries" (ChatGPT, 2026-11-30)
  maps "Holding versus transition costs" onto Luria as "Maintaining a schema
  versus migrating to a different one", and lists "Grammar migration as a
  resource-bounded transition" ([CLAIM-571](../claims.d/CLAIM-571.md), [CLAIM-569](../claims.d/CLAIM-569.md), [CASE-253](../cases.d/CASE-253.md)) for "QUESTION
  or experimental LEAD". No entry states it: [CLAIM-666](../claims.d/CLAIM-666.md) and [CASE-253](../cases.d/CASE-253.md) judge a
  migration by what it preserves, not by what crossing it costs. The
  wording of the mapping is A's (ChatGPT, at A10 of the exchange "Propose
  Executive Summaries"); the question's form, applying [CLAIM-577](../claims.d/CLAIM-577.md) to the
  grammar, is the assistant's (Claude, in this session); adopting it is the
  owner's call.
---

<!-- pattern-ok-file: retired-citations SYNTHESIS-012 — Proposed; the migration claim and study, and the apparatus account, cited for what each says -->

# QUESTION-564: Is migrating a record's grammar a transition whose least peak cost exceeds what holding the grammar costs, so that an effort budget set by use loses migrations?

## Why it is a question

A10's table, "What this batch adds to the Luria inquiry": "Holding versus
transition costs | Maintaining a schema versus migrating to a different
one". Its candidate filings: "Grammar migration as a resource-bounded
transition | [CLAIM-571](../claims.d/CLAIM-571.md), [CLAIM-569](../claims.d/CLAIM-569.md), [CASE-253](../cases.d/CASE-253.md) | QUESTION or experimental
LEAD".

The realizability line holds the pieces in general. [CLAIM-569](../claims.d/CLAIM-569.md): cheap to
keep is not cheap to acquire. [CLAIM-571](../claims.d/CLAIM-571.md): reaching a target can cost more
at its peak than holding either end. [CLAIM-577](../claims.d/CLAIM-577.md): a budget set each period
to the last period's peak spending never rises, so "any transition whose
threshold exceeds the cost of holding the current configuration is lost
after one period spent holding it, unless the budget is raised from
outside". Applied to a record: if the effort the record spends on its
grammar is set by what upkeep has lately cost, a migration whose peak
(rewriting every entry that carries a type, while both forms are live)
exceeds that upkeep is never affordable from inside.

Nothing on the record says whether this holds. [CLAIM-666](../claims.d/CLAIM-666.md) and [CASE-253](../cases.d/CASE-253.md)
judge a migration by what it must preserve. [SYNTHESIS-012](../syntheses.d/SYNTHESIS-012.md) leaves open
whether the grammar's falling rate of change ([CASE-178](../cases.d/CASE-178.md)) is settling or
entrenchment, and notes that counted "in the documents that carry a type"
a revision's cost "grows with the record". This question asks whether that
growth is a peak, a threshold above holding, and whether the record's own
way of budgeting effort would then freeze its grammar ([CLAIM-679](../claims.d/CLAIM-679.md): cutting
slack to need freezes the configuration).

## What would answer it

- From [CASE-300](../cases.d/CASE-300.md)'s census and the git history, the peak effort of each
  grammar revision (entries touched in its pull request, CI time, the
  span during which both forms were live) against the steady cost of
  holding the grammar between revisions.
- Whether revisions were paid from outside the ordinary budget (a sweep
  the owner asked for, a delegated worker): [CLAIM-577](../claims.d/CLAIM-577.md)'s "raised from
  outside".
- An answer of yes would make reconfiguration slack ([TERM-106](../terms.d/TERM-106.md)) a
  requirement on how a governed record is run, and a candidate
  explanation for [CASE-178](../cases.d/CASE-178.md) beside settling; no, if migrations cost no
  more at peak than upkeep, or if luria's tooling flattens the peak.

## Note of 2026-12-05: the exchange "Universal Memory Schema Argument", A3 §8

**An additive form beside the peak.** A3 §8, extending the owner's
memory-schema thesis to tokenizers, proposes a transition cost:
J_transition(T, T′) = J(T′; D′, b′) + μA(T, T′), "where \(A\) captures the
amendment cost associated with moving from the previous organization to a
new one", because "A new tokenizer might be preferable in isolation but
costly to adopt because the model's acquired capabilities are already
organized around its existing vocabulary. Optimal representation selection
thus becomes a **path-dependent developmental problem**, not merely static
optimization."

This question uses [CLAIM-571](../claims.d/CLAIM-571.md)'s form instead: the cost of reaching a target
is the least, over admissible paths, of the peak requirement along the
path. The two differ. A's is additive and path-free: a one-off amendment
charge added to the new organization's running cost, the same whichever
way the move is made. [CLAIM-571](../claims.d/CLAIM-571.md)'s is a peak along a path, so it can
exceed both endpoints' holding costs, which is what makes this question's
budget rule lose migrations ([CLAIM-577](../claims.d/CLAIM-577.md)). A's "path-dependent" is earned
only by the peak form: under a sum, any affordable A(T, T′) is paid once
and the budget rule never binds. [CASE-438](../cases.d/CASE-438.md)'s migration needing a third
class at the peak (B* = 3 against 2) is a peak, which A's sum would
miss. For this question the peak form is the one that matters; A's form
fits a budget that pays for migrations from outside ([CLAIM-577](../claims.d/CLAIM-577.md)'s
"raised from outside"). The comparison is the assistant's (Claude, in
this session); the quotations are A's. No status change.

## Note of 2026-12-13: Nystrom, Crafting Interpreters, read

Crafting Interpreters ([LIT-4172](../literature.d/LIT-4172.md), [NOTE-2566](../notes.d/NOTE-2566.md)) reports how
programming languages treat their grammars: syntax "Once added, you can
never take it away, so languages tend to sweeten with time" (ch. 9 Design
Note); jlox keeps `print` so that earlier examples still run; languages
that erred patched by addition (strict mode, `nonlocal`); and a real
migration happens by starting a new language. The ch. 28 Design Note puts
the cost on the users' side, a "novelty budget" for what they must
relearn. That is consistent with the question's freeze but explains it by
compatibility with existing programs and users, not by a budget set from
use. A parallel, not evidence.
