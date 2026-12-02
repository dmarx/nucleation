---
name: manuscript-outline
version: 1
status: current
purpose: >-
  Draft a manuscript's outline (write-manuscript step 2a, ADR-tmp5zynh),
  seeded from its audited motivating draft and the owner's rulings, with
  every step mapped to the entry that holds it, for the owner to workshop
  before any prose.
used:
- date: '2026-12-02'
  pr: the pull request adding ADR-tmp5zynh
  outcome: >-
    v1, organizational-origins-of-misalignment. Six parts and twelve
    chapters, thirteen appendices, 262 codes all checked. It fixed the
    audit's misfits and voices, and marked eleven gaps. A sample
    provenance walk found the normative core reaches no literature by
    relations. Six questions for the owner.
---

# Brief: draft a manuscript's outline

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

## Rules

- Do not commit, stage, push, pull or check out. Do not run luria except
  `python3 -I scratch/formal/line_view.py <line>` for a view. You need no
  network.
- Read `.claude/skills/write-manuscript/SKILL.md` (steps 2, 2a and 5) and
  ADR-143's invariants before writing.
- **The owner's rulings govern.** Where a ruling and the motivating draft
  disagree, follow the ruling and log that you did.
- **Every step names the entry that holds it**, with its standing (Active
  held; Proposed offered; demonstrated but Proposed is "derived, not yet
  adopted"; Open question) and its voice where it matters (the owner's,
  another assistant's, the record's). Open every code you cite. Do not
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
4. **The outline**, part by part and section by section. Each section
   gives:
   - its claim;
   - its steps in dependency order, each with code, standing and voice;
   - what it needs (gaps, joins, models);
   - the rulings that bear on it;
   - where a derivation goes: in the text, or in a named appendix.
5. **Appendices planned**: each derivation or formal result to be kept in
   full, with the entry that holds it.
6. **Provenance plan**: how each part traces back to the literature the
   borrowed ideas come from, by walking `rests_on` and `grounds` to THEORY
   and LIT. Name the lead that holds the walk if there is one.
7. **What changed from the motivating draft, and why**: each departure,
   each misfit fixed, each section added or cut.
8. **Questions for the owner**: only what the owner must decide before
   drafting.
9. **Log**: v1, the date, and "drafted for the first workshop".

## Your reply

Under 40 lines:
- the outline's shape (parts and section counts);
- the main departures from the motivating draft;
- the gaps it marks;
- the questions for the owner;
- then `FILES`.

## Known failure modes

None yet.

## Changes

- v1 (2026-12-02): first version.
