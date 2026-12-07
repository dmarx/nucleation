---
status: Proposed
title: "Working practices from the retrospective of 2026-12-07: cite a rule by its code, read a view's oddity as a signal, say when a filing is dropped, open the entry before stating its facts, scope a scripted change"
version: 1
tags:
- record
- mechanism
date: '2026-12-07'
summary: >-
  Five working practices, from [RETRO-tmplq2rz](../retrospectives.d/RETRO-tmplq2rz.md) as revised at the owner's
  response of 2026-12-07: a clause, brief or filing that relies on a rule
  cites the rule's code, so luria finds the reliance when the rule
  changes, and a superseding pull request searches for the old rule's
  wording all the same; an unwanted result in a view is a signal that its
  query may need refining, and a view that is an item's only problem is
  fixed in its template; a planned filing that is dropped is said, with
  why, in the turn; an entry is opened before its voice, kind or
  membership is stated; a scripted change is scoped before it runs.
  Rejected: checking an entry's dependencies by hand before setting it
  Active, which is the linter's work; a fixed rule that scripted repairs
  touch only the pull request's files; a fixed rule that views, never
  data, change.
---

# ADR-tmpqtcdk: Working practices from the retrospective of 2026-12-07: cite a rule by its code, read a view's oddity as a signal, say when a filing is dropped, open the entry before stating its facts, scope a scripted change

## Context

[RETRO-tmplq2rz](../retrospectives.d/RETRO-tmplq2rz.md) reviewed the session of 2026-12-06 and 07. Its draft made
six recommendations, and the owner answered each on 2026-12-07 (the
RETRO quotes the answers). The failures behind them:

- [ADR-104](ADR-104.md)'s caution survived its supersession by [ADR-tmpwc5v5](ADR-tmpwc5v5.md) in clauses
  of [ADR-144](ADR-144.md), [ADR-145](ADR-145.md), [ADR-147](ADR-147.md) and the write-manuscript skill that carried
  it without its code, so a sweep worker obeyed it and held back claims
  the owner had already ruled members (the devlog note of 2026-12-07,
  03:26). The owner: "if you or a filing agent sees justification to
  invoke a rule's wording like this, the code should be cited to make the
  invocation discoverable in the event of modification like this. one of
  the main value adds of luria is to take care of this sort of thing for
  us."
- Retired entries were hidden from work pages by deleting their `works`,
  when the view could filter them by status (the devlog note of
  2026-12-07, 05:13; [ADR-tmpwc5v5](ADR-tmpwc5v5.md) v3).
- A LEAD the schema refused was dropped without a word (the devlog note
  of 2026-12-07, 00:21).
- Three statements about entries were made from search hits or memory and
  were wrong: whose voice two claims were in, a paper called a book, and a
  mention counted as membership.
- A tree-wide regex repair touched files outside its pull request.

## Decision

1. **Cite a rule by its code when relying on it.** A decision, skill,
   brief, filing or note that applies a rule, or holds back because of
   one, names the rule's code where it does so. A paraphrase without the
   code is invisible to the record's relations and to a search by code;
   with it, luria's references, converses and views find every reliance
   when the rule is revised or superseded. A brief cites by code each rule
   it carries.
2. **When a rule is superseded, search for its wording as well.** The
   superseding pull request searches the decisions, skills and briefs for
   the old rule's code and for its wording under other names, and revises
   what carries it. Citation by code makes this search short; the
   wording search catches what was written before this decision.
3. **An unwanted result in a view is a signal that the query may need
   refining.** The data may need changing instead, or both. When the view
   is the only problem the item has, fix the view in its template.
4. **Say when a planned filing is dropped, and why, in the turn** it is
   dropped.
5. **Open an entry before stating its voice, kind or membership.** A
   search hit or a memory is a lead, not a finding. [ADR-154](ADR-154.md) says this for
   "not on the record"; it holds for every statement about an entry.
6. **Scope a scripted change before running it**: decide which files it
   may touch from what the change is for. Often that is the pull
   request's own files (`git diff --name-only origin/staging`), sometimes
   the tree.

## Alternatives considered

- **Check an entry's dependencies by hand before setting it Active.**
  The draft retrospective's third recommendation. Rejected by the owner:
  "if it has non-active dependencies, the linter will find them for us.
  let the linter do the work." A CI round is the linter's price.
- **Change a view's query, never its data.** Too definite, the owner
  answered: sometimes the data is what is wrong.
- **Limit scripted repairs to the pull request's files.** "Often good
  advice but not always"; it is a scoping decision, made per change.
- **Rely on the wording search alone.** It is what failed: the clauses
  that carried [ADR-104](ADR-104.md)'s caution did not use its words.
- **Status quo.** The failures above recur.

## Consequences

- Briefs and skills gain codes where they carry rules. The first
  application is this pull request: CLAUDE.md's "Working" section states
  the practices; the briefs' README makes citing by code part of how a
  brief is written; and the membership-sweep brief (v5) cites [ADR-054](ADR-054.md) and
  [ADR-008](ADR-008.md) where it carried them uncited.
- The other briefs and the skills are not swept here. Each gains codes
  when next revised.
- Nothing here changes `luria.yaml` or what lint checks.
