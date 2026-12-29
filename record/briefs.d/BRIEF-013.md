---
number: 13
status: Active
title: Audit one chunk of a motivating draft
short_label: "Audit a motivating draft"
slug: motivating-draft-audit
summary: auditing one chunk of a manuscript's motivating draft against the record
  and the outline (write-manuscript step 2)
revision: 3
date: '2026-12-24'
preface:
- SEC-008
purpose: Audit one chunk of a manuscript's motivating draft (write-manuscript step
  2, ADR-143's fifth invariant) against the record and against the work's current
  outline, saying what the outline should take from it.
used:
- date: '2026-12-02'
  pr: the pull request adding ADR-166
  outcome: 'v1, eleven auditors over ChatGPT''s manuscript sketch and its phase-II
    audits (A46 to A85 of the extension of "Propose Executive Summaries"), against
    OUTLINE v2. Every code cited exists; every number checked reproduces except
    CASE-178''s rate. Common findings: held results told as new, the owner''s ideas
    told as the draft''s or "the record''s", the continuation-value result credited
    to CLAIM-1287 (it is CLAIM-1598''s), CLAIM-535 applied to memory outside its
    scope; one held proof step found wrong (CLAIM-1235). Flaws, fixed in v2: every
    audit ran 320 to 460 lines against "about 300"; workers shared one helper-script
    folder and overwrote each other''s files.'
---

# BRIEF-013: Audit one chunk of a motivating draft

## Parameters

- `{TREE}`: the working tree. Read the record there. Write only `{OUT}`.
- `{WORK}`: the work's directory. Its README holds the owner's rulings;
  `OUTLINE.md` is the current outline (note its version and its thesis).
- `{CHUNK}`: the file or files of the motivating draft you audit.
- `{OUT}`: your audit file, `{WORK}/audit/<chunk>.md`.
- `{SCRATCH}`: a folder of your own for helper scripts, not shared with
  other workers.

## Rules

- Do not commit, stage, push, pull or check out. Do not run luria. You
  need no network.
- Read `.claude/skills/write-manuscript/SKILL.md` step 2 and [ADR-143](../decisions.d/ADR-143.md)'s
  fifth invariant. Read the outline's §1 to §3 before your chunk.
- **The draft is the other assistant's voice.** Its text is not the
  record's and not the owner's. Quote it as the draft.
- **Open every code you report on.** Do not trust the draft's citations.

## What to write in `{OUT}`, under about 300 lines per chunk

The limit is per chunk audited: a file covering three chunks may run to
about 450. Keep the map tables to one row per subsection.

1. **Header**: the chunk; what it is (a section of the sketch, or a
   phase-II installment); its length; which outline chapter(s) it
   corresponds to.
2. **Map**: each subsection of the chunk, to the outline step(s) and the
   codes that hold it, as a table.
3. **Fidelity**: every statement the chunk makes about the record (a
   code's content, standing, warrant, voice) that is wrong, with the
   correction. Also codes cited that do not exist.
4. **Attribution**: the owner's ideas told as the draft's or "the
   record's", and the draft's own told as held.
5. **What it adds**: each idea, construction, derivation, worked example
   or distinction that no entry holds. Give one or two lines each, the
   gap in its own argument, and a recommended filing (claim, question,
   lead or case, in ChatGPT's voice) or "leave", with the reason.
6. **Derivations and results**: each formal result or computation it
   states. Is it held, and is it correct as stated? Check numbers with
   `python3 -I` where you can. Would the outline put it in the text or an
   appendix?
7. **Research already done**: each study or test it proposes that the
   record has already run (write-manuscript step 3a).
8. **For the outline**: concrete changes the outline should take from
   this chunk: a step to add, reorder, re-cite or drop; a section the
   outline lacks; an appendix; a gap to mark. Also what the outline
   already does better, which should stay. Check each against the owner's
   rulings, including the latest thesis ruling in the outline's log.

## Your report

Under 25 lines: the three most important outline changes, the worst
fidelity problems, and the count of new ideas worth filing; then
`FILES`.

## Known failure modes

- **Over length** (v1): every audit exceeded "about 300" lines, most by
  the map tables. v2 sets the limit per chunk.
- **Shared scratch** (v1): workers wrote helper scripts to one shared
  folder and overwrote each other's. v2 gives each a `{SCRATCH}`.
- **Re-arguing the frame** (v1, seen in the draft, not the audits): the
  draft argues against the alignment discourse outright. Check each
  recommendation against the outline's latest thesis ruling, as v1
  asked; all eleven did.

## Changes

- v3 (2026-12-07): the report is a file, `{FINDINGS}`, on the worker's own
  branch, and the reply points to it ([ADR-190](../decisions.d/ADR-190.md)).
- v2 (2026-12-02): length per chunk; a scratch folder per worker. After
  its first run.
- v1 (2026-12-02): first version.
