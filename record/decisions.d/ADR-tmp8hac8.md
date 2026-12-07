---
status: Proposed
title: 'Briefs share standing instructions by class: each brief names its classes, and the briefs README holds what every brief of a class must carry'
version: 1
tags:
- record
date: '2026-12-07'
summary: >-
  Instructions that bind every worker of a kind (no email to outside
  services, no luria repair, the devlog report, what a reader may write,
  who commits) live once in the briefs README, under "Standing
  instructions", by class: `all`, and one role of `reader`, `writer` and
  `committer`. Each current brief names its classes in `classes:` and
  points its worker there under its title. A brief may be stricter, never
  looser. A check script fails a current brief that drops the pointer or
  names an undefined class. Rejected: copying each rule into every brief,
  which is how the devlog rule went missing; one generic preamble with no
  classes, which cannot say what a reader may write. The owner, on the
  retrospective of 2026-12-07, asked for "something like the style guide
  mechanism for identifying instructions that should appear in certain
  classes of briefs or all briefs".
---

# ADR-tmp8hac8: Briefs share standing instructions by class: each brief names its classes, and the briefs README holds what every brief of a class must carry

## Context

[ADR-163](ADR-163.md) persisted the briefs delegated workers receive, so that a run's
lessons stay with the brief. Each brief carries its rules in full. Rules
that bind every worker are copied by hand into each brief that remembers
them, and a brief written fresh does not.

The promotion review of 2026-12-07 showed the cost. [ADR-115](ADR-115.md) asks for
devlog notes as the work goes. No current brief mentions devlog notes or
the retrospective, so no worker in that review reported anything a note
could be filed from, and the retrospective found no notes to answer. The owner, on that
retrospective: "this is already our policy. the question is why it
wasn't followed. I suspect we need to add this instruction to some
briefs", and "Maybe we need something like the style guide mechanism for
identifying instructions that should appear in certain classes of briefs
or all briefs?" The owner also asked whether briefs should compose, since
that review rebuilt a brief that earlier audits could have supplied.

The 17 current briefs repeat the same handful of rules with drift. Fifteen
forbid committing, in several wordings; seven forbid sending an email
address, five of them citing [ADR-008](ADR-008.md), some with its full text and some
with a clause; three say to run Python on downloaded files with
`python3 -I`; none mentions devlog notes. What a worker may write is the rule that varies most,
and it varies by kind of worker, not by brief: a reader writes nothing in
the record, a filer writes entries the lead commits ([ADR-139](ADR-139.md)), and one
sweep commits its own branch.

## Decision

1. **Standing instructions live once, in `.claude/briefs/README.md`**,
   under "Standing instructions", one subsection per class.
2. **The classes are `all` and three roles.** `all` binds every worker.
   A brief takes exactly one role: `reader` (changes nothing in the
   record; writes at most the output file its brief names), `writer`
   (creates or edits entries in a tree the lead commits) or `committer`
   (commits its own work on its own branch).
3. **Each current brief names its classes** in its frontmatter
   (`classes: [all, reader]`) and, under its title, tells the worker to
   read those classes first. A brief may repeat a standing instruction or
   make it stricter; it never relaxes one. An exception is stated in the
   brief with its reason.
4. **A rule that should bind a class is added to the README, not to each
   brief.** Adding or changing one is a change to the README in its own
   pull request, which says which briefs it reaches.
5. **The first members** are [ADR-008](ADR-008.md) (no email address to an outside
   service), [ADR-054](ADR-054.md) (no `luria repair`, `link --fix`, `index` or `lint`),
   bare codes, untrusted downloads under `python3 -I`, opening an entry
   before stating what it holds, and a closing "For the retro" section in
   every report, which the lead files as devlog notes tagged `retro`
   ([ADR-115](ADR-115.md)); and, by role, what the worker may write and who commits.
6. **`.github/scripts/brief_classes.py` checks it**: a current brief that
   lacks `all`, names no single role, names a class the README does not
   define, or drops the pointer, fails.

## Alternatives considered

- **Copy each standing rule into every brief.** The status quo. It is how
  the rules drifted and how the devlog rule went missing: a rule added
  later reaches only the briefs someone remembers to edit.
- **One preamble for all workers, no classes.** Covers [ADR-008](ADR-008.md) and the
  devlog rule, but cannot say what a worker may write, which is the rule
  workers most often get wrong and the one that differs by kind.
- **Classes by subject** (promotion, manuscript, exchange). Subject is
  what the brief itself says. The instructions that recur are about what
  a worker may touch, which cuts across subjects.
- **Include the standing text in each brief by a build step.** Keeps one
  source and puts the full text in front of the worker, but adds a
  generated copy of every brief to keep in step. A pointer the worker
  follows is enough while briefs are read by an agent with the tree.

## Consequences

The first application is this pull request:

- the README gains "Standing instructions" with the four classes, a
  `classes:` line in its frontmatter specification, and a step telling
  the lead to file each report's "For the retro" items;
- the 17 current briefs gain `classes:` and the pointer: ten readers
  (owner-choice-lean, promotion-look, restatement-proposals,
  exchange-ledger, judge-novelty, cross-line-compile, manuscript-outline,
  motivating-draft-audit, black-sheep-recheck, summary-from-view), six
  writers (exchange-filing, expected-readings, register-works,
  judge-delegation, exec-promote, provenance-repair) and one committer
  (membership-sweep). The retired summary-polish is left as it stands;
- the check and its tests (7 passing; the check passes on the tree).

The briefs' own copies of standing rules are left in place: a repeat is
harmless, and removing them is a sweep for when each brief is next
revised. The check is run by hand until it is wired into docs-check,
which waits on the pull request that adds the retired-citation gate to
the same job.

The rule on where a worker's report goes, the next decision, joins the
`all` class.

This is a first step to the compositionality the owner asked about:
briefs share rules by class. Sharing whole procedures between briefs, so
that a new review starts from an old one's brief, is not decided here.
