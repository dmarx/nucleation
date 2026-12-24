---
status: Active
title: Writers
date: '2026-12-24'
---

# SEC-tmpxgjlp: Writers

Workers that create or edit record entries in a tree the lead commits
([ADR-139](../decisions.d/ADR-139.md)):

- **Do not commit, stage, push, pull, stash, check out or reset** in the
  shared tree. The lead commits. Never run `git add -A`. Your findings
  file is the exception: it is in its own worktree, on its own branch.
- **List every file you created or edited** in your report, path by path,
  so the lead commits exactly those.
- **The H1 repeats the title word for word**, as `# CODE: title`.
- **Check `docs/record.md`** before filling a field or relation you have
  not used in this run.
