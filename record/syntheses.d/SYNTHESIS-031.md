---
number: 31
status: Proposed
formerly:
- SYNTHESIS-tmpqw6mz
title: 'Readiness: two accounts meeting at budget rules'
short_label: "Two readiness accounts"
statement: >-
  The readiness line is two accounts, of keeping a rare capability and
  judging its worth and of reaching and paying for configurations under
  budgets, which meet at budget rules, slack and what a reserve costs; they
  are closed by relations and joined by mentions, and no link between them
  that no part states passes the claim test; when transient support can be
  withdrawn, once a third part, is a line of its own
version: 3
history:
- version: 2
  date: '2026-11-10'
  note: >-
    At the split of readiness (ADR-087), the third part, withdrawing
    transient support, became the line transient-support, and its account
    SYNTHESIS-032 became that line's. This account now integrates the
    two remaining parts and CLAIM-602, which keeps readiness. The links to
    the former third part are kept as links across lines, and the counts
    that grounded the split are kept as its record. Version 1 integrated
    all three parts and reported the split as a candidate.
- version: 3
  date: '2026-11-23'
  note: >-
    At the synthesis review of 2026-11-23, coverage: CLAIM-679, an in-
    force entry of the line no account integrated, was added to the part
    account SYNTHESIS-024, whose count under the parts changes from 24 to
    25; its complement CLAIM-587 is in SYNTHESIS-027, a link between the
    parts that CLAIM-679 states, and the section on where they meet says
    so. Nothing is added to `integrates`; the title is unchanged.
defeated_if: >-
  A part account or component misstated or misattributed here; an
  in-force component of the readiness line that neither a part account
  nor this account integrates; or a link between the parts, or across to
  transient-support, stated here that no part account and no component
  states.
tags:
- operations-research
- society-and-governance
- complex-systems
date: '2026-11-10'
line:
- readiness
integrates:
- SYNTHESIS-027
- SYNTHESIS-024
- CLAIM-602
bears_on:
- QUESTION-386
- QUESTION-395
summary: >-
  The account of the readiness line, over the accounts of its two parts:
  keeping and judging a rare capability ([SYNTHESIS-027](SYNTHESIS-027.md)) and reaching
  and paying for configurations ([SYNTHESIS-024](SYNTHESIS-024.md)). They meet at budget
  rules and slack ([CASE-200](../cases.d/CASE-200.md), [CLAIM-577](../claims.d/CLAIM-577.md), [QUESTION-386](../questions.d/QUESTION-386.md)) and at what a reserve
  costs ([CLAIM-569](../claims.d/CLAIM-569.md)). [CLAIM-602](../claims.d/CLAIM-602.md), which moved to transient-support at the
  split, keeps readiness because it bears on [QUESTION-386](../questions.d/QUESTION-386.md), and is
  integrated here. The account adds nothing of its own; its standing is
  its components'.
---
<!-- pattern-ok-file: retired-citations TERM-112, TERM-113 — Proposed; components cited with their standing -->
<!-- pattern-ok-file: retired-citations ARG-053 — Rejected; a component of SYNTHESIS-027, the inference that part rejects -->
<!-- pattern-ok-file: retired-citations SYNTHESIS-009, SYNTHESIS-010 — Superseded; the readiness line's former syntheses, returned to CLAIM-632 and CLAIM-600 -->

# SYNTHESIS-031: Readiness: two accounts meeting at budget rules

*The account of the readiness line ("Readiness and slack", [ADR-073](../decisions.d/ADR-073.md)), over
the accounts of its two parts ([ADR-083](../decisions.d/ADR-083.md)). It integrates every entry whose
`line` includes readiness after the split of 2026-11-10 ([ADR-087](../decisions.d/ADR-087.md)):
49 entries through the parts (50 since [CLAIM-679](../claims.d/CLAIM-679.md) was added on 2026-11-23), and [CLAIM-602](../claims.d/CLAIM-602.md) directly. [SYNTHESIS-009](SYNTHESIS-009.md) and
[SYNTHESIS-010](SYNTHESIS-010.md) also carry the line; both are Superseded by the claims they
returned to ([CLAIM-632](../claims.d/CLAIM-632.md) and [CLAIM-600](../claims.d/CLAIM-600.md), [ADR-084](../decisions.d/ADR-084.md)), and they are not
integrated again. [CLAIM-600](../claims.d/CLAIM-600.md) is now in transient-support.*

## The parts

- **Keeping and judging ([SYNTHESIS-027](SYNTHESIS-027.md)), 25 entries.** Readiness is a
  probability of response to an imposed contingency ([TERM-115](../terms.d/TERM-115.md)), so use
  and cancellation counts do not show waste ([CASE-210](../cases.d/CASE-210.md), [CLAIM-561](../claims.d/CLAIM-561.md),
  [ARG-053](../arguments.d/ARG-053.md) Rejected); a capacity's value depends on the others it works
  with ([CLAIM-587](../claims.d/CLAIM-587.md)); records per capacity bound readiness and do not
  identify it ([CLAIM-632](../claims.d/CLAIM-632.md), Proposed); and a capability kept for rare
  events decays without practice outside operation ([CLAIM-558](../claims.d/CLAIM-558.md)).
- **Reaching and paying ([SYNTHESIS-024](SYNTHESIS-024.md)), 25 entries.** A transition has a
  threshold of its own ([CLAIM-571](../claims.d/CLAIM-571.md)); feasible, reachable and reliably
  reached come apart ([CLAIM-567](../claims.d/CLAIM-567.md)); obstructions have distinct remedies
  ([CLAIM-568](../claims.d/CLAIM-568.md), [CLAIM-556](../claims.d/CLAIM-556.md)); a form costs separately to build, keep and move
  ([CLAIM-569](../claims.d/CLAIM-569.md)); several resources give a frontier ([CLAIM-585](../claims.d/CLAIM-585.md)); and a
  spend-matching budget loses transitions without a sign in output
  ([CLAIM-577](../claims.d/CLAIM-577.md)).
- **[CLAIM-602](../claims.d/CLAIM-602.md)** (the assistant's, demonstrated, Active), first line
  transient-support since the split: supply that does the party's work
  lowers the capacity it keeps. It keeps readiness because it bears on
  [QUESTION-386](../questions.d/QUESTION-386.md) ("Funding that rewards disbursing, or that pays for the
  work rather than for the organization doing it, selects substitution").

Withdrawing transient support, the third part of version 1, is the line
transient-support, with its own account ([SYNTHESIS-032](SYNTHESIS-032.md)).

## Where they meet

Every link here is stated by a component; the part accounts give each
with its words.

- **Budget rules, slack and the funding loop ([SYNTHESIS-027](SYNTHESIS-027.md) with [SYNTHESIS-024](SYNTHESIS-024.md)).**
  [QUESTION-386](../questions.d/QUESTION-386.md) (A's, Open) asks when allocating by observed activity loses
  a rare capability. [CASE-200](../cases.d/CASE-200.md) (Proposed) is "one mechanism for
  [QUESTION-386](../questions.d/QUESTION-386.md)", on a reconfiguration reserve, with [CLAIM-558](../claims.d/CLAIM-558.md)'s decay the
  competence version; [CLAIM-577](../claims.d/CLAIM-577.md) (Active) is the pure case, and
  [QUESTION-394](../questions.d/QUESTION-394.md)'s note names A's simulator as its test. [TERM-106](../terms.d/TERM-106.md) refines
  [TERM-107](../terms.d/TERM-107.md): a reconfiguration reserve is slack measured against output.
- **What a reserve costs ([SYNTHESIS-027](SYNTHESIS-027.md) with [SYNTHESIS-024](SYNTHESIS-024.md)).** [CLAIM-569](../claims.d/CLAIM-569.md) (Active)
  bears on [QUESTION-395](../questions.d/QUESTION-395.md) and [QUESTION-386](../questions.d/QUESTION-386.md), and [CLAIM-632](../claims.d/CLAIM-632.md) cites it for the
  construction cost a waste verdict must not overlook. [CLAIM-572](../claims.d/CLAIM-572.md)
  complements [CLAIM-561](../claims.d/CLAIM-561.md): provisional dispatch is its hedge at o = 0.
- **Cutting the reserve to what holding needs ([SYNTHESIS-024](SYNTHESIS-024.md) with
  [SYNTHESIS-027](SYNTHESIS-027.md); added 2026-11-23).** [CLAIM-679](../claims.d/CLAIM-679.md) (A's, demonstrated,
  Active) rests on [CLAIM-571](../claims.d/CLAIM-571.md) and complements [CLAIM-587](../claims.d/CLAIM-587.md) (in
  [SYNTHESIS-027](SYNTHESIS-027.md)): cutting the resource held toward what holding the
  present configuration requires removes exactly the transitions whose
  threshold lies between the old holding and the new.
Across to transient-support:

- **Disuse and rebuilding ([SYNTHESIS-027](SYNTHESIS-027.md) with [SYNTHESIS-032](SYNTHESIS-032.md)).** [CLAIM-558](../claims.d/CLAIM-558.md) complements
  [CLAIM-602](../claims.d/CLAIM-602.md) and corroborates [CLAIM-600](../claims.d/CLAIM-600.md); [CLAIM-602](../claims.d/CLAIM-602.md) bears on [QUESTION-386](../questions.d/QUESTION-386.md);
  [CLAIM-632](../claims.d/CLAIM-632.md) cites [CLAIM-605](../claims.d/CLAIM-605.md) for a reserve that may be impossible to
  rebuild below a threshold. [CLAIM-597](../claims.d/CLAIM-597.md)'s body says a capacity kept by
  standing supply is "easy to read as waste while it is working".
- **Resource types ([SYNTHESIS-024](SYNTHESIS-024.md) with [SYNTHESIS-032](SYNTHESIS-032.md)).** [CLAIM-601](../claims.d/CLAIM-601.md) uses [TERM-105](../terms.d/TERM-105.md).

## Whether the line falls into parts

The counts below are version 1's, over the three parts, and are the
record of why the line was split. Counting each pair of the 79
components linked by a front-matter relation or a mention in either's
body or summary, there are 163 pairs:

| | [SYNTHESIS-027](SYNTHESIS-027.md) | [SYNTHESIS-024](SYNTHESIS-024.md) | [SYNTHESIS-032](SYNTHESIS-032.md) |
|---|---|---|---|
| [SYNTHESIS-027](SYNTHESIS-027.md) | 50 | 28 | 5 |
| [SYNTHESIS-024](SYNTHESIS-024.md) | | 59 | 1 |
| [SYNTHESIS-032](SYNTHESIS-032.md) | | | 20 |

Of the 28 pairs across [SYNTHESIS-027](SYNTHESIS-027.md) and [SYNTHESIS-024](SYNTHESIS-024.md), 4 are front-matter relations
and 24 are mentions; 16 of the 28 involve a term of [SYNTHESIS-027](SYNTHESIS-027.md) ([TERM-107](../terms.d/TERM-107.md),
[TERM-110](../terms.d/TERM-110.md), [TERM-112](../terms.d/TERM-112.md), [TERM-113](../terms.d/TERM-113.md), [TERM-115](../terms.d/TERM-115.md)) or [CASE-210](../cases.d/CASE-210.md). Counted as
`scratch/formal/line_parts.py` counts, by stored relations only and
directed, 69 of 79 relations fall within a part: [SYNTHESIS-027](SYNTHESIS-027.md) 22 inside, 3 out,
6 in; [SYNTHESIS-024](SYNTHESIS-024.md) 25 inside, 4 out, 2 in; [SYNTHESIS-032](SYNTHESIS-032.md) 22 inside, 3 out, 2 in.
Twenty-one components link to no component at all: eighteen replication
questions in [SYNTHESIS-032](SYNTHESIS-032.md) and [QUESTION-434](../questions.d/QUESTION-434.md), [QUESTION-435](../questions.d/QUESTION-435.md) and [QUESTION-444](../questions.d/QUESTION-444.md) in
[SYNTHESIS-027](SYNTHESIS-027.md). So [SYNTHESIS-032](SYNTHESIS-032.md) is mostly closed by either count, and [SYNTHESIS-027](SYNTHESIS-027.md) and
[SYNTHESIS-024](SYNTHESIS-024.md) are closed by relations and joined by mentions. The line is a
candidate to split ([ADR-083](../decisions.d/ADR-083.md)), the support part most clearly; every
[SYNTHESIS-032](SYNTHESIS-032.md) entry that links to another component already carries
realizability. The owner split it ([ADR-087](../decisions.d/ADR-087.md)): the support part
became transient-support, and keeping and reaching stayed together,
because they share 28 pairs, though mostly mentions, against 5 and 1
with the support part.

## Not stated on the record

Links between the parts, and across to transient-support, tested at this
review by [ADR-075](../decisions.d/ADR-075.md)'s step 5 and not filed:

- **Readiness records and a foreclosed transition** ([SYNTHESIS-027](SYNTHESIS-027.md) with
  [SYNTHESIS-024](SYNTHESIS-024.md)): already inside [CLAIM-632](../claims.d/CLAIM-632.md)'s premise that the records estimate
  every capacity a response needs.
- **When a certification expires** ([SYNTHESIS-027](SYNTHESIS-027.md) with [SYNTHESIS-032](SYNTHESIS-032.md)'s decay): a free
  parameter, the map from a skill's effect size to a capacity's
  probability.
- **A funding loop with a deadline** ([SYNTHESIS-027](SYNTHESIS-027.md) with [SYNTHESIS-032](SYNTHESIS-032.md)): needs a
  premise no component holds, that learning from practice outside
  operation needs capacity already present.
- **A savings buffer as a transition threshold** ([SYNTHESIS-024](SYNTHESIS-024.md) with [SYNTHESIS-032](SYNTHESIS-032.md)):
  equates two resource types [TERM-105](../terms.d/TERM-105.md) keeps apart.
- **Supply rate as maintenance requirement** ([SYNTHESIS-024](SYNTHESIS-024.md) with [SYNTHESIS-032](SYNTHESIS-032.md)):
  a relabelling of [CLAIM-597](../claims.d/CLAIM-597.md)'s formula.
- **The three requirements of a form, each lost by its own mechanism**
  (the two parts and transient-support): a conjunction, and [CLAIM-632](../claims.d/CLAIM-632.md) already names
  construction cost and the threshold against a waste verdict.

## What it does not say

- That the readiness argument applies to any real organization; its
  constructions and models say their organizational readings are
  analogies.
- That keeping and reaching are one inquiry; they are kept in one line
  because they are densely joined by mentions, not because a component
  says they are.
- Anything with standing of its own.

## Note of 2026-12-02: the exchange "Propose Executive Summaries", A10 §2

<!-- pattern-ok-file: retired-citations SYNTHESIS-124 — Proposed; the thematic account this one does not integrate -->

A10 §2 of the exchange "Propose Executive Summaries" (ChatGPT, 2026-11-30)
drafts an executive summary of this line. The draft makes two standing
errors that come from this account, and one that is its own.

- **[SYNTHESIS-124](SYNTHESIS-124.md) is outside this account.** [SYNTHESIS-124](SYNTHESIS-124.md) (2026-11-23,
  lines readiness, realizability and learned-structure) integrates four
  Active readiness claims from after this account's date (2026-11-10):
  [CLAIM-878](../claims.d/CLAIM-878.md) (peak budgets favour provisional dispatch), [CLAIM-1093](../claims.d/CLAIM-1093.md)
  (reserve and redesign are complementary), [CLAIM-1099](../claims.d/CLAIM-1099.md) (redesign lowers
  the reserve, rarely replaces it) and [CLAIM-1180](../claims.d/CLAIM-1180.md) (a shrunk reserve loses
  transitions in (θ′, θ]). Neither this account nor its parts integrate
  [SYNTHESIS-124](SYNTHESIS-124.md). So this account's defeater ("an in-force component of
  the readiness line that neither a part account nor this account
  integrates") now reaches it four times. A10 had to draw on [SYNTHESIS-124](SYNTHESIS-124.md)
  from outside the account, and then called these "partly demonstrated
  but Proposed". The error is A's, since all four are Active.
- **[CLAIM-632](../claims.d/CLAIM-632.md) is given as Proposed.** The part list above says [CLAIM-632](../claims.d/CLAIM-632.md)
  is Proposed. It is Active. A10's draft repeats this ("remains Proposed
  ([CLAIM-632](../claims.d/CLAIM-632.md))"), so the error appears to have been carried over from this
  account.

The revision I would propose is a synthesis review that integrates
[SYNTHESIS-124](SYNTHESIS-124.md) as a third part and corrects [CLAIM-632](../claims.d/CLAIM-632.md)'s standing. It waits
on the owner. Bearing: a note; no change to `integrates`, the title or the
status. The wording is the assistant's (Claude, in this session).
