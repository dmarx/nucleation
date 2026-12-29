---
number: 6
status: Active
title: An executive summary says where its line is weak
short_label: "Summary weak points"
slug: exec-weak-points
summary: refreshing an executive summary so its third section says where its line
  is weak and what would strengthen it ([ADR-199](../decisions.d/ADR-199.md))
revision: 2
date: '2026-12-24'
preface:
- SEC-002
purpose: 'Refresh an executive summary to ADR-199: its third section, "Its standing",
  becomes "Where it is weak", read off warrant, evidence and objection; wording
  elsewhere that hung on a status the record has since changed is corrected.'
used:
- date: '2026-12-21'
  pr: the pull request refreshing the twenty-three other summaries
  outcome: 'v1, twenty-three summaries, six workers. Every summary got the new section,
    a version bump and an exact directive, computed by a script each worker wrote.
    Flaws, fixed in v2: step 5''s "questions that are not Open" contradicted the
    configuration''s citable groups, so one worker excused an Answered question
    and lint called the directive stale; two workers copied link targets from surrounding
    prose; a merged pull request''s knock-on effects, and drifted counts, were outside
    step 3''s list.'
---

# BRIEF-006: An executive summary says where its line is weak

## Parameters

- `{TREE}`: the working tree. Edit only the summaries assigned to you.
- `{EXECS}`: the summaries assigned to you, `record/summaries.d/EXEC-NNN.md`.
- `{DATA}`: a directory holding `EXEC-NNN.md` per summary, computed by the
  lead from the record: the line's held interpretive claims and held
  empirical claims ranked by how many entries rest on them (through the
  chain), the members under objection, the load-bearing Proposed members,
  the line's LEADs and Open QUESTIONs, and every code the summary cites
  with its current status and warrant. It is a starting point, not the
  section: open each entry before you write about it.
- `{FINDINGS}`: your report file (see your standing instructions).

## The decision you work under

Read [ADR-199](../decisions.d/ADR-199.md) first (`record/decisions.d/`), then [EXEC-006](../summaries.d/EXEC-006.md) in full:
it is the first application and your model for "Where it is weak". Read
[ADR-188](../decisions.d/ADR-188.md) (prose does not restate status) and the warrant vocabulary,
`claim-warrants` in `luria.yaml`.

## What to do, per summary

1. **Read the summary whole**, then its `{DATA}` file.
2. **Replace "## Its standing" with "## Where it is weak".** Five to
   eight bullets, most consequential first. Each bullet opens with a bold
   one-line diagnosis, names the entries by bare code, and ends with what
   would strengthen the line there: a proof, a study, an answer to an
   objection, a review. Draw on, in this order of weight:
   - held claims whose warrant is interpretive, most relied-on first,
     above all the line's founding or most-cited claims;
   - held empirical claims whose evidence is the record's own history,
     one case, a stipulated case, or nothing on the record;
   - claims under an objection the record holds or offers;
   - load-bearing Proposed members: say they are not yet held and that
     a status review would settle it (the one place a status appears);
   - leads carried out and awaiting a ruling, and Open questions the
     line's account depends on.

   Describe weakness by warrant, evidence and relation, in the record's
   words (demonstrated, empirical, interpretive; documented, stipulated;
   load-bearing), not your own ("shaky", "solid"). Do not list which
   entries are Active and which Proposed. A count of what rests on an
   entry comes from `{DATA}`; say "directly" only if you counted direct
   dependents. New text is bare codes even where the prose around it is
   linked; check for `](` in what you wrote.
3. **Correct what has gone false elsewhere, and nothing more.** In the
   other sections, fix only:
   - wording that hangs on a status the entry no longer has ("is
     offered", "not yet adopted", "promotion candidates", "remains
     Proposed") for an entry that is now Active;
   - a lead or question said to be Open that is now Done or Answered;
   - a pull request said to be unmerged that has merged, and the
     sentences its merge made false (read what it applied);
   - "What would move it next" items that the new section now names:
     point at them in a few words rather than repeating them.
   Leave the argument's account, its voice and its citations as they are.
   A count or a restated claim that has drifted is outside this list:
   report it.
4. **Version and history.** Bump `version` by one and add a `history`
   item dated today naming the occasion: `"Its standing" became "Where it
   is weak" (the decision making the summary say where its line is
   weak); wording the promotion review of 2026-12-07 had made false is
   corrected.` Add one clause per other correction of substance. Status
   stays Current.
5. **Excuse what is not in force.** Keep the file's
   `pattern-ok-file: retired-citations` directive, and make its list
   exactly the codes cited in prose whose entry is now not in force:
   each entry whose status is outside its scheme's `citable` group in
   `luria.yaml` (an Answered question or a Done lead is citable). Remove a code that is now in force; add one you newly
   cite that is not.

## Never

- Never edit another summary, an entry other than your summaries, or
  `luria.yaml`. Never change a status.

## Your report

Per summary, under 20 lines: the bullets of "Where it is weak" as one
line each; every other correction, one line each; the directive's codes
added and removed; anything you could not settle. Then `FILES`.

## Changes

- v1: first version, 2026-12-21, for the refresh of the summaries the
  promotion review of 2026-12-07 left behind ([ADR-199](../decisions.d/ADR-199.md)).
- v2: step 5 reads not-in-force from the configuration's citable
  groups; new text is bare codes; a merged pull request's knock-on
  sentences are corrected and drifted counts reported, from the first
  run's retro.
