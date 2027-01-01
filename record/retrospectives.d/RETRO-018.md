---
number: 18
status: Draft
formerly:
- RETRO-tmp2tgf8
title: 'The session of 2026-12-07, continued: the retro''s recommendations filed, and the first promotion review of the manuscript-cited entries'
short_label: "First promotion review"
tags:
- record
- mechanism
date: '2026-12-07'
reviews:
- ADR-187
- ADR-163
- ADR-049
- ADR-179
- ADR-115
- ADR-182
- ADR-184
- ADR-128
pull_requests:
- https://github.com/dmarx/nucleation/pull/1005
- https://github.com/dmarx/nucleation/pull/1006
- https://github.com/dmarx/nucleation/pull/1007
- https://github.com/dmarx/nucleation/pull/1008
- https://github.com/dmarx/nucleation/pull/1009
- https://github.com/dmarx/nucleation/pull/1010
- https://github.com/dmarx/nucleation/pull/1011
- https://github.com/dmarx/nucleation/pull/1012
- https://github.com/dmarx/nucleation/pull/1013
discussions:
- https://claude.ai/code/session_01HcmtbrJuCyEXLKrTjqqxfW
summary: >-
  At the owner's word of 2026-12-07 ("merge 1013 when green, then retro").
  It reviews the rest of the session [RETRO-017](RETRO-017.md) covered: that retro's
  recommendations filed as six decisions, and the first promotion review
  of the entries the manuscripts cite, with its follow-up. The review
  promoted 709 entries without a red build. What went wrong was mostly
  bookkeeping: a pre-sort that saved nothing, counts that named no list,
  briefs written from memory of the rules, and promoted entries whose text
  still speaks as Proposed.
---
<!-- pattern-ok-file: retired-citations ADR-047 — Superseded; named by a review of work done under it -->

# RETRO-018: The session of 2026-12-07, continued: the retro's recommendations filed, and the first promotion review of the manuscript-cited entries

## What it covers

The rest of the session [RETRO-017](RETRO-017.md) reviewed, from dmarx/nucleation#1005 to
[#1013](https://github.com/dmarx/nucleation/issues/1013), with the dialectic regime on. In order:

- **[RETRO-017](RETRO-017.md) and its response** ([#1005](https://github.com/dmarx/nucleation/issues/1005), [#1007](https://github.com/dmarx/nucleation/issues/1007)). The owner corrected four
  of its recommendations. One was withdrawn ("let the linter do the work"),
  one softened, one reframed, and a converse was added: cite a rule by its
  code.
- **The recommendations as decisions** ([#1008](https://github.com/dmarx/nucleation/issues/1008), [#1009](https://github.com/dmarx/nucleation/issues/1009)). At the owner's word
  they became six ADRs, not one: [ADR-181](../decisions.d/ADR-181.md), 182, 183, 184, 185 and 186. All
  were adopted, and [#972](https://github.com/dmarx/nucleation/issues/972) was promoted to main.
- **Temporary codes in views and briefs** ([#1010](https://github.com/dmarx/nucleation/issues/1010)). The promotion left them
  behind, so `code.globs` was widened and the templates repaired.
- **The promotion review** ([#1011](https://github.com/dmarx/nucleation/issues/1011)). [ADR-187](../decisions.d/ADR-187.md) (an entry worked into a
  manuscript's argument is held) came with the `promotion-review` skill,
  three briefs and a gathering script. Workers read 1,039 entries. At the
  owner's word, 659 were promoted, 13 premises were promoted, and eight
  questions were set Answered.
- **Its follow-up** ([#1013](https://github.com/dmarx/nucleation/issues/1013)):
  - eleven misplaced premise edges moved;
  - four corrections written in;
  - seven LEADs filed for untested tests;
  - 37 entries promoted;
  - two questions split.

## What went well, and why

1. **A ruling mid-run reached the work already running.** The owner ruled
   "promote them and move the untested defeaters into LEADs" while six
   workers were reading. The brief went to v2 in the same pull request,
   the 24 entries that might only be waiting were read again under it, and
   10 of them moved to promote. Neither the ruling nor the run was lost,
   because the brief, not the conversation, carried the rule ([ADR-163](../decisions.d/ADR-163.md)).
2. **Every row was read, and the script only gathered.** The pre-sort
   proved a poor guide (point 1 below). Because workers read every entry
   and its objections ([ADR-181](../decisions.d/ADR-181.md)), the verdicts did not inherit the
   script's errors. The compile resolved premises across shards on
   `rests_on` and `grounds` only, the relations the lint checks, so
   "promote" meant "will pass".
3. **Lint consequences were caught before CI, not by it.** Each batch was
   checked by script for the three failing patterns before it was pushed.
   That turned up 6, then 8, then 3 Open questions that would fail
   `answered_but_open`. Each time, the answers were held and the question
   was put to the owner, and no push went red on a pattern.
4. **The cheapest remedy came from checking the edges, not the
   premises.** Asked to "check the premises for the 100", the second
   worker also asked whether each dependent really rests on its premise.
   About twenty did not. Moving eleven of them, each read in the
   dependent's text first, freed entries without changing any premise's
   standing.
5. **Owner-directed work was held rather than undone.** The worker
   recommended dropping six edges to expected readings. They had been
   added at the owner's direction of 2026-12-02, so they went to the owner
   as a question. The edges whose premise the follow-up promoted anyway
   were left alone, as out of scope ([ADR-184](../decisions.d/ADR-184.md)).
6. **Grouping was the owner's signal, and it was taken.** The six
   practices filed as one ADR became six on the owner's word: "grouping
   should be an indicator that we suspect that future changes would
   impact all members of the group together".

## What did not go well

1. **The script's pre-sort was a poor guide.** Its "promote" and "look"
   piles bore little relation to the verdicts: every pile needed reading,
   and the "blocked" rows used `uses` and `presupposes`, which lint does
   not check. The skill's first step treats the pre-sort as a guide; the
   run showed it saves nothing.
2. **Three brief flaws in a day.**
   - `promotion-look` v1 counted a note that only waits on a test as being
     against an entry, until the owner ruled otherwise.
   - `restatement-proposals` v1 cited [ADR-047](../decisions.d/ADR-047.md), which had been Superseded
     by [ADR-057](../decisions.d/ADR-057.md) since October.
   - `promotion-look` v2 still treated `role: counter` as unheld, though
     44 counters are Active after the follow-up (v3).

   The second flaw is the one [ADR-182](../decisions.d/ADR-182.md) names: a rule's wording carried
   forward under its old code. It was in a brief because briefs are
   written from memory of the rules. The owner's earlier word applies:
   the linter could catch citations of retired entries in briefs, now
   that `.claude/briefs/*.md` is in `code.globs`.
3. **The questions an Active answer would trip were found three times.**
   The first compile listed six, folding in the nine claims added two, and
   the follow-up's promotions turned up three more. The compile computed
   them once and was not rerun after the verdicts changed. The check
   before each push caught every one, but late each time.
4. **"The 100" was never a fixed set.** The held count drifted: 100, then
   99, then 94 plus new conditionals. The premise check's input named 72
   dependents, not 100. The compile's `held_by` mixed premises left with
   reasons, unreviewed premises and chains through held entries, so a
   number given to the owner did not name a list that could be checked.
5. **Promoted entries still speak as Proposed.** Many of the 709 say
   "adopting it is the owner's call", or give a reason they stay Proposed.
   Four were corrected in the change that promoted them; the rest stand.
   A bulk promotion leaves its own text stale, and nothing in the skill
   says so.
6. **Worker reports were extracted by guesswork.** One extraction
   returned an empty string. Another returned the brief, which a worker
   had read, because it too contained the marker text searched for. Each
   was caught on inspection and redone. A report the lead cannot find
   reliably is a report it may misquote.
7. **A statement in a checklist was not checked before it was written.**
   The checklist of [#1011](https://github.com/dmarx/nucleation/issues/1011) said the promote list "includes [ADR-187](../decisions.d/ADR-187.md)
   itself"; it did not. It was caught and removed within the turn
   ([ADR-181](../decisions.d/ADR-181.md)).
8. **No devlog note was filed during the work.** [ADR-115](../decisions.d/ADR-115.md) asks for notes as
   the work goes, and this stretch filed none. The points above come from
   the transcript, which is the slower and less reliable source.

## Recommendations

1. **Compute the lint consequences on every compile.** The promotion
   review's compile should report, each time it runs, the Open questions a
   proposed promotion would answer and any inverted premise or ground. A
   change to the skill's step 1, not a decision.
2. **Drop the pre-sort, or make it the lint relations alone.** If the
   script sorts at all, it should sort on what lint checks (`rests_on`,
   `grounds`, `answers`) and say that it decides nothing. A change to the
   script and the skill.
3. **Give "held" a list, not a count.** Report held entries by what holds
   them: a premise left with a reason, a premise not reviewed, or a chain.
   Then a ruling on "the 100" names entries.
4. **Sweep promoted entries' text in the same pull request.** After a bulk
   promotion, find the sentences that give a reason for being Proposed or
   leave adoption to the owner, and correct or remove them, citing the
   promotion. A step for the skill.
5. **Let the linter check briefs' citations.** Briefs are now in
   `code.globs`. A citation of a Superseded or Rejected ADR in a brief is
   the same fault as one in a record entry, and the linter can find it. A
   question for the owner, since it touches `luria.yaml`.
6. **Ask workers for a fixed first line.** Each brief's report section
   asks the worker to begin its reply with `REPORT: <brief> <shard>`, so
   the lead finds the report mechanically. A change to the briefs'
   README.
7. **File devlog notes as the work goes.** [ADR-115](../decisions.d/ADR-115.md) already says so; this
   stretch shows why: the retro had to be written from the transcript.

## The owner's response

The owner's notes on the pull request, 2026-12-07, quoted against the
points they answer, with what each changes.

- **Point 2, the brief flaws.** "this wasn't the first time we'd done a
  promotion audit like this, so there should have been prior evidence upon
  which to design the brief (if not an already persisted brief to
  leverage). I wonder if we should look at brief compositionality." So it
  was. [ADR-047](../decisions.d/ADR-047.md)'s promotion audit, which [ADR-057](../decisions.d/ADR-057.md)'s status review superseded,
  and [ADR-124](../decisions.d/ADR-124.md)'s adoption review (the `adoption-review` skill) are the same
  procedure for other kinds. The `promotion-review` skill and its brief
  were written fresh, without consulting either. That is a failure of its
  own, the search before filing that [ADR-154](../decisions.d/ADR-154.md) asks for in readings, here
  skipped for tooling. The owner's question, whether a brief can be
  composed from shared parts, is taken up below.
- **Point 5, promoted entries that speak as Proposed.** "again, I think this
  is probably a style guide thing. Promoting an item shouldn't necessitate
  changing prose." This moves the fault upstream: status belongs in the
  field, and prose that restates it goes stale when the field changes.
  Recommendation 4 is answered the same way.
- **Point 6, worker reports.** "workers are supposed to be persisting their
  notes into ephemeral per-worker branches. It's unclear to me where the
  opportunity for confusion even is here. Maybe we need something like the
  style guide mechanism for identifying instructions that should appear in
  certain classes of briefs or all briefs?" Where the confusion came in:
  [ADR-108](../decisions.d/ADR-108.md)'s running notes are written for readers of works, and the
  read-and-file skill says a subagent "may be refused when it writes a file
  named as a report; ask for the report as its reply". So every brief in
  this run asked for the report as a reply, and the lead dug it out of a
  transcript. Neither rule reached these briefs as a rule for all workers.
  The owner's mechanism fits that: instructions tagged for a class of
  briefs, the way a decision is tagged for the style guide.
- **Point 8, no devlog notes.** "as you noted, this is already our policy.
  the question is why it wasn't followed. I suspect we need to add this
  instruction to some briefs." Why it was not followed: [ADR-115](../decisions.d/ADR-115.md)'s devlog
  rule sits in CLAUDE.md, which the lead reads once, while the run's own
  steps were all in the skill and its briefs, which say nothing of it. A
  rule the working document does not carry is a rule a long run forgets.
  The same class-of-briefs mechanism would carry it.
- **Recommendation 1, lint consequences on every compile.** "I'm a fan."
- **Recommendation 4, a sweep of promoted entries' text.** "I guess it's
  worth checking, but I'd prefer if we fixed this upstream. Most of the
  examples here I think are text that shouldn't have been added to those
  items to begin with." Taken as for point 5: the fix is a style rule
  against status in prose, not a sweep after each promotion.
- **Recommendation 5, the linter on briefs.** "make it so". Finding while
  carrying it out: the linter already scans briefs, which have been in
  `code.globs` since dmarx/nucleation#1010. It reports their citations
  under `retired-citations`, [ADR-047](../decisions.d/ADR-047.md) in `restatement-proposals` among them.
  But that class is a warning, and it counts every citation of an entry
  not in force, Proposed entries included: 9,282 sites across the record.
  The brief's fault was reported and invisible. Making it fail needs a
  check that sees only retired documents (Superseded, Rejected) cited from
  briefs and skills. Nine such sites exist today, in three files. The
  check does not exist in luria's configuration as it stands.
- **Recommendation 6, a fixed first line.** "sure I guess that works too,
  but I would've thought they'd be writing their reports to clearly
  labeled file names instead of making the lead guess at an entry in a
  shared document." Taken: a report is a file named for its brief and
  shard, on the worker's branch, as point 6 says.

## The devlog notes it answers

None. No note was filed or earmarked since [RETRO-017](RETRO-017.md) (point 8 above).

## What it does not say

It does not judge [ADR-187](../decisions.d/ADR-187.md) itself, which is Proposed and waits on the
owner. Nor does it weigh the review's verdicts one by one: the curation
entry of 2026-12-07 08:56 holds them with their reasons.
