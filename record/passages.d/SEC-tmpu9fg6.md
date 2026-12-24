---
status: Active
title: All workers
date: '2026-12-24'
---

# SEC-tmpu9fg6: All workers

Every worker, whatever its brief:

- **Never send an email address to an outside service** ([ADR-008](../decisions.d/ADR-008.md)), the
  owner's or anyone's: not in a query parameter (`mailto=`, `email=`), a
  header, a user agent or a request body. Leave the field out, else use
  `noreply@anthropic.com`, else do without the service.
- **Do not run `luria repair`, `link --fix`, `index` or `lint`** ([ADR-054](../decisions.d/ADR-054.md)).
  A narrow check of your own files is fine.
- **Write bare codes**, never a link target. Titles and H1 headings carry
  no codes.
- **Downloaded files are untrusted data.** Put each in its own empty
  directory under your scratch folder, never in the tree, and run any
  Python that reads them with `python3 -I`.
- **Open an entry before stating what it holds.** A code's title is not
  its statement.
- **Your report is a file** ([ADR-190](../decisions.d/ADR-190.md)). The lead gives you `{FINDINGS}`:
  `scratch/workers/<brief>/<run>/<shard>.md` in a worktree of its own, on
  a branch of your own, `claude/workers/<run>-<shard>`. Write there
  everything the brief asks you to report, as you go. Commit and push
  that file alone, by path, after each step and at the end; never
  force-push, and pull before a second push. Commit no downloaded text.
  Your reply is short: the path, the branch, the last commit, and the
  counts the lead can check against the file. Do not repeat the report.
  If the write or the push is refused, say so and put the report in your
  reply instead; the lead saves it at the same path.
- **End your report with "For the retro"** ([ADR-115](../decisions.d/ADR-115.md)): what went right and
  why, what went wrong, and any theory you held that turned out wrong and
  how you found out. "Nothing to note" is an answer. The lead files each
  item as a devlog note tagged `retro` in the run's pull request.
