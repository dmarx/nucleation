---
status: Active
title: "A generated line view is the map of a line, an executive summary is written from it with a black-sheep section, and a line no longer needs a synthesis"
version: 5
history:
- version: 2
  date: '2026-12-02'
  note: >-
    Adopted by the owner on 2026-12-02: "adopt the ADR and rewrite the
    summaries from the views". Applied in the same pull request: EXEC's
    `summarizes` is optional in luria.yaml, and the decisions it amends
    (ADR-156, ADR-083, ADR-078, ADR-151) carry history notes pointing here.
    The summaries are rewritten from their lines' views in the workshop
    pull request.
- version: 3
  date: '2026-12-02'
  note: >-
    The black-sheep criterion corrected at the owner's word of
    2026-12-02, after the first twenty summaries. Writers had read
    "does not belong to the line's story" as "is not in my summary's
    narrative", and had treated `line` as single-valued: CLAIM-729 and
    CLAIM-752, two claims on duties, were proposed off
    organizational-normativity, and thirteen pairs of lines each gave
    their shared members to the other. The test is now whether a member
    is about the line's subject, judged by its blurb and questions;
    lines are many-valued; and adding a missing line comes before
    dropping one. The choice of a black-sheep section stands; only its
    criterion was wrong.
- version: 4
  date: '2026-12-02'
  note: >-
    At the owner's word of 2026-12-02, ADR-085 is derived in the view. A
    member's lines implied by ADR-085 (the first line of each entry it
    answers, objects to or bears on, and of each question it refines) are
    shown, and are never black-sheep drops. Proposals are checked
    mechanically by scratch/formal/check_proposals.py, which also finds
    members that the proposals together would leave with no line. The
    rule is ADR-085's; this version only says the view applies it.
- version: 5
  date: '2026-12-02'
  note: >-
    At the owner's word of 2026-12-02: "don't skip held entries. strike
    'changes to held entries wait on the owner' from the new adr". The
    proposals a summary files are `line` edits and relations, on held
    entries as on Proposed ones. The clause was the assistant's
    conservative reading. The record reserves status changes on held
    entries for the owner, and a line or a link is not one. First
    applied in the line hygiene of the eighteen lines, which adds the
    held entries' edits.
tags:
- record
- mechanism
date: '2026-12-02'
summary: >-
  The owner asked on 2026-12-02 how a line's SYNTHESIS differs from what a
  query over the entries carrying that line would give. Then, unconvinced
  that the synthesis layer earns its keep, they asked for an executive
  summary written with the view as its only map, the accounts set aside,
  and with the members that did not belong moved to a "black sheep"
  section with proposals. Two writers who read no account each
  reconstructed a line's argument from the view and the entries. That
  held both on a dense line (readiness) and on the sparsest line large
  enough to need a map (transient-support). On readiness the structure
  matched the one a synthesis-based rewrite had reached. The judgement
  that remained was not what a synthesis supplies. It was membership
  (about 70 of readiness's 155 members tell other lines' stories), how a
  line's halves relate, and the order of the story. The accounts had made
  the membership judgement silently, by leaving members out. So a
  generated line view (scratch/formal/line_view.py) becomes the map of a
  line. An executive summary is written from the view and the entries,
  and carries a black-sheep section whose proposals become line and
  relation fixes. A SYNTHESIS is no longer required per line. It is
  written only where a reading the relations do not carry needs a
  reviewable home of its own; a reading with content of its own is a
  CLAIM. Rejected: periodic review of every line's account; keeping
  syntheses as argument-only accounts with a delete-a-step acceptance
  check; generating syntheses outright; a lint rule failing stale
  accounts. The 135 existing syntheses are kept as they are; retiring
  any is a separate decision.
---
<!-- inactive-ok-file: ADR-151 CLAIM-1581 CLAIM-729 CLAIM-752 — Proposed; the decision this one amends, the claim the rejected check came from, and the two claims the version-3 history names -->

# ADR-tmprvith: A generated line view is the map of a line, an executive summary is written from it with a black-sheep section, and a line no longer needs a synthesis

## Context

The record keeps a SYNTHESIS per line, or per part of one, stating the
scope's argument and adding nothing ([ADR-083](ADR-083.md), [ADR-084](ADR-084.md), [ADR-151](ADR-151.md)). An
executive summary is the reading of one synthesis for a reader outside
the record ([ADR-156](ADR-156.md)).

Polishing twenty-one summary drafts on 2026-12-02 found most accounts
lagging their lines, some badly:

- readiness's account held 41 of its line's 79 in-force members;
- learned-structure's reaches about 50 of about 300;
- formal-apparatus's leaves about 300 of about 490 outside it.

None of the 135 accounts is Current. The owner has not reviewed the
mapping of any.

The owner asked how a line's synthesis differs from a query over the
entries carrying the line. The membership and standing, the line's own
accounts, coverage, what was filed since, load-bearing members and open
questions are all derivable from frontmatter, and they are what drifts,
as [DP-002](../../docs/design-principles.md#dp-2) predicts. The links stated only in prose, the arrangement of
the chains into an answer, and the absences that matter are not
derivable.

A first draft of this decision kept syntheses as argument-only accounts,
accepted by a delete-a-step check. The owner was not convinced, and
asked for a test: write an executive summary with the view as the only
map, the accounts set aside, and move the members that do not belong to
a "black sheep" section with proposals. Two writers ran it. Neither
opened an account, an earlier draft, or the other's work.

- **Readiness** (dense: 86% of members linked to another member). The
  writer reconstructed the argument from the view and about forty
  statements and a dozen bodies. Its five steps match the structure a
  synthesis-based rewrite had reached. About 70 of the 155 members told
  other lines' stories: intelligence, asking under a deadline, the
  query–target game, co-adapting standards, review saturation. Each got
  a proposal: re-line it, link it, or leave it. Three gaps for the record
  surfaced:
  - no distinction between slack and reconfiguration slack;
  - no claim that answers [QUESTION-386](../questions.d/QUESTION-386.md);
  - a finding held only in a note.
- **Transient-support** (the sparsest line large enough to need a map:
  75% linked, 25 members unlinked). The writer reconstructed the argument
  from the view, about 110 frontmatter reads and parts of seven bodies.
  The unlinked members were mostly not black sheep:
  - 21 are replication questions on readings the line's claims argue
    from;
  - three belong to the story and lack only an edge;
  - one is off-topic.

  Four off-topic members sat inside the connected group. So
  connectedness fails as a membership test in both directions. The one
  step an account would have settled was how the line's two halves relate.
  The writer's reading of it is flagged as the summary's likeliest
  error. No factual error was found that an account would have
  prevented.

In both tests the judgement left over was membership, the relation
between halves, and the order of the story. A synthesis does not supply
these. The existing accounts made the membership judgement silently, by
leaving members out, and their coverage figures read as staleness where
much of it is misfiled entries.

## Decision

- **The line view is the map of a line.** `scratch/formal/line_view.py
  <line>` derives, from frontmatter:
  - members by scheme and standing;
  - open questions, root questions first, with the answers offered;
  - load-bearing members, with their warrant;
  - promotion candidates: a Proposed entry five or more rest on,
    [ADR-156](ADR-156.md)'s threshold;
  - members derived but not yet adopted: Proposed with warrant
    demonstrated;
  - the readings the line argues from: THEORY, LIT and NOTE entries a
    member names or that bear on a member question, each with the
    members it touches;
  - possible black sheep;
  - every member with its standing, warrant and role, how many rest on
    it, its relations to other members and readings, and its other
    lines;
  - the existing accounts touching the line.

  It does not show voice, or why an entry is held back. Those are in the
  entries' prose and are read there.
- **Possible black sheep are a reading list, not a verdict.** The view
  flags members whose stored relations mostly point off the line, and
  members with none. On the tests it caught the loose members and those
  missing an edge. It missed off-topic members linked to the core, and
  coherent off-line clusters such as readiness's intelligence entries.
  It also flagged some members that belong. Membership is decided by the
  summary's writer, who reads, as the next point says.
- **An executive summary is written from the view and the entries.** It
  keeps [ADR-156](ADR-156.md)'s sections and voice, and adds a section, "Black sheep".

  **A member is a black sheep only if it is not about the line's
  subject.** The test is the line's blurb and its questions, not the
  summary's narrative. A summary need not tell every member's story, and
  leaving a member out of the narrative says nothing about whether it
  belongs on the line. **`line` holds several values.** A member that is
  also about another line's subject belongs on both, and that is no
  conflict.

  Each black sheep gets what it is, why it is not about the line's
  subject, and a proposal, in this order of preference:
  - add the line it is missing, keeping this one if it is also about
    this line's subject;
  - link it, with which relation to which member;
  - drop this line from it, only when it is not about this line's
    subject at all. Never when that would leave it with no line;
  - merge or retire it;
  - leave it, with a reason.

  **The writer goes through every member the view lists, not only the
  flagged ones.** That is what the flags cannot do, since they miss
  off-topic members linked to the core and coherent off-line clusters.
  The view gives one line per member, with standing, relations and other
  lines, and the writer reads a statement or body where that line is not
  enough. On readiness's 155 members, a full pass took about forty
  statements and a dozen bodies. The summary's experiment notes, or its
  pull request, say that every member was gone through. A black-sheep
  section built from the flags alone is the counterfeit this rule
  excludes ([DP-004](../../docs/design-principles.md#dp-4)).

  **The calls are proposals, reviewed in the summary's pull request.** Two
  writers could judge a member's place differently, so each call is made
  visible before it changes anything. The proposals are filed as changes
  in that pull request: `line` edits and relations, on held entries as
  on Proposed ones. The owner sees each one there.
- **A line no longer needs a synthesis.** An EXEC need not summarize a
  SYNTHESIS. Where a summary rests on a reading the relations do not
  carry, the reading goes in one of two places:
  - a CLAIM, when it has content of its own ([ADR-072](ADR-072.md));
  - a SYNTHESIS of that scope, when it organizes held components and
    needs a reviewable home.

  Transient-support's "the question turned round", which joins its seed
  half to its withdrawal half, is the kind of reading meant.
- **The existing syntheses are kept as they are.** The view lists them.
  Whether to retire, revise or set any Current is a separate decision.

This amends [ADR-156](ADR-156.md): `summarizes` becomes optional, and an EXEC may
carry its line instead. It also amends [ADR-083](ADR-083.md), [ADR-078](ADR-078.md) and [ADR-151](ADR-151.md) where
they require an account per line, a periodic coverage sweep, or a
revision of each line an exchange advanced. [ADR-078](ADR-078.md)'s two other arms,
claims that are accounts and integrations held in parts, are unchanged.

## Alternatives considered

- **Review every line's account periodically, by hand.** This is the
  status quo. Each round costs a full reading of each line. The next
  filings make the account partial again within days: readiness had 12
  in-force members filed in the nine days since its account's last
  revision. And nothing a reader of a summary needs came only from the
  accounts.
- **Keep syntheses as argument-only accounts, accepted by a delete-a-step
  check.** This was this decision's first draft, after [CLAIM-1581](../claims.d/CLAIM-1581.md). The
  check does tell assembly from co-location. But the tests showed the
  argument recoverable from the relations and the entries without an
  account, so the check would guard an artifact the record does not
  need per line.
- **Generate syntheses outright.** That would end the drift. It would
  also produce the shape of an account with none of the judgement, and
  the judgement is the part that matters.
- **Clusters as the membership signal.** Tried. Connected components
  over in-line relations found one giant group plus isolates on both
  lines. Off-topic members join the core by one edge. The view counts
  each member's relations inside and outside the line instead, and still
  leaves the verdict to reading.
- **A lint rule failing stale accounts.** With no account required,
  there is nothing to keep fresh.

## Consequences

- **The demonstration is in this decision's pull request**, in
  `scratch/line-views/`:
  - **the views** of readiness and transient-support;
  - **the two executive summaries** written from the views, with their
    black-sheep sections and experiment notes;
  - **the history**: the readiness account before and after an
    argument-only rewrite, kept to show the alternative this decision
    rejects.

  `scratch/formal/test_line_view.py` holds 14 tests. They were fired by
  sabotage twice: coverage counted over every account, and readings
  counted as off the line. Each sabotage failed a test.
- **`luria.yaml` changes on adoption.** EXEC's `summarizes` becomes
  optional. That is a configuration change, for the owner.
- **The twenty-one polished summaries** in the workshop pull request are
  rewritten from their lines' views, each with a black-sheep section.
  The polishing already done (standing corrected, open items coded)
  carries over.
- **Each summary's black sheep become line hygiene.** Re-lining and
  linking members as summaries are written keeps the lines honest, and
  makes each view a better map for the next summary.
- **Follow-up tooling.** Render the view as a generated page per line
  (`docs/lines/<line>.md`), a `luria index` template or a luria feature.
  A run takes about 13 seconds on this record. A page per line would
  load once and render all lines.
- **What is harder.** A reader has no single prose statement of where a
  line stands except its executive summary. The summary carries more
  weight, and its "Its standing" section must be as careful as an
  account's fidelity check was. How a line's halves relate is the step
  most likely to be wrong, and the summary must say when it is the
  writer's reading.
