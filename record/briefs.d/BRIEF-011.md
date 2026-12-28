---
number: 11
status: Active
title: Draft a manuscript's outline
slug: manuscript-outline
summary: drafting a manuscript's outline for the owner to workshop before any prose
  (write-manuscript step 2a)
revision: 7
date: '2026-12-24'
preface:
- SEC-008
purpose: Draft a manuscript's outline (write-manuscript step 2a, ADR-166), seeded
  from its audited motivating draft and the owner's rulings, with every step mapped
  to the entry that holds it, for the owner to workshop before any prose.
used:
- date: '2026-12-02'
  pr: the pull request adding ADR-166
  outcome: v1, organizational-origins-of-misalignment. Six parts and twelve chapters,
    thirteen appendices, 262 codes all checked. It fixed the audit's misfits and
    voices, and marked eleven gaps. A sample provenance walk found the normative
    core reaches no literature by relations. Six questions for the owner.
- date: '2026-12-02'
  pr: the pull request adding ADR-166
  outcome: v2 was the lead's own revision on the owner's thesis ruling, not a run
    of this brief. The brief gained a revision mode (v2) for v3, from eleven audits
    of a second motivating draft.
- date: '2026-12-02'
  pr: the pull request adding ADR-166
  outcome: 'v2 in revise mode, OUTLINE v3 from eleven audits and three owner rulings
    sent mid-run. Fourteen chapters, twenty appendices, 923 codes checked by script;
    70 items to file, eight edges and five corrections routed in 6c. It caught what
    the audits missed: three "missing" grounds were already corroborates edges,
    invisible because the tree lacks the CI-written converses.'
- date: '2026-12-02'
  pr: the pull request adding ADR-166
  outcome: 'v2 in revise mode, OUTLINE v5 after the filing of 2026-12-02 (PRs 928
    and 929): every to-file step replaced by its filed code (116 temporary codes
    checked across three trees), ten corrections the runs found applied at their
    steps, the analysis plan marked executed, and 28 proposals waiting on the owner
    gathered. Worked as written.'
---

# BRIEF-011: Draft a manuscript's outline

## Parameters

- `{TREE}`: the working tree. Read the record there. Write only `{OUT}`.
- `{WORK}`: the work's directory, `scratch/manuscripts/<work>/`. Its
  README holds the owner's rulings verbatim.
- `{MOTIVATING}`: the motivating draft, verbatim.
- `{AUDIT}`: where the motivating draft was audited (a curation entry's
  sections), and what that audit found.
- `{ENTRIES}`: the entries filed from the source that the outline should
  use, and where they are listed.
- `{LINES}`: the lines the manuscript draws on.
- `{OUT}`: `{WORK}/OUTLINE.md`.
- `{MODE}`: `draft` (a first version) or `revise` (a new version of an
  existing outline, from new audits or the owner's comments).
- `{INPUTS}`: in `revise` mode, what the new version takes in: audit
  files, the owner's comments, a draft and its review.

## Rules

- Do not commit, stage, push, pull or check out. Do not run luria. A
  line's map is its page, `docs/lines/<line>.md`, and a work's is
  `docs/works/<work>.md`. You need no network.
- Read `.claude/skills/write-manuscript/SKILL.md` (steps 2, 2a and 5) and
  [ADR-143](../decisions.d/ADR-143.md)'s invariants before writing.
- **The owner's rulings govern.** Where a ruling and the motivating draft
  disagree, follow the ruling and log that you did.
- **Every step names the entry that holds it**, by code alone. State the
  step as the manuscript would, as a claim about its subject. Standings
  (Active held; Proposed offered; demonstrated but Proposed is "derived,
  not yet adopted"; Open question) and voices (the owner's, another
  assistant's, the record's) go in the table of section 5a, because writers
  copy what stands beside a step into their sentences ([ADR-tmpd6ehf](../decisions.d/ADR-tmpd6ehf.md)). Open every code you cite. Do not
  carry the motivating draft's citations over unchecked. Its audit found
  misfits.
- **Mark what the record lacks.** A step that needs a join no entry
  states, a gap entry, or a model to run is marked as such in its
  section. It is not papered over.
- **The outline is a plan.** Write a sentence or two per section on what
  it argues, then its steps as a list. Do not write prose for the
  manuscript.

## What to write in `{OUT}`

1. **A header**:
   - the working title (and any alternative the owner must choose);
   - version 1 and the date;
   - what seeded it;
   - "for the owner to workshop before drafting".
2. **The thesis**, in three or four sentences, with the entries it rests
   on.
3. **The frame the owner set**, from the rulings: what the manuscript is
   for, who it is for, and what it is not doing. Say how each part of the
   outline serves it.
3a. **What is fixed**: a section with this heading, on one page, which the
   writers are held to ([ADR-tmpd6ehf](../decisions.d/ADR-tmpd6ehf.md)). In
   the words of the owner, the motivating draft or the entries wherever they
   have words for it:
   - the thesis, and how strong it is;
   - each term the argument turns on, with the entry that defines it, and
     whether its conditions are necessary, sufficient or only signs;
   - each section's claim, in one sentence;
   - each main case, and what it is there to show;
   - what the work leaves open, and what it does not claim.
   Check each main case against the terms before you write it down, and
   against its published source, not only its entry. A sentence of the
   motivating draft is not evidence for what a case shows. Where no source
   says it, write what the source does say, and put the difference in the
   questions for the owner. Name the particular thing in the case that shows
   it (which office, which rule, which night). Say what the ordinary words
   that carry the thesis mean ("maintained": used, or such that it would be
   honoured).
3b. **Cases still needed**: a table, with a row for each place where the
   argument has nothing real to show. The writer may add no case
   ([ADR-tmpd6ehf](../decisions.d/ADR-tmpd6ehf.md)), so a gap not listed here
   stays in the work. Go through "What is fixed" and ask, of each section's
   claim, each distinction and each standard the work sets for itself, what a
   doubtful stranger would want to be shown. List it when the answer is:
   - nothing, or only a constructed case or a supposition;
   - one case, which does not show what the claim says;
   - a survey of authors with nothing in it applied to the subject;
   - an error, a cost or a benefit that is asserted, with no instance.
   Take in the gaps that the README, the notes and any review of an earlier
   version already list. Each row gives the place, what a case would have to
   show, why it matters (*the argument fails without it*, or *it is thin
   without it*), and what is there now. Do not fill the rows yourself: someone
   else looks ([BRIEF-031](BRIEF-031.md)). "None needed" is an answer for a
   claim that is argued and not shown.
4. **The outline**, part by part and section by section. Each section
   gives:
   - its claim;
   - its steps in dependency order, each with its code;
   - what it needs (gaps, joins, models);
   - the rulings that bear on it;
   - where a derivation goes: in the text, or in a named appendix.
5. **Appendices planned**: each derivation or formal result to be kept in
   full, with the entry that holds it.
5a. **Standings and voices**: one table for the whole outline, a row per
   code cited, with its status and whose it is.
6. **Provenance plan**: how each part traces back to the literature the
   borrowed ideas come from, by walking `rests_on` and `grounds` to THEORY
   and LIT. Name the lead that holds the walk if there is one.
7. **What changed from the motivating draft, and why**: each departure,
   each misfit fixed, each section added or cut.
8. **Questions for the owner**: only what the owner must decide before
   drafting.
9. **Log**: v1, the date, and "drafted for the first workshop".

## In `revise` mode

- Start from the current `{OUT}` and keep its shape, its sections 1 to 8
  above. Bump the version in the header and the log.
- **Every ruling in the log still governs**, the latest first. An input
  that cuts against one is declined, and the log says so.
- **Take each input's recommendation or decline it, and say which.** In
  a section 6a, "What v<N> took from its inputs", list each
  recommendation by input file: taken (where), declined (why), or left
  for the owner (moved to the questions).
- **Open every code you add**, as in a draft. An audit's citation is a
  lead, not a check.
- New ideas an input proposes to file are not outline steps until filed.
  Mark such a step "to be filed (ChatGPT's voice)" and list it in a
  section 6b, "To file before drafting", with the input that proposed it.
- Corrections an input finds in held entries (a wrong proof step, a
  miscount, a missing `grounds`) go in a section 6c, "Corrections to the
  record", for the lead to route. Do not edit the record.
- Keep the outline a plan. Growth is expected where the record holds
  steps the last version lacked; do not pad.

## Your report

Under 40 lines:
- the outline's shape (parts and section counts);
- the main departures from the motivating draft;
- the gaps it marks;
- the questions for the owner;
- then `FILES`.

## Known failure modes

- **The motivating draft's frame leaking in** (v1 audit): drafts argued
  against the alignment discourse outright, against the owner's ruling
  that the correction stay implicit. Check each step's wording against
  the thesis ruling.

## Changes

- v7 (2026-12-25): "Cases still needed" (3b), so that cases are looked for
  before the writing. After character-that-changed-parties.
- v6 (2026-12-25): main cases are checked against their published sources.
- v5 (2026-12-24): "What is fixed" (3a).
- v4 (2026-12-24): standings and voices move from the steps to a table
  (section 5a), after the drafts of 2026-12-23 repeated them as prose
  ([ADR-tmpd6ehf](../decisions.d/ADR-tmpd6ehf.md)).
- v3 (2026-12-07): the report is a file, `{FINDINGS}`, on the worker's own
  branch, and the reply points to it ([ADR-190](../decisions.d/ADR-190.md)).
- v2 (2026-12-02): a `revise` mode, with sections 6a to 6c. Before its
  first revision run.
- v1 (2026-12-02): first version.
