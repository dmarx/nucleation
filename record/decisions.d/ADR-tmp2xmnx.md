---
status: Proposed
title: 'Executive summaries'
version: 1
tags:
- record
- taxonomy
date: '2026-11-29'
summary: >-
  A new scheme, EXEC: an executive summary of a line of inquiry or a part
  of one, one per SYNTHESIS, written
  in the record's voice for a reader outside the record (a new
  collaborator, someone the argument is made to, the reader of a
  manuscript compiled from it). In plain prose it says what the line
  asks, where it has got to, its standing, what is open and what would
  move it next. It `summarizes` that scope's account
  (SYNTHESIS); where writing it finds a gap in the account, the gap is
  filled on the record, by an entry the summary cites. Syntheses stay the record's working
  maps, unchanged. The owner asked for it on 2026-11-29, as what the
  synthesis prose should have given a reader and as raw material from
  which manuscripts can be built more directly than from the piecewise
  argument. [DP-005](../../docs/design-principles.md#dp-5) is widened beside it: outputs presume a
  human audience. First application: the organizational-affect line.
  Rejected: rewriting the syntheses to serve both purposes, and a section
  inside each synthesis.
---
<!-- inactive-ok-file: ADR-151 — Proposed; a decision this one builds on or is applied in -->

# ADR-tmp2xmnx: Executive summaries

## Context

The record's syntheses are integrations of a line's components, written
for the record. They cite every component and say how each is used. That
makes them good maps and poor reading. On 2026-11-29 the owner said what
was missing:

> "no private brains doesn't just mean the human needs to accommodate
> their thinking to be external and public. the llm also needs to keep in
> mind that its outputs should presume a human audience … let's think
> about the prose of the synthesis documents, not just the fields and
> their values. I'm looking for like an executive summary of the line of
> inquiry. shit, should we just add a new object called that? I like that
> a lot actually."

And then, deciding against rewriting the syntheses:

> "leave synthesis as they are since you clearly find them useful, and
> we'll add an 'executive summary' object for me, which will also I think
> bring us a big step closer to a compilable manuscript (work)."

## Decision

- **A scheme, EXEC** ("Executive summaries"), in `record/summaries.d/`,
  rendered to `docs/summaries/`. Its fields:
  - `status`, from the synthesis statuses (Current once the owner has
    read it);
  - `line` and `tags`, from the closed vocabularies, and optional
    `works`;
  - `summarizes`, required: the one SYNTHESIS it is the summary of;
  - `bears_on`, the questions it reports as answered or open;
  - `superseded_by`, when the line moves and a new summary replaces it.

  SYNTHESIS gains the derived converse `summarized_by`.
- **What it says.** Five short sections of plain prose, written for a
  reader who has not read the line's entries:
  1. the question;
  2. where it has got to;
  3. its standing;
  4. what is open;
  5. what would move it next.

  It leaves out what can be derived mechanically from git (what moved,
  and when), and what is true of the whole record rather than the line
  (that much of it was developed in dialogue with language models). This
  is not a bar on git as a source: where a commit message or pull request
  says something about the line better than the record does, the summary
  lifts it, and the record should take it in too.

  A closing "Where to read more" gives the codes of the accounts,
  readings and questions. The prose above it cites two kinds of entry
  where it uses them: the record's TERMs, at first use, as [ADR-038](ADR-038.md)
  requires wherever a concept is used in the record's sense; and the
  claims it reports, at the sentence that reports each. A sentence that
  reads as a definition ("a recommendation is a claim on someone else's
  appraisal") is either a TERM's definition or a claim's statement, and
  cites it, so that a reader, or a manuscript compiled from the summary,
  can reach the entry and its standing. It tells the line as one story: what each part
  gives the next, not each part in turn.
- **Voice and reader.** It is written in the record's voice, in the third
  person. The epistemic state it reports is the record's, not any one
  collaborator's, so it never addresses the owner as "you". Its reader is
  outside the record, so it explains rather than presumes the record's
  machinery, gives dates rather than session references, and states
  provenance as that reader needs it (an exploratory dialogue with a
  language model, a published reading). The owner, on 2026-11-29: "the
  content is being written for an external audience: a new collaborator,
  someone we're making the argument to, someone reading a manuscript
  compiled from prose we assembled from items on the record like this
  one.
- **Standing, in the record's words.** The summary says where the line
  stands in the vocabulary the record already settles: the status
  vocabulary's own glosses (Proposed is "offered … on evidence that is
  suggestive rather than settling"), a claim's warrant (demonstrated,
  empirical, interpretive), and status review and load-bearing as
  [ADR-057](ADR-057.md) uses them; not in words of its own such as "firm". It says
  why the line is Proposed: not yet reviewed, awaiting a review, or
  waiting on evidence.
- **Load-bearing entries are promotion candidates.** A Proposed entry
  that five or more entries rest on (luria's `load_bearing`) is one the
  record already argues from. The summary lists the line's load-bearing
  Proposed entries as functionally held and as the first candidates for
  promotion at the next status review. The owner, on 2026-11-29:
  "proposed items that evolve towards load bearing components over time
  should be treated as functionally held by the record and be
  highlighted as candidates for promotion via audit."
- **Gaps it finds are filled on the record.** Writing a summary is a
  good way to find what a line's account lacks: a claim the story needs,
  a concept used in the record's sense with no TERM, a question nobody
  has asked. Filling those gaps is welcome. They are filled as entries,
  not as summary prose: the claim is filed as a claim, the concept as a
  TERM, the question as a QUESTION, in the same pull request as the
  summary, which cites each one. The summary says nothing that lives only
  in its own prose, so that what it adds can be found, argued with and
  given a standing like anything else on the record. The owner, on
  2026-11-29: "it cannot SILENTLY fill gaps. Adding is fine, good even.
  If we find ourselves filling gaps in the account here, we just need to
  make sure those objects are persisted appropriately." This pull request
  is the first application: three TERMs, a claim and a question were
  filed for the first summary.
- **One per synthesis.** An executive summary summarizes exactly one
  SYNTHESIS, and a synthesis has at most one current summary. So it
  follows the synthesis rules rather than adding its own: there is one
  per scope, a line or a part of one, as [ADR-083](ADR-083.md) has it for syntheses,
  and a line's summary may draw on its parts' summaries as the line's
  account integrates its parts' accounts. A summary is written or
  replaced when its synthesis is revised, in the same pull request, so
  the filing that revises a synthesis under [ADR-151](ADR-151.md) revises its summary
  too. A synthesis with no summary yet is not a finding; summaries are
  added as they are wanted. It is Proposed until the owner has read it.
  The owner, on 2026-11-29: "Let's go one per SYNTHESIS instead, or maybe
  use the same guidance we provide for when to file a SYNTHESIS here."
  One per synthesis gives both: the synthesis guidance decides where a
  synthesis exists, and the summary follows it.
- **[DP-005](../../docs/design-principles.md#dp-5) is widened** in the same change. No private brains also runs
  the other way: the assistant's outputs presume a human audience, and
  read the owner's intent where it is not fully articulated. The
  executive summary is its first application.

## Alternatives considered

- **Rewrite the syntheses to serve a reader as well.** Piloted on three
  syntheses in dmarx/nucleation#891 and withdrawn. One document cannot be
  both the complete map and the readable story, and the maps are in use.
- **A section inside each synthesis.** It would sit inside an account
  whose rules forbid adding, and it would be revised on the synthesis's
  schedule, not the reader's.
- **Generate it.** A generated summary restates the components side by
  side, which is the co-location the owner objected to (2026-11-29).

## Consequences

- **The record gets a reader's layer.** Executive summaries are raw
  material for manuscripts, closer to finished prose than the piecewise
  argument. A sequence of them in the order of a `works` entry is close to
  a manuscript's front matter, and the write-manuscript skill can start
  from them.
- **Each filing that moves a line has one more file to write.** The
  read-and-file skill's step 9b gains that step when this is adopted.
- **The first summary is a sample ([DP-007](../../docs/design-principles.md#dp-7)):** [EXEC-tmpp8tyj](../summaries.d/EXEC-tmpp8tyj.md), for
  organizational affect. The other lines get theirs once the owner has
  read it and said what to change.
