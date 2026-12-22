---
number: 502
status: Open
formerly:
- LEAD-tmpyndan
title: 'Measure the record''s dated notes as events, then decide whether to digest them or move them to objects of their own'
stage: underway
delegation: agent
method:
- empirical
- operationalization
urgency: medium
priority: 30
tags:
- databases
- design-rationale
- software-engineering
date: '2026-12-14'
line:
- records-of-inquiry
- record-as-apparatus
advances:
- QUESTION-552
- CLAIM-1440
- CLAIM-1427
summary: >-
  The owner, on 2026-12-14, of the dated "Note of" sections that accrete on
  entries: "that sounds like a great opportunity to tidy up", then: "before
  actually cleaning this up, let's measure it a bit more. I'm interested to
  characterize the distribution here. what are the reasons a particular
  item has a bunch of notes? are they from near the same date or is it
  spread? does the inter-arrival rate tell us anything? maybe instead of
  "cleaning" this, we could treat it as useful signal and move it to its
  own object(s) on the record. addressing these events would probably also
  make it easier to characterize patterns among them". [CLAIM-1440](../claims.d/CLAIM-1440.md) measured
  the notes at 23 % of CLAIMs' bytes and 30 % of QUESTIONs'. The plan's
  wording is the assistant's (Claude, in this session).
---

<!-- pattern-ok-file: retired-citations SYNTHESIS-026, SYNTHESIS-052 — named as the two entries whose dead pointers the rollback kept fixed, not leaned on -->
# LEAD-502: Measure the record's dated notes as events, then decide whether to digest them or move them to objects of their own

## Why

Of about 14,800 entries, 2,913 carry 6,523 dated notes, with a long tail:
2,599 entries have fewer than five, and about 70 have ten or more ([CLAIM-478](../claims.d/CLAIM-478.md)
has 31). An entry's current standing is then spread across its body and
every note after it. The first proposal was a digest (a "Standing" section
over the notes) piloted on four entries. The owner asked to measure first,
and to consider the notes as signal: events the record could address,
rather than clutter to condense.

## The plan

1. **Characterize the distribution**, by script over staging, every note
   parsed with its entry, scheme, date, heading and body:
   - notes per entry, by scheme and status, and against the entry's age;
   - **burstiness**: for each entry, its notes' dates, the gaps between
     them, and whether they cluster on one day (one filing touching many
     entries) or spread (an entry returned to over time); the inter-arrival
     distribution against a Poisson baseline;
   - **co-occurrence**: notes sharing a date and a heading's source (the
     same reading noted on many entries), so a note can be traced to the
     filing event that wrote it;
   - **kinds**, from the heading and body: a reading's bearing, a
     correction, a ruling, a status reason, a reframing, a recheck,
     commentary; checked by hand on a sample.
2. **Read the high-count entries** (ten notes or more) to say why each
   accreted: a hub that many readings bear on, a contested claim, a line
   under active work, or repeated correction.
3. **Model notes as events.** Sketch what a note would be as an object of
   its own: an event with a date, an author or voice, a kind, a source
   (the reading or ruling that prompted it), and the entries it bears on,
   one event touching many entries. Say what that buys (events addressed by
   code; patterns across events; an entry's page assembled from its
   events) and what it costs (a scheme, migration, links into notes), set
   against the digest and against only folding notes in rendering.
4. **Report and recommend**, before any change: the numbers, the reasons,
   and one of digest, event objects, rendering only, or nothing, with what
   each would need (a decision, a luria change, a sweep).

## Done when

The measurements and the hand-checked sample are in a report on the record
(the script under `scratch/studies/`), with a dated note on [QUESTION-552](../questions.d/QUESTION-552.md) and
[CLAIM-1440](../claims.d/CLAIM-1440.md) saying what they show, and a recommendation put to the owner.
Changing any entry's notes waits on the owner's choice. A digest must meet
[CLAIM-1427](../claims.d/CLAIM-1427.md)'s condition: no later correction may separate what it merges.

## Note of 2026-12-14: first measurements

Plan step 1, by script (`scratch/studies/lead-502/`, whose README holds
the numbers). An entry accretes notes because it is a hub: note count rises
with the number of files citing it (Spearman 0.50). About half of all notes
are fan-out of a filing event that noted many entries at once (619 events
wrote 3,369 notes). Within an entry, notes come in episodes: burstiness is
above a null drawn from the record's own calendar for 87 % of entries with
five or more notes. Still owed: the hand-checked sample of kinds, the
reading of the high-count entries (step 2), the event model (step 3), and
hour-level arrival from git.

## Note of 2026-12-14: the git pass

At the owner's go-ahead ("yes, run the git pass"). A single pass over the
record's full history attributes every note to the commit that first wrote
its heading, 99 % of them to a pull request; the heading's date is the
filing date for 91 % (the rest mostly a day off, by time zone). Events nest:
456 pull requests wrote notes, and within them 3,868 occasions (a pull request
and a heading), 597 of which touch several entries. Grouping by date and
heading alone is 94 % pure against git, and merges separate pull requests
only where a heading is generic ("done"). The code cited in a note's body is
a noisy source key. Details in `scratch/studies/lead-tmpyndan/README.md`.

## Note of 2026-12-14: how attention moves

At the owner's go-ahead ("just do them all"), six studies of activity over
the record's history, beyond the notes: every substantive event, with
commits less than 30 minutes apart treated as one batch. Scripts and full
numbers are in `scratch/studies/lead-tmpyndan/viz/README.md`.

New incoming relations follow Price's linear preference by in-degree
(log-log slope 0.99 ± 0.15). Activity is sublinear and curved: steep at
middling degree, flat at the top.

A pooled Hawkes model with self, neighbour, community and global
channels seems, with a constant baseline, to show attention spreading
along links and through communities. That is mostly the record's daily
rhythm. Once the baseline follows the day's volume, the community and
global channels vanish. Self-excitation survives against both nulls: an
entry touched is likelier to be touched again within hours (half-life
about 8 hours; about 28 % of events). The neighbour channel beats a
time-shift null but not a same-day relabelling. That null itself fits
the model better than the real data, which is not understood yet, so
there is no finding of contagion along links.

Bursts, measured against the day's total, come community by community.
Communities re-detected at four dates keep their large members and churn
in the middle, and the entries that move most are cases, which are
applied across lines. An animated map of the record (AlignedUMAP on snapshots
every ten days, glowing by the fitted intensity) shows it.

For this lead: the dated notes are part of a wider pattern. Attention
returns to an entry within hours and is otherwise set by the day's
volume, so a note is better read as the trace of a session than as a
signal passed between entries. Still owed: why the relabel null fits
better, an age term, and the hand-checked sample of note kinds.

## Note of 2026-12-21: the kinds checked by hand, why entries accrete, and a recommendation

At the owner's "classify the various forms of upkeep so we can be more targeted in our sweeps and potential proposed modifications to the workflow, then perform the sweeps and proceed in service of LEAD-502". The details are in [CASE-tmpupk02](../cases.d/CASE-tmpupk02.md) and `scratch/studies/upkeep-attention/`.

- **Kinds, checked by hand (plan step 1).** A sorter put the 6,677 notes into eleven kinds by heading and opening. Two workers labelled a sample of 154 (14 per kind) blind to it. They agree with the sorter on kind for 89. Asked whether a note is upkeep (it changes nothing about what its entry says or how it stands with the evidence), they put about 42 % of notes as upkeep, weighted by the kinds' counts. By kind: status reports 13 of 14, readings with no relation 11 of 14, readings' bearings 3 of 14, lead runs 2 of 14. The labellers' own kinds settle it better than the sorter's: pointers, access attempts and no-relation readings were upkeep every time; developments and readings' bearings almost never. A lead's run report is upkeep on a claim and content on its lead.
- **Why the high-count entries accreted (plan step 2).** 77 entries carry ten or more notes, 965 in all. By the share of their notes' kinds: 31 are hubs that many readings bear on, 15 are arguments worked over time, 1 is an exchange hub, and 30 are mixed. No entry is high-count from upkeep alone.
- **Notes are one of three writes the record makes onto a cited entry.** Over the history, touches of a claim's file concentrate on cited claims through converse relations (2.53 at matched age), dated notes (2.30) and membership in works and lines (2.25). A touch is no likelier to revise a cited claim ([CLAIM-tmpupk03](../claims.d/CLAIM-tmpupk03.md)). The notes are the only one of the three a filer writes by hand.
- **The event model (plan step 3) already has an object for half the notes.** A reading's THEORY is an event with a date, a source, a voice and the entries it bears on, one reading touching many entries, which is plan step 3's sketch. Readings' bearings and no-relation readings are 42 % of notes. Written on the THEORY, they would cost no new scheme. The entry's page would assemble them from the THEORY's relations, as a view does now from `bears_on`.

**Recommendation (plan step 4).** Event objects, built from what exists rather than a new scheme, and in steps:
1. Started under [ADR-tmpupk01](../decisions.d/ADR-tmpupk01.md) (Proposed), then rolled back: status reports become `status_note`, and no-relation readings become bullets in their THEORY's "Parallels". A bulk sweep took 515 notes off; the note of 2026-12-22 says why it was undone and how the work now proceeds.
2. Next, for the owner's choice: readings' bearings onto the reading too (2,176 notes by the sorter), with each entry's page listing the readings that bear on it. That needs a view for the page and a migration like this one, judged per note.
3. Converse relations and membership, the two writes that concentrate most, derived by luria rather than written onto the target. That is a change to luria and to [ADR-178](../decisions.d/ADR-178.md).

A digest is not recommended. It leaves the touches where they are, and [CLAIM-1427](../claims.d/CLAIM-1427.md)'s condition rules out merging notes a later correction might separate. Still owed from earlier notes: why the relabel null fits better, and an age term.

## Note of 2026-12-22: the sweep rolled back, the notes to come off one document at a time

The owner asked whether the notes the sweep removed had been looked over. Their concern was that some carried content to fold into the entry's prose rather than drop: "Being isolated to a dated note ... signals that it's a candidate to be dropped. We still need to review those candidates".

The review (dmarx/nucleation#1139) read all 515 sections beside their hosts, and found the sweep had lost content:
- 8 sections needed folding into the entry's prose, and 2 restoring;
- 26 bullets needed amending or writing;
- some prose elsewhere still pointed at the deleted sections;
- 4 sections it had marked kept turned out to be carried nowhere.

A mechanical check then found 60 sections whose quotations now appear nowhere in the record, and 17 whose only trace is a one-line mention in the reading's NOTE.

The owner, on 2026-12-22: "I'm increasingly worried that the better approach might be to just rollback the whole removal exercise and do it document-by-document starting with the documents with the most notes first, and then we can do programmatic removals after we have a better idea what we might be leaving on the table by not being more hands on."

**What was done.** The sweep is rolled back (dmarx/nucleation#1142):
- **Undone:** every deleted section is back verbatim, and the status notes, Parallels bullets, acknowledgements and repointed lines the sweep and its review wrote are gone.
- **Kept:** the review's 8 folds, and two pointer fixes in [SYNTHESIS-026](../syntheses.d/SYNTHESIS-026.md) and [SYNTHESIS-052](../syntheses.d/SYNTHESIS-052.md) that were dead before the sweep. The study ([CASE-tmpupk02](../cases.d/CASE-tmpupk02.md), [CLAIM-tmpupk03](../claims.d/CLAIM-tmpupk03.md)), [ADR-tmpupk01](../decisions.d/ADR-tmpupk01.md) (Proposed, its point 4 rewritten) and the briefs are also kept.

**What comes next.** The queue in `scratch/studies/upkeep-attention/note-queue.tsv` ranks the 2,966 documents with dated notes by how many they have, [CLAIM-478](../claims.d/CLAIM-478.md) first with 31. The top 50 hold 690 notes. Each document is read whole and each of its notes decided by hand, with the decision and its reason written down. The sweep's sections keep their ids (`N000` to `N514`, in `deleted-sections.tsv`) with the review's verdicts and the flags of loss, so its review can be picked up again. Removal by script waits until the cases show what it would leave out.

