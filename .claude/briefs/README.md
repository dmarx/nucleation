# Briefs

The prompts that delegated workers receive (readers, filers, writers,
checkers), kept so that they can be reused and improved, not written
afresh each time (ADR-163). A skill says *how* a kind of work is
done. A brief is the message a worker gets for one part of that work.

## How a brief is used

- **Render the brief from the run's branch**, then point the worker at
  the file: `python3 scratch/tools/render_brief.py <name> <path in the
  scratchpad>`. The page under `docs/briefs/` is regenerated on the
  default branch only, so it can lag a template changed since. The
  invoking message names the rendered file's path and gives only its parameters: the line, the segment, the
  working tree, the paths. Do not paste a paraphrase of a brief into a
  message. A paraphrase is a new, unreviewed version.
- **Give each worker its findings file** (ADR-190). Cut a branch
  `claude/workers/<run>-<shard>` from the run's branch, add a worktree for
  it in the scratchpad, commit an empty
  `scratch/workers/<brief>/<run>/<shard>.md` and push the branch, with no
  pull request. Pass the file's absolute path as `{FINDINGS}`. Read the
  report from the file, not the reply; check the reply's counts against
  it. If a worker says its write was refused, save its reply at that path
  and commit it there, and record the refusal in the brief. When the
  run's pull request has merged, delete the worker branches and their
  worktrees; if the remote refuses the deletion, list the branches in the
  curation entry for the owner.
- **Parameters are named in the brief**, in a "Parameters" section, as
  `{NAME}`. Anything a run needs that the brief does not name is either a
  parameter to add or a sign that the brief is wrong.
- **Cite each rule by its code** where the brief carries it (ADR-183),
  so that a search by code finds the brief when the rule changes.
- **File the report's "For the retro" items** as devlog notes tagged
  `retro`, in the run's pull request (ADR-115, ADR-189).
- **Record each use** in the brief's `used:` list: the date, the pull
  request, and one line on how it went.

## Templates and standing instructions

Each brief is a Jinja template, `<name>.md.j2`, rendered by luria as a view
(ADR-189): the `brief` view renders one page per term of the `briefs`
vocabulary in `luria.yaml`, into `docs/briefs/<name>.md`, and
`briefs-index` lists them in `docs/briefs/README.md`. `render_brief.py`
renders the same view from a branch. The worker reads the rendered brief,
which is the whole of it: nothing for it to piece together.

- **Standing instructions** are the rules every worker of a kind gets,
  whatever its brief. They live once, in `parts/standing/`: `all.md.j2`
  for every worker, and one file per role: `reader` (changes nothing in
  the record), `writer` (edits entries; the lead commits) and `committer`
  (commits its own branch). A brief calls `{{ standing("<role>") }}`
  under its title, and `parts/standing.md.j2` decides what that role
  gets. A brief that does not call it, or names a role with no file, does
  not render, and the lint fails the pull request.
- **A rule that should bind a kind of worker** is added to its file in
  `parts/standing/`, not to each brief. A brief may be stricter than its
  standing instructions, never looser, and says why where it differs.
- **Other shared text** goes in `parts/` too, as a file a template
  includes or a macro it imports. Paths resolve from the repository root.
- **A new brief** is a template here and a term of the `briefs` vocabulary.
  A retired brief leaves the vocabulary; its template stays, by status.

## How a brief changes

- **When a run shows a flaw, fix the brief in that run's pull request.**
  Bump its `version`, say under "Changes" what changed and why, and add
  the failure to "Known failure modes". Fixing the brief is the point.
  The next run should not repeat what this one got wrong (DP-003).
- **Retire a brief by status, never by deletion.** A retired brief keeps
  its text and says what replaced it.
- **A brief that worked well is reused as it stands.** Prefer it to a new
  one, and say in the invoking message which version is used.

## The frontmatter

```yaml
name: <the file's stem>
version: <n>
status: current | retired
purpose: <one line>
used:
- date: 'YYYY-MM-DD'
  pr: <link or description>
  outcome: <one line>
```

## The briefs

The list is generated from the `briefs` vocabulary: `docs/briefs/README.md`.
The retired `summary-polish.md` is the one brief kept here as a plain file;
it was replaced by `summary-from-view`.

Text that several briefs share lives once in `parts/` and is included,
not copied: `parts/copies.md.j2` holds the rules for finding and reading a
lawful copy (read-and-file step 5), and `parts/routes.md.j2` the known
routes and traps. The read-and-file and run-lead skills point to them
rather than restating them. Add a route or a trap there, in the pull
request of the run that found it.
