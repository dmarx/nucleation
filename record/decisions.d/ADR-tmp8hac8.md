---
status: Proposed
title: 'Briefs are templates rendered as luria views: the standing instructions of each kind of worker are composed into its brief, so the worker reads one whole text'
version: 1
tags:
- record
date: '2026-12-07'
summary: >-
  Each brief is a Jinja template, `.claude/briefs/<name>.md.j2`, rendered by
  the `brief` view once per term of a new `briefs` vocabulary into
  `docs/briefs/<name>.md`, and listed by the `briefs-index` view. A brief
  calls `standing(role)` under its title; the shared part decides what the
  role gets: the rules for every worker (no email to outside services, no
  luria repair, a closing "For the retro" section the lead files as devlog
  notes) and those of its role, reader, writer or committer. A brief that
  does not call it, or names an unknown role, does not render, and the
  lint fails. The lead renders the brief from the run's branch with
  `scratch/tools/render_brief.py`. Rejected: copying the rules into each
  brief, and a README the worker is pointed to and must piece together
  with the brief. At the owner's word of 2026-12-07: "parameterizing
  briefs as views… the worker just sees the full realization of text they
  need rather than piecing it together themselves".
---

# ADR-tmp8hac8: Briefs are templates rendered as luria views: the standing instructions of each kind of worker are composed into its brief, so the worker reads one whole text

## Context

[ADR-163](ADR-163.md) persisted the briefs delegated workers receive, one Markdown file
each in `.claude/briefs/`, so that a run's lessons stay with the brief.
Each carries its rules in full. Rules that bind every worker are copied by
hand into each brief that remembers them, and a brief written fresh does
not.

The promotion review of 2026-12-07 showed the cost. [ADR-115](ADR-115.md) asks for
devlog notes as the work goes. No brief mentions devlog notes or the
retrospective, so no worker in that review reported anything a note could
be filed from, and the retrospective found no notes to answer. The 17
current briefs repeat the same rules with drift: fifteen forbid
committing, in several wordings; seven forbid sending an email address,
five of them citing [ADR-008](ADR-008.md); three say to run Python on downloaded files
with `python3 -I`. The index table in the briefs README had already
dropped two briefs.

The owner, on the retrospective, asked for "something like the style
guide mechanism for identifying instructions that should appear in
certain classes of briefs or all briefs", and whether briefs should
compose. A first draft of this decision kept the standing rules in the
briefs README and had each brief point its worker there. The owner, on
that draft: "I was actually thinking we'd use luria to manage composition
by parameterizing briefs as views. That way, if there's a particular
chunk of text that should go in every brief or only a certain class of
briefs, the view can be responsible for making that determination and
then the worker just sees the full realization of text they need rather
than piecing it together themselves. luria's views use jinja templates,
and jinja templates reduce a lot of pain of composing reusable chunks of
text."

luria's views are Jinja templates over the record. `include`, `import`
and `extends` resolve from the project root, a view with
`each: VOCABULARY` renders once per term, and the lint renders every view
and fails on one that does not render. The style guide is such a view.

## Decision

1. **Each brief is a template**, `.claude/briefs/<name>.md.j2`: the brief's
   text as before, frontmatter included, with one call under its title,
   `{{ standing("<role>") }}`.
2. **The `brief` view renders it**, once per term of the closed `briefs`
   vocabulary in `luria.yaml`, into `docs/briefs/<name>.md`, through
   `.claude/briefs/parts/page.md.j2`. The `briefs-index` view lists the
   vocabulary in `docs/briefs/README.md`, so the list of briefs is derived.
3. **The view decides what a worker gets.** `parts/standing.md.j2` renders
   a "Standing instructions" section from `parts/standing/all.md.j2` and
   the role's own file. The roles are `reader` (changes nothing in the
   record; writes at most the output file its brief names), `writer`
   (creates or edits entries in a tree the lead commits, [ADR-139](ADR-139.md)) and
   `committer` (commits its own work on its own branch). A brief may be
   stricter than its standing instructions, never looser, and says why.
4. **A brief cannot render without them.** The page refuses a brief whose
   text has no "Standing instructions" section, and a role with no file is
   a missing template. Either is a render error, which the lint reports on
   the pull request.
5. **A rule that should bind a kind of worker is added to its part**, not
   to each brief. Other shared text goes in `parts/` as an include or a
   macro.
6. **The lead renders the brief from the run's branch** with
   `scratch/tools/render_brief.py <name> <path>`, which renders the same
   view as `luria index`, and points the worker at the rendered file. The
   pages under `docs/briefs/` are regenerated on the default branch only,
   so they can lag a template changed on a branch.
7. **The first standing instructions** are [ADR-008](ADR-008.md) (no email address to an
   outside service), [ADR-054](ADR-054.md) (no `luria repair`, `link --fix`, `index` or
   `lint`), bare codes, untrusted downloads under `python3 -I`, opening an
   entry before stating what it holds, and a closing "For the retro"
   section in every report, which the lead files as devlog notes tagged
   `retro` ([ADR-115](ADR-115.md)); and, by role, what the worker may write and who
   commits.

## Alternatives considered

- **Copy each standing rule into every brief.** The status quo. It is how
  the rules drifted and how the devlog rule went missing: a rule added
  later reaches only the briefs someone remembers to edit.
- **Keep the rules in the briefs README and point each brief there**
  (this decision's first draft). One source, but the worker reads two
  documents and composes them itself, and nothing but a separate check
  keeps a brief from dropping the pointer. The owner preferred the view.
- **A script of our own that assembles briefs.** The same composition,
  but outside the machinery that already renders, lints and links the
  record's views, and one more tool to keep in step.
- **One preamble for all workers, no roles.** Covers [ADR-008](ADR-008.md) and the
  devlog rule, but cannot say what a worker may write, which is the rule
  that differs by kind of worker.

## Consequences

The first application is this pull request:

- the 17 current briefs become templates, each calling `standing` with
  its role: ten readers (black-sheep-recheck, cross-line-compile,
  exchange-ledger, judge-novelty, manuscript-outline,
  motivating-draft-audit, owner-choice-lean, promotion-look,
  restatement-proposals, summary-from-view), six writers (exchange-filing,
  expected-readings, register-works, judge-delegation, exec-promote,
  provenance-repair) and one committer (membership-sweep). The retired
  summary-polish stays a plain file;
- `luria.yaml` gains the `briefs` vocabulary, the `brief` and
  `briefs-index` views, and `.claude/briefs/**/*.j2` in `code.globs`, so
  the templates' codes are concretized and their retired citations gated
  as the briefs' were;
- the briefs README says how templates, parts and rendering work, and
  points to the generated index; the read-and-file and promotion-review
  skills and CLAUDE.md name briefs by name and render them;
- `scratch/tools/render_brief.py`, with tests (4 passing). All 19 pages
  render; a brief with its `standing` call removed, and one naming an
  unknown role, were each refused.

The rendered pages carry links where the templates have bare codes, as
every view does. The briefs' own copies of standing rules are left in
place: a repeat is harmless, and removing them is a sweep for when each
brief is next revised. The rule on where a worker's report goes, the next
decision, joins the `all` part.

Composition beyond shared rules, such as a review's brief built from the
parts of an earlier one, is now a matter of writing those parts; none is
written here.
