---
status: Active
title: 'A correction goes into the entry it corrects, not a dated note at its end'
version: 1
tags:
- record
date: '2026-12-22'
summary: >-
  At the owner's word of 2026-12-22 ("Fix the brief first"). A correction
  or limit a filing finds goes into the entry's own text: "What it does
  not say" for a limit it concedes, `defeated_if` for a case it excludes,
  the wrong sentence rewritten, each with a version and a history item
  that says when and why. A change to a statement or title is the
  owner's, and goes into a LEAD that advances the entry. Rejected:
  keeping the append-only dated note, which is safe for parallel filers
  but strands the correction where a reader of the claim does not reach
  it. The file-reading, exchange-filing and provenance-repair briefs and
  the read-and-file skill apply it.
---

# ADR-tmpdjgbj: A correction goes into the entry it corrects, not a dated note at its end

## Context

The bearing sweep ([ADR-tmpfindg](ADR-tmpfindg.md)) read 881 bullets in readings and listed 52 changes that claims owed (`scratch/studies/bearing-routes/owed.md`). Most had one shape: a limit or correction the claim had accepted, written in a `## Note of …` section at its end and never moved into its text. Ten of the first readers' `bounds` calls failed for the same reason. [ADR-094](ADR-094.md) needs the claim's own text to cite the limit, and only a note did.

The cause was a rule in the file-reading brief, versions 1 to 8: "Edit existing entries only by appending a dated note at the end." The rule existed because several filers write to the same entries in one shared tree, and appending at the end merges cleanly. The exchange-filing brief went further. It told the filer to "say in the note what change you would propose, and that it waits on the owner". The owner was never asked, so the proposal stayed in the note.

[ADR-tmpassmt](ADR-tmpassmt.md) (v4) had already said that an owed change is made, or filed as a LEAD, and never noted. But the append-only rule still governed every other edit, and the two sat side by side in the same brief.

## Decision

1. **A correction or limit goes into the entry's own text.** That text is "What it does not say" for a limit the entry concedes, with the section added if the entry has none; `defeated_if` for a case it excludes; and a rewrite of a body sentence that is wrong. Each change gets a new version and a history item naming the source. The history item is the record of when and why (DP-017).
2. **A change to a statement, title or status is the owner's.** It goes into a LEAD that `advances` the entry and states the change proposed. It does not go into a note on the entry.
3. **Parallel filers list the entries they edit,** and the lead serializes the merge. The briefs already require this list ([ADR-139](ADR-139.md)). The cost is a conflict now and then on an entry two filers touch. A correction that no reader of the claim meets costs more.
4. **Applied** in file-reading v9, exchange-filing v6, provenance-repair v4 and the read-and-file skill.

## Not decided here

- **The 52 owed changes already listed.** They are first readers' proposals, and most were checked only once. Working them is a separate pass.
- **Dated notes as a kind.** A note that records something other than a correction, such as an event, a pass or a curation finding, is not affected.
