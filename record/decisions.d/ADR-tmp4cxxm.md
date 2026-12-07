---
status: Active
title: 'Answered questions, finished leads, skimmed notes and unread works are citable'
version: 1
tags:
- record
- mechanism
date: '2026-12-07'
summary: >-
  The record declares luria's `also_citable` on four schemes: QUESTION
  `Answered`, LEAD `Done`, NOTE `Skimmed`, and LIT `Deferred`, `Unavailable`
  and `Unfetched`. Each is settled without being replaced, so a citation of
  one is sound and wants no `inactive-ok`. The citation warning then reports
  what is replaced or undecided. A Rejected ARG and a Dissolved QUESTION
  stay uncitable: their citations are rare enough to keep acknowledging.
  Rejected: a `settled` (absorbing) list beside it, which
  no consumer needs yet; and writing `inactive-ok` for these citations, as
  now. From the lint review of 2026-12-07 (dmarx/nucleation#1020), its
  option 1, at the owner's choice of 2026-12-07: "citable alone for now".
---

# ADR-tmp4cxxm: Answered questions, finished leads, skimmed notes and unread works are citable

## Context

luria's citation warning treats every status but a scheme's `active` word
as retired. Every citation of such a document wants an `inactive-ok`, and
the warning lists every one that has none. The lint review of 2026-12-07
(dmarx/nucleation#1020) counted 9,321 such sites on staging. About 1,700 of
them cite entries that are settled but not replaced:

- a question that is `Answered`;
- a lead that is `Done`;
- a reading that was `Skimmed`;
- a work registered and not yet read: `Deferred`, `Unavailable` or
  `Unfetched`.

Citing them is how the record says what it already knows, and an excuse
written for each would bury the citations that do need one.

The owner, on [#1020](https://github.com/dmarx/nucleation/issues/1020), proposed a declaration of states "still safely
citable ... without them necessarily being absorbing (e.g. skimmed notes)",
and chose "citable alone for now". luria adds the key, `also_citable`, in
dmarx/luria#430. The `active` word is implied there and refused if listed,
as is the `retires_on` word.

## Decision

1. **The record declares `also_citable`** in `luria.yaml`:

   | Scheme | `active` | `also_citable` |
   |---|---|---|
   | QUESTION | Open | Answered |
   | LEAD | Open | Done |
   | NOTE | Read | Skimmed |
   | LIT | Active | Deferred, Unavailable, Unfetched |

2. **A citation of a document in one of these statuses needs no
   `inactive-ok`.** One written before this decision is stale.
   docs-check's `luria repair` removes the code from the directive, and
   removes the directive when it names nothing else.
3. **A status joins the list by decision**, as a topic joins the closed
   vocabulary. The test is that a current entry can cite a document in that
   status for what it says, without implying that the document is in force.

## Alternatives considered

- **`settled` beside `citable`**, as the owner's note first framed it.
  Settled means absorbing: the status will not change again. The citation
  warning does not need to know that, and `Skimmed` and `Deferred` are not
  absorbing. The lint review's curation entry names the consumers that
  would need it.
- **Writing `inactive-ok` for these citations**, as now. That means about
  1,700 directives that say nothing a reader needs, at a cost that grows
  with every reading.
- **Rejected ARG and Dissolved QUESTION as well.** A Rejected ARG is cited
  to say that a route fails ([ADR-136](ADR-136.md)), which is sound, but its status is a
  verdict against it. The owner, on 2026-12-07: "Rejected ARG and Dissolved
  QUESTION should be rare enough citations that we can continue require
  acknowledgements on those". Each such citation keeps its `inactive-ok`,
  which says why the entry is cited.

## Consequences

- **The first application is this pull request.** It adds the four
  declarations and moves the workflows' luria pin from 1.20.0 to 1.21.1,
  the first release with the key. docs-check's repair then removes the
  stale codes.
- **Measured before the release**, on staging of 2026-12-07 with luria's
  main branch:
  - flagged documents fall from 1,596 to 1,182;
  - flagged sites fall from 9,354 to 7,679;
  - 3,389 directives naming 4,537 codes go stale for the repair.
- **What the warning still reports** is what is replaced or undecided:
  Superseded entries of every scheme, and Proposed claims, theories, ADRs
  and their kin.
