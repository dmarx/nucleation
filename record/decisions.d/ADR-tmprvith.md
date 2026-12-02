---
status: Proposed
title: "A generated line view derives what a line's account need not hold, and a synthesis keeps only the argument"
version: 1
tags:
- record
- mechanism
date: '2026-12-02'
summary: >-
  The owner asked, on 2026-12-02, how a line's SYNTHESIS differs from what
  a query over the entries carrying that line would derive. Much of it is
  derivable: the line's members and their standing, its own accounts and
  its neighbours', coverage, what was filed since the account's last
  revision, integrated components since retired, load-bearing members,
  and open questions with the answers offered. Those parts are also what
  drifts, as [DP-002](../../docs/design-principles.md#dp-2) predicts of a hand-maintained projection. A generated
  line view now derives them (scratch/formal/line_view.py, first run on
  readiness). A synthesis keeps only what the view cannot give:
  - the links its components state in prose and not in a field;
  - how the line's separate chains answer its question;
  - the absences that matter.
  A review that finds a link stated only in prose turns it into a
  relation where a scheme has one. A synthesis is accepted by [DP-004](../../docs/design-principles.md#dp-4)'s
  check, which a view would fail. Reviews are made when an executive
  summary, a manuscript or a filing needs a line, or when the view flags
  one, not as a sweep of every line. Rejected: a periodic review of every
  line; generating syntheses outright; a lint rule failing stale accounts.
---
<!-- inactive-ok-file: ADR-151 CASE-424 CLAIM-1148 CLAIM-1256 CLAIM-1360 SYNTHESIS-009 SYNTHESIS-010 SYNTHESIS-031 SYNTHESIS-122 SYNTHESIS-124 SYNTHESIS-125 — not in force (Proposed or Superseded); the decision this one builds on, and the accounts, claims and case the first application reports -->

# ADR-tmprvith: A generated line view derives what a line's account need not hold, and a synthesis keeps only the argument

## Context

The record's 135 SYNTHESIS entries are its accounts of lines and their
parts. A synthesis states its scope's argument as one argument and adds
nothing of its own ([ADR-084](ADR-084.md), [ADR-151](ADR-151.md)). An executive summary is the
reading of one account for a reader outside the record ([ADR-156](ADR-156.md)).

Polishing twenty-one draft summaries from the exchange "Propose Executive
Summaries" (2026-12-02) found that most accounts lag their lines:

- learned-structure's account reaches about 50 of about 300 in-force
  entries;
- formal-apparatus's leaves about 300 of about 490 outside it;
- rightful-power's maps one dialogue and leaves out about 50 later
  members;
- readiness's lists [CLAIM-632](../claims.d/CLAIM-632.md) as Proposed, though it is Active.

A summary can be faithful to such an account and still not to its line.
None of the 135 accounts is Current, so the owner has not reviewed the
mapping of any.

The owner asked how a line's synthesis differs from what a query over
the entries carrying that `line` would derive. The answer has two halves.

**What a query derives:**
- the members and their standing, warrant and voice;
- the line's accounts, and which account integrates which;
- which in-force members an account integrates, and which none does;
- what was filed after the account was last revised;
- integrated components that have since been retired;
- how many entries rest on each member;
- the open questions, and the answers offered to them.

`docs/argument-lines.md` already derives the chains of support, and
`docs/current-account.md` already reads each component's status live.

**What a query cannot derive:**
- the links components state only in their bodies' prose;
- how the line's separate chains, often dozens, together answer its
  question;
- which absent links matter.

The derivable half is what drifts. [DP-002](../../docs/design-principles.md#dp-2) says a hand-maintained
projection of a source of truth drifts, and these accounts did. The
underivable half changes only when the argument does.

## Decision

- **A generated line view.** `scratch/formal/line_view.py <line>` derives
  the following for one line, from frontmatter alone:
  - **The line's own accounts:** those filed first under the line that
    no other account on the line integrates. When there is more than one,
    it says that none unites them.
  - **The line's neighbours:** cross-line and exchange accounts that
    touch the line.
  - **Retired accounts.**
  - **Members**, by scheme and standing.
  - **Coverage by the line's own account:** which in-force members it
    leaves out, most relied on first. It also marks which of those a
    neighbouring account holds, and which were filed after the account's
    last revision.
  - **Integrated components since retired.**
  - **Load-bearing members**, with whether the account integrates them.
  - **Open questions**, with the answers offered to them.

  It decides nothing and writes no entry. Its tests are in
  `scratch/formal/test_line_view.py`. They were fired once by sabotage:
  with coverage counted over every account touching the line, the
  coverage test fails.
- **A synthesis keeps only the argument.** It states:
  - the links its components make in prose;
  - how the line's chains answer the scope's question, in the order its
    steps depend on each other;
  - what is not stated on the record that a reader would expect.

  It does not restate membership, standing or coverage, which the view
  gives. This sharpens [ADR-151](ADR-151.md)'s integration rule: what is not argument
  is the view's.
- **A review turns prose links into relations.** When a review finds a
  link stated only in a component's prose, it writes the relation where
  a scheme has one: `answers`, `bears_on`, `complements`,
  `corroborates`, or an ARG for support. The next view then shows it, and
  the hand-kept part shrinks. Changing an entry's relations follows the
  usual rules: a held entry's change waits on the owner.
- **Acceptance by a check a view would fail.** A synthesis is accepted
  by [DP-004](../../docs/design-principles.md#dp-4)'s check for syntheses: delete a step, and a later step loses
  its footing. A list of components passes "names every member" but
  fails this. A synthesis whose content the view already gives is a view
  and is not hand-kept.
- **Reviews on demand.** A line's account is reviewed when:
  - an executive summary of it is written, in the same pull request, as
    [ADR-156](ADR-156.md) implies;
  - a manuscript chapter needs it;
  - a filing advances it ([ADR-151](ADR-151.md));
  - or the view flags it: more than one account of the line, or under
    half of its in-force members in its account.

  The periodic sweep of [ADR-078](ADR-078.md) continues for its two arms, claims that
  are accounts and integrations held in parts. Its coverage question is
  answered by the view.

## Alternatives considered

- **Review every line periodically, by hand.** This is the status quo
  for coverage. It costs a full reading of each line per round, and the
  next filings make the account partial again within days: readiness
  had 12 in-force members filed since its account's last revision, nine
  days earlier. It also puts the owner's review on 24 moving targets, so
  none has become Current.
- **Generate the synthesis outright.** This would end the drift, but it
  loses what the view cannot give: the prose links, the arrangement and
  the absences. That is what a reader of a summary or a manuscript
  needs. A generated synthesis would be the counterfeit [DP-004](../../docs/design-principles.md#dp-4) warns of:
  the shape of an account without the argument.
- **A lint rule that fails a stale account.** This would walk the norm
  up a rung ([DP-003](../../docs/design-principles.md#dp-3)). But staleness is the normal state between filings
  and reviews, and a red check on every unrelated pull request would
  block work to protect a narrative artifact. A warning in the generated
  view does the job until a rule earns its place.

## Consequences

- **The first application is in this decision's pull request:** the
  view of readiness, at `scratch/line-views/readiness.md`. It shows:
  - **Two accounts of the line, and none unites them:** [SYNTHESIS-031](../syntheses.d/SYNTHESIS-031.md),
    the line's account, and [SYNTHESIS-124](../syntheses.d/SYNTHESIS-124.md), the drills and use-based
    budgets account. The polisher of readiness's summary found this by
    reading.
  - **Retired accounts:** [SYNTHESIS-009](../syntheses.d/SYNTHESIS-009.md) and [SYNTHESIS-010](../syntheses.d/SYNTHESIS-010.md).
  - **Neighbouring accounts:** four, among them two exchange accounts
    ([SYNTHESIS-122](../syntheses.d/SYNTHESIS-122.md), [SYNTHESIS-125](../syntheses.d/SYNTHESIS-125.md)).
  - **Coverage:** 155 members and 79 in force. 41 are in the line's
    account. 38 are not, of which 7 are in a neighbouring account and
    12 were filed since 2026-11-23. The most relied on of the 38 is
    [CLAIM-1157](../claims.d/CLAIM-1157.md) (4 rest on it).
  - **Load-bearing members outside the account:** [CLAIM-1360](../claims.d/CLAIM-1360.md), [CASE-424](../cases.d/CASE-424.md),
    [CLAIM-1148](../claims.d/CLAIM-1148.md), [CLAIM-1256](../claims.d/CLAIM-1256.md) and [CLAIM-1575](../claims.d/CLAIM-1575.md).

  A review of readiness would start from this list.
- **Follow-up tooling.** The view is a script for now. Making it a
  generated page per line (`docs/lines/<line>.md`) is a `luria index`
  template or a luria feature, and a separate unit. A run reads every
  entry's frontmatter, about 13 seconds on this record. A page per line
  would load once and render all lines.
- **The synthesis-review skill changes when this is adopted.** Its first
  stage starts from the line view. Its fourth stage adds the conversion
  of prose links into relations and the [DP-004](../../docs/design-principles.md#dp-4) acceptance check.
- **The twenty-one polished summaries** in the workshop pull request are
  made EXECs line by line, each with its line's review, starting from
  its view.
- **What it costs:** one more tool to keep working, and a habit, which
  reviews must keep: writing relations where they used to write only
  prose.
