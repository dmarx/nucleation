---
status: Active
title: 'A lead can be a publication: writing up what the record holds as a bounded work'
version: 2
history:
- version: 2
  date: '2026-12-05'
  note: >-
    Adopted by the owner on 2026-12-05 ("adopt all four ADRs"), answering
    the choices listed on the promotion pull request after its batch
    merged into staging. Status Proposed → Active.
tags:
- record
- taxonomy
date: '2026-12-05'
summary: >-
  At the owner's request of 2026-12-05, `lead-methods` gains `publication`:
  a lead that writes up what the record already holds as a bounded work for
  readers outside it, such as a paper or a standalone note, done with the
  write-manuscript skill ([ADR-143](ADR-143.md)). First applied to the two leads filed
  from A's research shortlist whose items A marked "Publication"
  ([LEAD-tmpuhkp3](../leads.d/LEAD-tmpuhkp3.md), [LEAD-tmpa2fr7](../leads.d/LEAD-tmpa2fr7.md)), which keep `formal` for the checking that
  comes first. The backlog gains a publication page. Rejected: filing
  publication work under `formal`, and keeping it out of the leads, as work
  on a manuscript rather than on the record. The wording is the
  assistant's (Claude, in this session); adopting it is the owner's call.
---

# ADR-tmpyaxqj: A lead can be a publication: writing up what the record holds as a bounded work

## Context

A lead's `method` says what kind of work it is ([ADR-109](ADR-109.md)): reading,
conceptual, formal, empirical, historical or operationalization. A's
research shortlist of 2026-12-04 marked two of its items "Publication":
consolidating the corrective-capacity results into a bounded work, and
presenting a conditional result on memory schemas without waiting for the
general thesis. When their leads were filed, no method fit, and they were
filed as `formal`, which named only the checking. The owner asked on
2026-12-05 for a publication method.

## Decision

- **`publication`** joins `lead-methods`: write up what the record
  already holds as a bounded work for readers outside it, such as a paper,
  an article or a standalone note. The writing follows the write-manuscript
  skill ([ADR-143](ADR-143.md)), which keeps the draft as a view over the record's
  argument in `scratch/manuscripts/`.
- **It is about writing, not finding out.** A publication lead advances the
  entries it presents. The checking a write-up needs first (rederiving,
  rerunning, reading what it must cite) is a second method on the same
  lead, or a lead of its own.
- **First application.** [LEAD-tmpuhkp3](../leads.d/LEAD-tmpuhkp3.md) (the corrective-capacity results)
  and [LEAD-tmpa2fr7](../leads.d/LEAD-tmpa2fr7.md) (the memory-schema result) take `publication` first,
  and keep `formal`. No other Open lead is a write-up; a search of their
  titles for writing words found none.
- **Further application.** At the owner's word of 2026-12-05 ("let's also
  attach publication leads to the items and results where we've
  demonstrated novelty"), six more leads, of two kinds:
  - four of the six bounded papers A's audit puts under "Consolidate and
    publish mature arguments" that had no lead: justificatory stewardship
    ([LEAD-tmphako2](../leads.d/LEAD-tmphako2.md)), constraint as stored work ([LEAD-tmpcr47n](../leads.d/LEAD-tmpcr47n.md)), matched
    performance with divergent readiness ([LEAD-tmpij40b](../leads.d/LEAD-tmpij40b.md)) and the
    non-composition of alignment ([LEAD-tmpieyln](../leads.d/LEAD-tmpieyln.md)). Their novelty has not
    been checked, so each says how it will be: by a lead it presupposes
    or by its own `reading` method;
  - two items whose novelty a reading of their nearest precursors did
    check, with part surviving: [QUESTION-458](../questions.d/QUESTION-458.md)'s first part
    ([LEAD-tmpouiqu](../leads.d/LEAD-tmpouiqu.md)) and the open problems of directed transport
    ([LEAD-tmpbqat8](../leads.d/LEAD-tmpbqat8.md)).
  - at the owner's "file the thinner ones too", three whose check is a
    work or two, or misses the closest precursor: [CLAIM-423](../claims.d/CLAIM-423.md)
    ([LEAD-tmpwolvl](../leads.d/LEAD-tmpwolvl.md)), [CLAIM-537](../claims.d/CLAIM-537.md) with [CLAIM-572](../claims.d/CLAIM-572.md) ([LEAD-tmplo3bm](../leads.d/LEAD-tmplo3bm.md)) and
    [CLAIM-349](../claims.d/CLAIM-349.md) ([LEAD-tmpp2q7w](../leads.d/LEAD-tmpp2q7w.md)). Each reads what the check missed before
    it writes.
- **The backlog** renders a page per method, so `docs/backlog/publication.md`
  appears with no change to the views.

## Alternatives rejected

- **Leave it under `formal`.** That says how the result is checked, not
  that the lead's product is a work for others. The backlog could not list
  what is ready to be written up.
- **Keep publication out of the leads.** Manuscripts are kept as works
  (the `works` vocabulary) and drafted with the write-manuscript skill, so
  a write-up might seem to belong there. But a bounded paper on one result
  is often not one of the record's works, and as a lead it gets a priority
  and a delegation like any other work.

## Consequences

- A publication lead's delegation is judged like any other. Drafting from
  the record is work an agent can do. Choosing a venue, or adopting the
  text, is the owner's, and as with any lead that is not a step of it
  ([ADR-tmpgofzs](ADR-tmpgofzs.md)).
- A publication lead is Done when the draft exists and is filed. What
  becomes of it outside the record is not the lead's.
