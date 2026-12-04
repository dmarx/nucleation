---
status: Active
title: "The line view is rendered by luria, from the template a work's page uses"
version: 3
history:
- version: 2
  date: '2026-12-04'
  note: >-
    Adopted by the owner on 2026-12-04: "adopt the ADRs, merge the stack".
    ADR-162, whose line view this renders, carries a history note pointing
    here.
- version: 3
  date: '2026-12-04'
  note: >-
    The script is retired at the owner's word of 2026-12-04, "retire the
    script": scratch/formal/line_view.py and its tests are deleted. The
    helpers scratch/formal/check_proposals.py needed (reading the entries,
    ordering codes, ADR-085's implied lines) move to
    scratch/formal/adr085.py with their three tests. The consequence below
    that kept the script is superseded by this note.
tags:
- record
date: '2026-12-04'
summary: >-
  The map of a line ([ADR-162](ADR-162.md)) is a luria view: `views.line`
  renders `record/views.d/line.md.j2` once per term of `lines`, into
  `docs/lines/<line>.md`. A line's page and a work's page are one template,
  `map.md.j2`, keyed on `line` or `works`. It reads relations from either
  side, as luria's chains and lint do, and reliance through the chain from
  luria's own closure. The skills and briefs that ran
  `scratch/formal/line_view.py` now read the page. Rejected: keeping the
  script, keeping two templates, and a template that scans every document.
influenced_by:
- ADR-162
- ADR-104
---

# ADR-tmpuvwt9: The line view is rendered by luria, from the template a work's page uses

## Context

[ADR-162](ADR-162.md) made a generated line view the map of a line and the
source an executive summary is written from. The view was a Python script,
`scratch/formal/line_view.py`. The skills and briefs ran it by hand, and
it read the record its own way. The per-work page (the decision that gives
each work a page, filed with it) moved a work's map into luria's view
machinery. A line's map was left behind, and the owner asked for it to
follow.

Porting it showed the script's reading was weaker than luria's. The script
read only what a document's own file states. luria reads a declared
relation from either side (`held/4`), so a relation stated only on its
converse side counts. In the readiness line, for example, [CLAIM-1288](../claims.d/CLAIM-1288.md)
states that it complements [CLAIM-571](../claims.d/CLAIM-571.md), and `complements` is its own
converse, but the script did not show the relation on [CLAIM-571](../claims.d/CLAIM-571.md). A
template could not read `held/4` either, so the port needed luria to
expose it (luria's decision that a template reads relations from either
side, dmarx/luria#420).

## Decision

- **The view.** `views.line` (`each: lines`) renders `line.md.j2` into
  `docs/lines/<line>.md`, beside `docs/works/<work>.md`.
- **One template.** `line.md.j2` and `work.md.j2` each set `field` and
  include `map.md.j2`. So the two maps cannot drift apart. The map has the
  script's sections:
  - members by standing;
  - open questions with the answers offered;
  - load-bearing members and promotion candidates, counted through the
    chain by luria's reliance closure;
  - members derived but not yet adopted;
  - readings;
  - [ADR-085](ADR-085.md)'s implied lines, for a line only;
  - possible black sheep;
  - every member;
  - the accounts touching a line, for a line only.

  A work's page adds its executive summary, and the open questions its
  members answer or bear on.
- **One reading of the relations.** Every relation on the page is read
  through luria (`inbound`, `outbound`, reference attributes), so the
  converse side counts.
- **The callers read the page.** These now point at the page instead of
  the script:
  - the read-and-file and synthesis-review skills;
  - the summary-from-view, exec-promote and manuscript-outline briefs.

  On a branch, the page is the one the default branch last rendered. A
  worker does not regenerate it ([ADR-054](ADR-054.md)).

## Alternatives considered

- **Keeping the script.** It is a second reading of the record, outside the
  lint and the link fixer, and it misses converse-only statements.
- **Two templates.** A line's map and a work's map ask the same questions
  of a different membership field. Two copies would drift.
- **A template that scans every document** for the relations that land on
  its members. It works without changing luria. But it costs about 6
  seconds of template time per page across 44 pages, and it repeats
  luria's reading of the relations with the converse half missing. That is
  the same defect as the script.

## Consequences

- **Measured on the readiness line.** The page matches the script section
  by section for members, open questions, load-bearing members,
  derived-not-adopted, readings and accounts. It differs only where the
  converse reading adds a relation: one more dependent of [LEAD-226](../leads.d/LEAD-226.md), a
  relation such as [CLAIM-571](../claims.d/CLAIM-571.md)'s `complements` [CLAIM-1288](../claims.d/CLAIM-1288.md) among the members'
  relations, and a black-sheep signal that moves with them ([CLAIM-1542](../claims.d/CLAIM-1542.md)
  leaves the list, [CLAIM-1050](../claims.d/CLAIM-1050.md) joins it).
- **Cost.** A warm page takes 1.4 to 3.9 seconds, and the first about 8,
  including luria's one-off derivations.
- **It needs a luria release with dmarx/luria#420.** The CI pins move to
  that release in this pull request before it merges.
- **The script stays.** `scratch/formal/line_view.py` and its tests are
  kept until the owner retires them. No instruction runs them any more.
- **Pages land on the default branch.** As with every generated view, the
  pages land with CI's generation there. A line's existing EXEC was written
  from the script's view, and its next refresh reads the page.
