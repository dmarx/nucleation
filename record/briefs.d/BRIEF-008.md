---
number: 8
status: Active
title: File the reading you just made, in the shared tree
short_label: "File a reading just made"
slug: file-reading
summary: filing a reading just made, as a drafter in a shared tree - its NOTE, THEORY,
  LIT update, dated notes, quoted works and support judgements (read-and-file steps
  8 and 9)
revision: 8
date: '2026-12-24'
preface:
- SEC-002
purpose: 'File a reading the worker has just made, as a drafter in a shared tree:
  its NOTE, THEORY, LIT update, dated notes, the works it quotes, and the support
  judgements it makes (read-and-file steps 8 and 9).'
used:
- date: '2026-12-08'
  pr: https://github.com/dmarx/nucleation/pull/1040
  outcome: 'Fifteen filers, unpersisted, as a scratchpad brief written by the lead
    (v0). Its hard rules allowed only `luria new note` and `luria new theory`, contradicting
    its own point on quoted works and the step 9 it quoted: two filers registered
    the works they quoted, the rest left them, and none filed an ARG, so the lead
    filed two ARGs and a registration sweep afterwards. Persisted as v1 with the
    rule fixed.'
- date: '2026-12-08'
  pr: https://github.com/dmarx/nucleation/pull/1043
  outcome: 'Twenty filers under v1, after the second batch''s readers. They registered
    the works they quoted and filed their ARGs. Two points needed a ruling again
    and again: the lead''s "status Read" for a LIT, which has no such status, and
    an ARG for a judgement whose target is a QUESTION or THEORY, or whose rejected
    conclusion no entry holds. v2 states both.'
- date: '2026-12-14'
  pr: https://github.com/dmarx/nucleation/pull/1118
  outcome: 'Four filers in one tree; the lead committed each filer''s own files
    as it reported and held the shared entries until all four had. Nine ARGs, one
    counter claim, one narrower claim at the lead''s request. Unclear: whether the
    inactive-ok exemption covers all temporary codes on staging, and a wrap helper
    split codes at their hyphen.'
- date: '2026-12-14'
  pr: https://github.com/dmarx/nucleation/pull/1120
  outcome: 'Two filers in two phases: Guizzardi''s filer filed the alternatives,
    then OntoClean''s filer noted or extended them, so no alternative was filed
    twice. Six alternative claims for the owner to choose among.'
---

# BRIEF-008: File the reading you just made, in the shared tree

## Parameters

- `{TREE}`, `{BRANCH}`: the filing branch's working tree, shared with
  other filers, and its branch (cut from staging).
- `{FINDINGS}`: your running-notes file ([ADR-108](../decisions.d/ADR-108.md)), on your own
  `claude/readers/<key>` branch, which holds the reader's report you file
  from. Your filing report goes there too, as a section "Filing" ([ADR-190](../decisions.d/ADR-190.md)).
- `{LIT}`: the code of the work you read. For a neighbour or stand-in
  ([ADR-114](../decisions.d/ADR-114.md)), the lead also gives the original's code and says what to
  file under each.
- `{DATE}`: the date of the filing, for the dated notes' headings.
- `{SHARED}`: the entries other filers are writing to at the same time,
  so that you append below their notes instead of editing them.
- `{CHANGES}`: anything the lead rules for this filing: the status of an
  unread original, a copy's standing under [ADR-074](../decisions.d/ADR-074.md), a bearing to skip.

## The brief

You read one work for the Nucleation record and wrote a report in
`{FINDINGS}`. Now file it in `{TREE}` (branch `{BRANCH}`). The lead checks
every quote you lean on against the source text before committing
(read-and-file step 7), so quote exactly, with the page or section.

**Read steps 8, 9 and 9a of `.claude/skills/read-and-file/SKILL.md` in
full and follow them.** This brief adds the house rules for a shared tree
and the reply; where it is silent, the skill governs. Apply `{CHANGES}`.

### Hard rules

- **Create entries only with `luria new <scheme> --title "..."`**, run
  from `{TREE}`, then edit the file it prints. The schemes you may need:
  `note`, `theory`, `lit` (a work you quoted or relied on, [ADR-114](../decisions.d/ADR-114.md)), and
  `arg` (a support judgement, step 9, [ADR-061](../decisions.d/ADR-061.md)). Ask the lead before
  creating any other kind.
- **Edit existing entries only by appending** a dated note at the end,
  below any note already there, except the LIT you read (and, if the lead
  says so in `{CHANGES}`, an entry whose attribution the reading
  corrects, with a new history version). Several filers write to the same
  entries in `{SHARED}`.
- **Do not change the status of any held entry** except the LIT you read.
  If the reading meets a THEORY's `promote_when`, say so in a dated note
  on it and in your reply; the lead decides.
- Do not run `luria repair`, `link --fix`, `index` or `lint` ([ADR-054](../decisions.d/ADR-054.md)).
- Bare codes only; never write a link target. Titles and H1 headings
  carry no codes.
- Every code you cite in prose whose entry is not in force (a Proposed
  CLAIM, THEORY, TERM, DISTINCTION or ARG; a Deferred QUESTION) gets an
  `<!-- pattern-ok-file: retired-citations CODE — reason -->` directive below the
  frontmatter. Temporary codes of entries filed in this run, Open
  questions, Active or Read entries, and Unfetched, Unavailable or
  Deferred LITs need none. An unused directive is dead weight; leave none.
- No email address to any service ([ADR-008](../decisions.d/ADR-008.md)).

### What to file, in short

1. **A NOTE** on the LIT (`paper:`), status `Read` or `Skimmed`, chosen
   honestly; its history names the exact copy (address, kind, licence),
   what was read and skipped, and each copy that was stopped and why.
2. **A THEORY**, `Proposed`, for each finding of the work that bears on the record (below), attributed to
   its authors, with `source:`, a `promote_when` asking only for what the
   title asserts ([ADR-065](../decisions.d/ADR-065.md)), `warrant` and `defeated_if`, and its relations
   where the report names the reading as evidence (`corroborates`,
   `objects_to`, `bounds`, `bears_on`; [ADR-058](../decisions.d/ADR-058.md), [ADR-204](../decisions.d/ADR-204.md), [ADR-094](../decisions.d/ADR-094.md),
   [ADR-093](../decisions.d/ADR-093.md)). `objects_to` is for a claim the work's own finding tells
   against. Where that objection is one a reader of the claim must not
   miss (it meets the claim's `defeated_if`, or the claim's text would
   mislead without it), write it into the claim's body too, in the same
   contribution, with the reading's code.

   **A THEORY per finding that bears on the record** ([ADR-203](../decisions.d/ADR-203.md)), not
   one for the work as a whole. For each bearing on a claim, ask whether
   the work's finding bears on it with nothing added:
   - **Alone**: the verdict is an edge on the THEORY that states that
     finding: `corroborates`, `objects_to` or `bounds`. Use an existing
     THEORY of the work where its statement already holds the finding;
     otherwise file a THEORY of that finding.
   - **Only with another premise** (an analogy, a move across scale or
     domain, a model's assumption, another claim of the record's): the
     bearing is an ARG with that premise named (step 6), and the THEORY
     carries no edge to the claim. The inference is the record's, not the
     authors'.
   - **Not at all** (a parallel, a mapping, a test "not as evidence"):
     no relation; a Parallels bullet if it is worth keeping.
3. **The LIT**: status (`Active` once read, whatever the lead's
   shorthand; `Read` is the NOTE's status, not the LIT's), `status_note`, a new history version and the
   summary rewritten from the reading. Correct the citation from the text,
   and correct what the record said of the work before it was read where
   the reading shows it wrong.
4. **`bears_on` on the NOTE**: the code of every entry a bullet of its
   "Bearing on the record" leads with, in bold, one bullet per entry
   ([ADR-202](../decisions.d/ADR-202.md)). `python3 scratch/tools/note_bearings.py check` names
   any it lacks. The bullet is the bearing: say there which kind it is
   (supports, qualifies, objects, parallel) and on what page. **Write no
   bullet for an entry the work bears on not at all**: that you checked
   it stays in your report. The entry lists the reading through the
   field's converse, `bearing`, so **write no dated note on the entry**.
   Where the reading shows the entry's own text should change, **make the
   change**, in the entry's body, with a version and a history item
   naming the reading. Where the change is the owner's call, file a LEAD
   that `advances` the entry instead. An entry the reading runs parallel to, or is
   background for, without bearing on it is a bullet in the THEORY's
   `## Parallels` section, with its code, the parallel in a sentence or
   two and its page ([ADR-200](../decisions.d/ADR-200.md)).
5. **Every other work the NOTE quotes or relies on**, at second hand
   included, gets its own LIT, Deferred if you did not read it ([ADR-114](../decisions.d/ADR-114.md),
   points 1 and 5). Search the tree and every remote head for it first,
   by DOI and title, as the `register-works` brief does, and name its code
   in the NOTE beside the quotation. A work merely cited in passing is a
   mention and needs none ([ADR-114](../decisions.d/ADR-114.md), point 3).
6. **An ARG for each support judgement** the filing makes that is
   load-bearing or contested (step 9, [ADR-061](../decisions.d/ADR-061.md)): where the reading carries
   less than a claim cited it for, narrows what it corroborates, or does
   not show what it was said to. "X does not show Y" is the ARG from X to
   Y, Rejected; its title names its route ([ADR-136](../decisions.d/ADR-136.md)). An ARG concludes
   only a CLAIM or a TERM. A judgement about a QUESTION or a THEORY goes
   in the NOTE's bullet on it (step 4). Where the conclusion the reading rejects is
   held by no entry, ask the lead for a counter CLAIM in the voice of
   whoever put it forward, and have the ARG conclude that (step 9).

### Your report

Add a section "Filing" to `{FINDINGS}`, commit and push it there, and
reply with the path, the branch and the last commit. The section gives:
the files you created and the files you edited, each repo-relative
path on its own line under `FILES CREATED` and `FILES EDITED`; the quotes
the filing leans on (in titles, the THEORY, ARGs, status changes), each
with its page or section; any `promote_when` met; any bearing left out,
with why; and any work quoted that you could not identify.

## Changes

- v8 (2026-12-22): a THEORY per finding that bears on the record; a
  bearing that needs another premise is an ARG, not an edge on the THEORY
  ([ADR-203](../decisions.d/ADR-203.md)).

- v7 (2026-12-22): `objects_to` from the THEORY to a claim the work
  tells against, and the objection in the claim's body where a reader must
  not miss it ([ADR-204](../decisions.d/ADR-204.md)). No bullet for a bearing of "none". An owed
  change is made, or filed as a LEAD, never a dated note ([ADR-202](../decisions.d/ADR-202.md) v4).

- v6 (2026-12-22): the field is `bears_on`, extended to NOTE, not a
  relation of its own ([ADR-202](../decisions.d/ADR-202.md) v3).

- v5 (2026-12-22): no dated note on an assessed entry for its bearing;
  the NOTE's bullet and `assesses` carry it, and the entry lists the
  reading through `assessed_in`. A note only where the entry's text
  should change.

- v4 (2026-12-22): the NOTE lists in `assesses` every entry its bearing
  section leads a bullet with ([ADR-202](../decisions.d/ADR-202.md)); the dated note on the
  entry stays until dmarx/mantle#46 shows the bullet on its page.

- v3 (2026-12-21): a reading with no relation to an entry is a bullet in
  its THEORY's "Parallels" section, not a dated note on the entry
  ([ADR-200](../decisions.d/ADR-200.md)).

- v2 (2026-12-08): a read LIT is `Active`, not `Read`. An ARG concludes
  only a CLAIM or a TERM; a judgement about a QUESTION or THEORY is a
  dated note, and a rejected conclusion no entry holds gets a counter
  CLAIM, with the lead's go-ahead.

- v1 (2026-12-08): persisted from the scratchpad brief of the "Susan
  Hurley Themes" reading batch (v0), whose hard rules allowed only NOTEs
  and THEORYs. Filers may now create the LITs of works they quote and the
  ARGs of their support judgements, as steps 5 and 9 require; steps 8 to
  9a are read from the skill rather than copied, so they cannot drift.
