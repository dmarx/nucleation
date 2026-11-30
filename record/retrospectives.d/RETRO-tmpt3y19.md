---
status: Draft
title: 'The session of 2026-11-28 to 30'
tags:
- record
date: '2026-11-30'
reviews:
- ADR-127
- ADR-121
- ADR-116
- ADR-071
- ADR-057
- ADR-058
- ADR-065
prompted:
- ADR-156
- ADR-157
- ADR-158
- ADR-159
- ADR-160
- ADR-tmpp4mz4
pull_requests:
- https://github.com/dmarx/nucleation/pull/888
- https://github.com/dmarx/nucleation/pull/889
- https://github.com/dmarx/nucleation/pull/890
- https://github.com/dmarx/nucleation/pull/891
- https://github.com/dmarx/nucleation/pull/892
- https://github.com/dmarx/nucleation/pull/893
- https://github.com/dmarx/nucleation/pull/894
- https://github.com/dmarx/nucleation/pull/895
- https://github.com/dmarx/nucleation/pull/896
- https://github.com/dmarx/nucleation/pull/897
- https://github.com/dmarx/nucleation/pull/898
- https://github.com/dmarx/nucleation/pull/899
- https://github.com/dmarx/nucleation/pull/884
discussions:
- https://claude.ai/code/session_01HcmtbuwaQyg1vwHz8XzedR
summary: >-
  At the owner's word of 2026-11-30 ("retro"). It reviews one session, from
  filing two ChatGPT exchanges through the first executive summary, the
  status review of organizational affect, the style guide, the warrant for
  readings, and a promotion that needed two back-merges to land. What went
  well: the owner's corrections became rules inside the pull request that
  surfaced them, each demonstrated there; the status review ran as five
  parallel read-only reviewers who caught real errors, and promoted ten
  entries with every one kept back saying why; and counting on staging
  before concluding twice corrected a wrong theory. What went wrong: a
  promotion's back-merge sat unmerged for two days inside a session pull
  request, so Promote failed and three merges each needed temporary codes
  carried to concrete ones by hand; too many pull requests touched the
  same entries at once; and six of the assistant's slips reached review
  or main, among them a view added without its docs index entry. It
  recommends a standalone back-merge pull request whenever Promote skips
  one, a tool for carrying temporary codes across a merge, a branch check
  of the docs index against the views, and sequencing units that touch the
  same entries.
---
<!-- inactive-ok-file: ADR-tmpp4mz4 ADR-156 ADR-157 ADR-158 ADR-159 ADR-160 — Proposed or new; the decisions this retrospective reviews or that the session prompted -->

# RETRO-tmpt3y19: The session of 2026-11-28 to 30

## What it covers

One session under the dialectic regime ([ADR-127](../decisions.d/ADR-127.md)), from 2026-11-28 to
2026-11-30, in this order:

- **Filing.** Two ChatGPT exchanges ("Hyper Palatable Foods Explained",
  "Explain Questions Answer Game") filed in [#888](https://github.com/dmarx/nucleation/issues/888), with the feed and record
  demonstration in [#889](https://github.com/dmarx/nucleation/issues/889) and two dialectic batches ([#890](https://github.com/dmarx/nucleation/issues/890), [#894](https://github.com/dmarx/nucleation/issues/894)).
- **A reader's layer.** Executive summaries ([ADR-156](../decisions.d/ADR-156.md)) and the first one,
  [EXEC-001](../summaries.d/EXEC-001.md), revised through two rounds of the owner's review in [#892](https://github.com/dmarx/nucleation/issues/892).
- **A status review** of organizational affect ([#895](https://github.com/dmarx/nucleation/issues/895)): ten promotions.
- **Two decisions on readings.** A reading an adopted term draws on is
  held ([ADR-158](../decisions.d/ADR-158.md)), and readings carry a warrant and are held by the claims'
  test ([ADR-tmpp4mz4](../decisions.d/ADR-tmpp4mz4.md), [#896](https://github.com/dmarx/nucleation/issues/896)).
- **The style guide** ([ADR-157](../decisions.d/ADR-157.md)) with two rules on the assistant's own
  writing ([ADR-159](../decisions.d/ADR-159.md), [ADR-160](../decisions.d/ADR-160.md)) and eight claims persisting their reasoning
  ([#893](https://github.com/dmarx/nucleation/issues/893)).
- **The promotion** of the batch to main, which took [#884](https://github.com/dmarx/nucleation/issues/884)'s back-merge,
  [#898](https://github.com/dmarx/nucleation/issues/898) and [#899](https://github.com/dmarx/nucleation/issues/899) to land.

## What went well, and why

- **Corrections became rules where they arose.** The owner's review of
  [#892](https://github.com/dmarx/nucleation/issues/892) produced, inside [#892](https://github.com/dmarx/nucleation/issues/892): the record's voice and an external reader;
  standing stated in the status vocabulary rather than in "firm";
  load-bearing Proposed entries listed as promotion candidates; gaps
  filled as entries rather than as prose; one summary per synthesis. Each
  went into the decision and was applied in the same diff. The owner's
  instruction "just add the objects to the PR that needs them" was taken
  up at once (devlog note of 2026-11-29, 19:05).
- **The status review's shape worked.** Five read-only reviewers, one
  cluster each, reported with exact text; the coordinator ruled; each
  reviewer applied its own files. The reviews caught errors that a quick
  pass would have promoted:
  - [CLAIM-1508](../claims.d/CLAIM-1508.md)'s unbounded case was false when R_Y ≥ R_X;
  - [CLAIM-1386](../claims.d/CLAIM-1386.md)'s "no overt action" overstated the model;
  - [CASE-405](../cases.d/CASE-405.md) overread non-significant after-agreement terms;
  - [CLAIM-1503](../claims.d/CLAIM-1503.md) turned out stronger than stated, since withdrawal
    cannot tell coupling from individual gain at all.
  Every entry kept Proposed got a note saying what holds it back, and the
  rulings that were the owner's went to checkboxes.
- **Counting before concluding.** Twice a theory was corrected by a count
  on staging before anything was filed: the attribution gap was not in
  the relations, and the 1,234 read-but-Proposed readings were readings,
  not works (devlog note of 2026-11-29, 20:47). The counts are what made
  the owner's diagnosis, that status was carrying evidential strength,
  checkable.
- **The record's own account governed the assistant.** The style rules
  against performed affect and for the outside frame rest on the record's
  claims about sycophancy as reflexive control of an evaluator, and were
  persisted as claims that can be argued with ([#893](https://github.com/dmarx/nucleation/issues/893)).

## What did not go well

- **Back-merge debt.** Promotion [#859](https://github.com/dmarx/nucleation/issues/859)'s back-merge into staging was done
  on 2026-11-28 but carried inside the session pull request [#884](https://github.com/dmarx/nucleation/issues/884), which
  waited two days on the owner's approval of its other work. Meanwhile
  staging moved on under temporary codes main had already concretized.
  The cost:
  - Promote failed;
  - [#884](https://github.com/dmarx/nucleation/issues/884) had 18 conflicts, the promotion's own back-merge was skipped
    when a lint failed, and [#899](https://github.com/dmarx/nucleation/issues/899) had 20 conflicts;
  - each needed temporary codes carried to concrete ones from `formerly:`
    by a script written for the occasion;
  - git's rename detection put one renamed file's frontmatter inside a
    conflict hunk, and taking staging's side dropped its `number:` and
    `formerly:` ([CLAIM-1386](../claims.d/CLAIM-1386.md)). The check caught it before commit.
  [RETRO-012](RETRO-012.md)'s rule, merge commits only, was kept every time. What it does
  not cover is how long a back-merge may wait.
- **Too many open pull requests on the same entries.** [#889](https://github.com/dmarx/nucleation/issues/889), [#891](https://github.com/dmarx/nucleation/issues/891), [#892](https://github.com/dmarx/nucleation/issues/892),
  [#893](https://github.com/dmarx/nucleation/issues/893), [#895](https://github.com/dmarx/nucleation/issues/895), [#896](https://github.com/dmarx/nucleation/issues/896) and [#897](https://github.com/dmarx/nucleation/issues/897) were open together, several touching the
  organizational-affect entries, and each merge into staging made the
  others re-merge.
- **The assistant's slips that reached review or main.**
  1. Splitting objects a pull request needed into separate pull requests,
     corrected by the owner.
  2. A word of its own, "firm", for standing the status vocabulary already
     names.
  3. Conflating LIT and THEORY statuses when reporting a count.
  4. Hand-written link targets in new entries, caught before push.
  5. A view added without its `docs/README.md` index entry, which only
     main's lint caught (devlog note of 2026-11-30, 01:19).
  6. A first code-carrying script that would have rewritten `formerly:`
     lists, stopped before commit.
- **Notification noise.** The assistant's own replies on pull requests
  came back as events under the owner's name, and many turns were spent
  acknowledging them.

## Recommendations

1. **A back-merge is its own unit, merged first.** When Promote skips its
   back-merge, or a promotion pull request conflicts, a pull request that
   only merges main into staging is opened at once, before other work
   merges into staging. A back-merge is never bundled with session work.
   Whether Promote should open it itself is a workflow change for the
   owner.
2. **A tool for carrying temporary codes across a merge.** The scratchpad
   script that rewrites temporary codes from `formerly:`, outside
   `formerly:` lists, in the files a merge brings in, did the same job
   three times. It belongs in luria (or the record's own tools), with the
   check that no file lost its `number:` or `formerly:`.
3. **Check the docs index on a branch.** docs-check on a branch can compare
   `docs/README.md` against the views `luria.yaml` declares without
   generating them.
4. **Sequence units that touch the same entries.** A unit that edits
   entries another open unit edits waits for it, or joins it.
5. **"Objects a pull request needs are filed in it"** is a candidate
   amendment to [ADR-071](../decisions.d/ADR-071.md), for the owner.
6. **The warrant sweep.** [ADR-tmpp4mz4](../decisions.d/ADR-tmpp4mz4.md)'s pilot covered five readings; the
   rest go line by line with each line's status review.

## The devlog notes it answers

- 2026-11-28, 21:53: codes from main in an exchange whose assistant read
  main. Still open; recommendation 2's tool would also map them.
- 2026-11-29, 19:05: objects a pull request needs are filed in it.
  Recommendation 5.
- 2026-11-29, 20:47: readings stayed Proposed because status carried
  evidential strength. Answered by [ADR-tmpp4mz4](../decisions.d/ADR-tmpp4mz4.md).
- 2026-11-30, 01:19: a new view needs its docs index entry. Recommendation
  3.

## What it does not say

It does not judge the decisions it reviews; those are Proposed and the
owner's to adopt. It does not count the session's entries exactly; the
pull requests above hold them.
