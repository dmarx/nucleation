---
status: Draft
title: 'The luria 2.2.0 bump: the how-to followed, what it left uncovered, and what review caught'
tags:
- record
- mechanism
date: '2026-12-20'
reviews:
- ADR-tmp8xr8x
- ADR-054
- ADR-184
- ADR-183
- ADR-121
- ADR-192
pull_requests:
- https://github.com/dmarx/nucleation/pull/1125
discussions:
- https://github.com/dmarx/nucleation/pull/1125#issuecomment-7880298969
- https://claude.ai/code/session_01Hcmtbu6b85WG496KxWbWqr
summary: >-
  At the owner's word of 2026-12-20 ("add a retrospective to this PR as
  well"). It reviews one change: the bump of luria from 2.0.0 to 2.2.0, done
  by luria's how-to on declared status meanings ([ADR-tmp8xr8x](../decisions.d/ADR-tmp8xr8x.md)). The upgrades
  ran as documented, and their dry runs reproduced the how-to's numbers,
  which made them a check as well as a scope. What the how-to could not
  cover was found by reading around it: the comments the upgrades drop, a
  local script that read a removed function, and briefs that taught the old
  directive. What went wrong was a gated status list copied from the script
  instead of read off the schemes, which the owner's review caught. A
  matching-rows check could not have caught it. The review's request to
  delete the old keys was declined on evidence: 2.2.0 still reads them. Three
  recommendations: after a bump, grep the record's own tooling for every
  removed name; derive lists from the schemes rather than copying them;
  and test that a config keeps its meaning, not only that it loads.
---
<!-- pattern-ok-file: retired-citations ADR-tmp8xr8x, RETRO-019 — Proposed and Draft; the decision this reviews, and the last retrospective, whose period this one does not cover -->

# RETRO-tmpwi9fq: The luria 2.2.0 bump: the how-to followed, what it left uncovered, and what review caught

## What it covers

One pull request, https://github.com/dmarx/nucleation/pull/1125, from the
owner's request of 2026-12-20, "bump luria to 2.2.0 and follow the upgrade
instructions", through the owner's review on the pull request and the
revision it prompted. The decision is [ADR-tmp8xr8x](../decisions.d/ADR-tmp8xr8x.md). The devlog note it
answers is the one filed in the same pull request (below). The devlog notes
filed since [RETRO-019](RETRO-019.md) by other work are left to a session retrospective.

The work, in order:

- Moved the arXiv title check into the `luria-sources` extension, since
  luria 2.2.0 refuses to load the old keys.
- Ran three upgrades: `retired-citations`, which rewrote 11,589 directives
  in 7,945 files; `retired-premises`, which replaced a failure with a
  baseline of 36; and `declared-meanings`.
- Left the how-to's step 3, what the checks should mean, to the owner.
- Replaced a local script with a declared pattern.
- Rewrote eleven worker instructions.
- Bumped the pins in three workflows.
- Merged nothing until the owner had reviewed.

## What went well, and why

- **The how-to's numbers were a test.** luria's how-to took this record as
  its worked example, and each dry run printed the same counts: 11,589
  directives, 7,945 files, 3,840 pairs and 36 premises. A dry run scoped
  the change, as [ADR-184](../decisions.d/ADR-184.md) asks, and it also showed that the tree was the one
  the instructions were written for. Where a migration guide gives
  numbers, compare them.
- **Comparing the config as parsed data made a whole-file rewrite
  reviewable.** The upgrades rewrote `luria.yaml` whole and unwrapped its
  blurbs. Loading the before and after as YAML and diffing the trees showed
  only the intended keys. A count of comment lines found the comments that
  were lost. The owner's review compared the files the same way,
  independently, and reached the same result.
- **The gate was checked for passing vacuously.** A gate that reports zero
  findings may simply match nothing. The new pattern's raw matches were
  read before its zero was accepted: four citations, all acknowledged.
- **CI was left to run the full lint ([ADR-054](../decisions.d/ADR-054.md)).** Locally, only narrow calls
  were made (config load, pattern findings, tests of the touched tools). The
  pull request's docs-check ran the first full lint and verify on 2.2.0.
  Its counts were compared, class by class, with the last 2.0.0 run.
  Identifiers went from 612 to 611; every other class was unchanged, except
  the directives that apply to nothing, which the repair pruned from 22 to 12.
- **The merge was held, not taken.** [ADR-121](../decisions.d/ADR-121.md) lets the assistant merge its
  own green pull request into staging. Four older pull requests into
  staging would meet a lint on which `inactive-ok` excuses nothing. That
  blast radius was put to the owner, who reviewed before the merge.

## What did not go well

- **A list was copied rather than derived.** The script being replaced
  listed Superseded, Rejected, Retracted and Dissolved. The new pattern
  copied the list. `Retracted` is in no vocabulary here, and LEAD's
  `Dropped` was missing, so a brief citing a dropped lead would have passed.
  The check run, that the pattern's rows matched the script's, could not
  find this, because the same list gives the same rows. The owner's review
  found it, citing [LU-DP-003](https://github.com/dmarx/luria/blob/main/docs/design-principles.md#dp-3).
- **Some blurbs described history.** The upgrades' blurbs ("as the
  built-in check did", "what the built-in citation check read") were
  kept. They say what luria used to do, not what each thing is, against
  [LU-DP-017](https://github.com/dmarx/luria/blob/main/docs/design-principles.md#dp-17). Review caught these too.
- **The CI repair was not pulled before the next commit.** The bot's repair
  landed on the branch while the CI wait ran. The next push was refused,
  and the repair was merged in afterwards. CLAUDE.md already says to pull
  before each push; the wait made it easy to forget.

## What was declined in review, and why

The review asked to delete `active`, `also_citable` and `retires_on` now,
so that the next bump is trivial. Loading the config without them
succeeded. But 2.2.0 still reads `active`, and it defaults to `Active`.
Seven schemes have another in-force word: NOTE `Read`, QUESTION and LEAD
`Open`, POSTMORTEM and RETRO `Accepted`, SYNTHESIS and EXEC `Current`.
Deleting the key would have changed the in-force facts the invariants
read, each document's in-force flag, and `luria new`'s default status.
luria's current how-to puts the deletion after the move to the release
that refuses the keys. The deletion waits for that bump. Had the test been
whether the config loads, the wrong change would have passed it.

## Recommendations

1. **After a luria bump, grep the record's own tooling and instructions
   for every name the changelog removes**, including functions, directives
   and keys: `.github/scripts/`, `.claude/`, `scratch/tools/`, the view
   templates. A migration guide covers the record's configuration, not
   the scripts the record wrote. Here that grep found a script that would
   have crashed CI, and eleven instructions teaching a directive that now
   excuses nothing.
2. **Read a status list off the schemes; don't copy it.** Where a pattern,
   script or brief needs the statuses of a kind, declare the group on each
   scheme and name the group ([LU-DP-003](https://github.com/dmarx/luria/blob/main/docs/design-principles.md#dp-3)). A comparison with the thing being
   replaced checks the port, not the list.
3. **Test that a configuration means the same, not only that it loads.**
   For a key with a default, compare the values it resolves to before and
   after removal, per scheme. Here that was one line of Python.
4. **Settle step 3 before the next bump.** The working-documents gate now
   reads the `retired` groups. Those groups hold statuses [ADR-192](../decisions.d/ADR-192.md) calls
   soundly citable: Answered, Done, Unavailable, Unfetched. Which words
   `retired` holds is the owner's choice, and it decides both checks.

## The devlog notes it answers

- **2026-12-20, 03:15**, "Following luria 2.2's upgrade how-to left three
  things it does not name". Its "for next time" is recommendation 1. Its
  section on review is the first item under what did not go well, and the
  section on what was declined.

No note is tagged `earmarked` ([ADR-126](../decisions.d/ADR-126.md)).

## What it does not say

It does not assess whether luria's carried-over meanings are the right
ones for this record. That is step 3 of the how-to, put to the owner in
the pull request. It does not review the session's other work, the
readings filed in https://github.com/dmarx/nucleation/pull/1123.
