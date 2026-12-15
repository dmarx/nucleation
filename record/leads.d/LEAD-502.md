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
