# scratch/studies/lead-tmpyndan/README.md: first measurements of the record's dated notes

For LEAD-tmpyndan, plan step 1, over staging on 2026-12-14. Rerun:

    python3 -I scratch/studies/lead-tmpyndan/parse_notes.py record /tmp/notes.csv
    python3 -I scratch/studies/lead-tmpyndan/analyse.py /tmp/notes.csv
    python3 -I scratch/studies/lead-tmpyndan/drivers.py /tmp/notes.csv record
    python3 -m pytest -q scratch/studies/lead-tmpyndan

The outputs are `results-distribution.txt` and `results-drivers.txt`. The
CSV (one row per note) is not committed; it rebuilds in seconds.

## What they show

- **Counts.** 6,523 notes on 2,913 entries. 1,625 entries have one note; 70
  have ten or more (881 notes). CLAIMs carry 45 % of notes, QUESTIONs have
  the highest mean (3.5).
- **Why an entry accretes: it is a hub.** Note count rises with how many
  files cite the entry (Spearman 0.50 over 6,071 CLAIM, QUESTION, TERM, CASE
  and THEORY entries): a mean of 0.06 notes when cited by fewer than five
  files, 9.6 when cited by a hundred or more, where 83 % have five or more.
  Part of this is mechanical, since a note on one entry often cites
  others. The top entries are Active claims at the centre of a line;
  their notes are mostly readings' bearings.
- **Notes are fan-out of filing events.** 52 % of headed notes share their
  date and heading with notes on other entries: 619 events wrote 3,369
  notes, the largest 70 ("reading filed", 2026-11-11) and 55 (Krier 2026,
  read). The share is the same, 51 to 54 %, at every note count.
- **Kinds, from headings only.** Readings' bearings 45 %; notes from
  exchanges 16 %; lead runs and derivations 6 %; status, reframing,
  correction, ruling, recheck and manuscript notes 1 to 2 % each; the
  remaining 23 % are argument developments named by content, which a
  heading cannot classify. A hand-checked sample is still owed.
- **Timing.** The record's notes span 58 note-days (October to December
  2026), at a median of 72 a day and a maximum of 1,083 (2026-11-22).
  Within an entry, 43 % of gaps are zero days and the median non-zero gap
  is 6 days; 20 % of entries with two or more notes got them all on one
  day. For entries with five or more notes, burstiness is 0.13 (0 is
  Poisson) against -0.08 if their notes fell on random note-days of the
  record, and higher than that null for 87 % of them: entries are worked
  on in episodes of their own, beyond the record's batch rhythm.

## Limits

Dates are days, and the record is ten weeks old, so inter-arrival is
coarse. `git log` or `git blame` on each heading would give hour-level
arrival and the commit and pull request that wrote each note, which would
attach every note to its event exactly rather than by date and heading.

## The git pass (2026-12-14)

    git fetch --unshallow origin   # the session's clone was shallow: 526 of 6,378 commits
    python3 -I scratch/studies/lead-tmpyndan/git_attribution.py /tmp/notes.csv record /tmp/attrib.csv
    python3 -I scratch/studies/lead-tmpyndan/compare_keys.py /tmp/notes.csv /tmp/attrib.csv

One pass over `git log -p` of `record/` (38 seconds) keeps the added `## Note
of` headings, follows entries through renames and `formerly:`, and matches
each note to the earliest commit that wrote its heading, and that commit to
its pull request (a squash title's `(#N)`, else the merge commit whose second
parent reaches it). Results in `results-git.txt`.

- **Coverage.** Every note's heading was found; 99 % in a pull request. The
  36 without one are direct commits of early correction waves and filings.
- **The heading's date is the filing date.** For 91 % of notes the commit
  falls on the heading's date; 371 commits fall a day before it, which looks
  like time zones (commit times are local, headings dated in UTC), and only
  5 notes lag more than a week.
- **Events nest in two levels.** 456 pull requests or commits wrote notes
  (median 4 notes each, 90th percentile 36, at most 292). Within a pull
  request, notes sharing a heading are one occasion: a reading, an
  exchange's turns, a ruling. Pull request plus heading gives 3,868
  occasions, 597 of them touching more than one entry and holding 3,253
  notes (at most 70).
- **How the cheaper keys compare, with git as the reference.** Date and
  heading groups are 94 % pure (6 % of their same-group pairs cross pull
  requests: 59 of 619 groups mix, such as the 37 "done" notes of 2026-12-09,
  written by three pull requests), and they split 329 of 372 multi-note pull
  requests, as they should: a pull request holds many occasions. The first
  THEORY, NOTE or LIT code cited in a note's body is about as pure (96 %) but
  covers only 3,840 notes and is a noisy source key: against date and
  heading, precision 46 %, recall 78 %.

So a note's event is recoverable exactly, after the fact: the pull request
from git, the occasion within it from the heading. No note needs a new field
for this, though writing the occasion's source code into the heading at
filing time would make the key exact without git.
