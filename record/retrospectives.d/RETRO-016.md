---
number: 16
status: Draft
formerly:
- RETRO-tmp9jbms
title: 'The session of 2026-12-05: luria checks built and released, a reading filed, a batch merged into staging, and a promotion that never came back'
short_label: "Session of 5 Dec"
tags:
- record
- mechanism
date: '2026-12-05'
reviews:
- ADR-054
- ADR-068
- ADR-116
- ADR-121
- ADR-128
- ADR-154
pull_requests:
- https://github.com/dmarx/nucleation/pull/955
- https://github.com/dmarx/nucleation/pull/956
- https://github.com/dmarx/nucleation/pull/957
- https://github.com/dmarx/nucleation/pull/958
- https://github.com/dmarx/nucleation/pull/959
- https://github.com/dmarx/nucleation/pull/960
- https://github.com/dmarx/nucleation/pull/961
- https://github.com/dmarx/nucleation/pull/962
- https://github.com/dmarx/nucleation/pull/963
- https://github.com/dmarx/nucleation/pull/964
- https://github.com/dmarx/nucleation/pull/965
- https://github.com/dmarx/nucleation/pull/966
- https://github.com/dmarx/nucleation/pull/967
- https://github.com/dmarx/nucleation/pull/968
- https://github.com/dmarx/nucleation/pull/969
- https://github.com/dmarx/luria/pull/424
- https://github.com/dmarx/luria/pull/426
- https://github.com/dmarx/luria/pull/427
- https://github.com/dmarx/luria/pull/428
discussions:
- https://claude.ai/code/session_01HcmtbtNU4nUou1dD9CjCk9
summary: >-
  At the owner's word of 2026-12-05 ("retro"). It reviews one session,
  with the dialectic regime off. In it, three luria features were built
  and released, the record's converse drift was found by one of them and
  fixed, its relations were moved into a registry, a paper was filed and
  read, and fifteen pull requests were merged into staging, along with a
  back-merge of main. What went well: building the check before fixing
  the drift; verifying the registry rewrite on the text it would write;
  and offering the bearing of a reading as a choice, which the owner
  answered in a word. What did not: a config change crashed CI's repair
  because it was checked only at config level; the batch merge met
  conflicts that could have been predicted from shared files; four lint
  failures were the assistant's own and avoidable; and an owner-merged
  promotion was never brought back into staging, which hid five stale
  codes and a duplicate registration until the next promotion conflicted.
  The wording is the assistant's (Claude, in this session).
---

# RETRO-016: The session of 2026-12-05: luria checks built and released, a reading filed, a batch merged into staging, and a promotion that never came back

## What it covers

One session with the dialectic regime off ([ADR-127](../decisions.d/ADR-127.md)), on 2026-12-05, after
[RETRO-015](RETRO-015.md). In order:

- **The filing of "Consolidate Luria Config"** ([#960](https://github.com/dmarx/nucleation/issues/960)), and the luria work it
  proposed. A registry issue (luria issue 423) and a check for converses that
  differ across schemes (`divergent-relations`, luria pull request 424,
  released in 1.18). At the owner's word ("implement the luria feature first
  and then use that to find the drift for you"), the check found the
  record's converse drift, fixed in [#961](https://github.com/dmarx/nucleation/issues/961). Then came scoped
  acknowledgements (luria 426), the registry with its upgrade command
  (luria 427, released in 1.19) and an issue on derived vocabularies (luria
  issue 425). In the record, the pins moved ([#962](https://github.com/dmarx/nucleation/issues/962), [#963](https://github.com/dmarx/nucleation/issues/963)) and the config was
  migrated to the registry ([#964](https://github.com/dmarx/nucleation/issues/964)).
- **A crash and its fix.** Adding a converse to a relation whose targets
  include the anthology crashed CI's repair (`KeyError: 'ANTH'`). It was
  fixed in luria 428 and released as 1.20.0.
- **Lead triage** ([#955](https://github.com/dmarx/nucleation/issues/955)–[#959](https://github.com/dmarx/nucleation/issues/959)): numeric priority, delegation, a publication
  method and three novelty flags, with their sweeps.
- **A reading.** Jayshree et al., "Causal Claim-to-Trust Graph", filed and
  read ([#965](https://github.com/dmarx/nucleation/issues/965)). At the owner's suggestion it gained a lead adapting its design
  to [CASE-253](../cases.d/CASE-253.md) ([LEAD-377](../leads.d/LEAD-377.md)). At the owner's ruling it was treated as
  evidence on [QUESTION-458](../questions.d/QUESTION-458.md) ([#968](https://github.com/dmarx/nucleation/issues/968)), and a note was added to [CASE-453](../cases.d/CASE-453.md)
  ([#966](https://github.com/dmarx/nucleation/issues/966)).
- **Merging.** At the owner's word ("merge whatever you think's ready"), ten
  pull requests merged into staging, five of them retargeted from stacks.
  The owner adopted four decisions ([#967](https://github.com/dmarx/nucleation/issues/967)). The promotion conflict was fixed
  by a back-merge of main ([#969](https://github.com/dmarx/nucleation/issues/969)), which also retired a duplicate
  registration ([LIT-3480](../literature.d/LIT-3480.md), [THEORY-2465](../theory.d/THEORY-2465.md)).

[ADR-110](../decisions.d/ADR-110.md)'s triggers met: a batch closing, and configuration changes
(`relations:`, `fields:`, the scoped `divergent_relations`) used.

## What went well, and why

- **The check was built before the fix.** The owner redirected a hand fix
  of converse drift into a luria check, then used the check to find the
  drift. The fix in [#961](https://github.com/dmarx/nucleation/issues/961) covered every scheme's `superseded_by`, plus
  `bears_on` on two schemes. A hand search would have had to know where to
  look, and the check stays to catch the next drift. Keep: when the owner
  asks for a fix whose scope is "wherever this happens", build the finder
  first.
- **The registry rewrite was verified on what it would write.** The upgrade
  compares the declarations the rewritten text loads to with the original's,
  scheme by scheme, before writing (`signature`). Two wrong assumptions in
  the planner were caught by it before release: remote targets refused, and
  relations split by `required`. The migrated `luria.yaml` loaded to the
  same declarations, and 67 comments were kept. Verifying the output, not
  the plan, is why the migration needed no follow-up fix.
- **A reading's bearing was offered as a choice.** The paper was filed as a
  parallel to [QUESTION-458](../questions.d/QUESTION-458.md), with no edge, and the alternative was named. The
  owner answered it in one line ("treat it as evidence, add the
  bears_on"), and the change took one small pull request.
- **[ADR-128](../decisions.d/ADR-128.md)'s marked sections were applied on first use.** [#954](https://github.com/dmarx/nucleation/issues/954)'s
  description gained opened, batch and choices sections. Each write read the
  body just before and compared it with the read copy. The owner's two
  rulings were recorded there and ticked.
- **The cause of the stale promotion was found, not patched around.** The
  back-merge fixed the conflict. Asking why main was ahead found the gap in
  the process, below.

## What did not go well

1. **A config change was checked only at config level, and CI's repair
   crashed** (the devlog note of 2026-12-05, 05:33). Adding a converse to
   `LIT.superseded_by`, whose targets include `ANTH`, crashed the document
   scan in `luria repair` on [#961](https://github.com/dmarx/nucleation/issues/961) and [#964](https://github.com/dmarx/nucleation/issues/964). My checks loaded the config and
   read the divergence rows, and neither reads a document. I had also told
   the owner that luria skips remote codes. That held only for converse
   completion, not for the scan. Cost: a luria release (1.20.0) and a
   round of CI on three pull requests.
2. **The batch merge met conflicts that could have been predicted.** [#958](https://github.com/dmarx/nucleation/issues/958)
   conflicted with [#964](https://github.com/dmarx/nucleation/issues/964), both editing `luria.yaml`'s topics. [#960](https://github.com/dmarx/nucleation/issues/960) conflicted
   with [#965](https://github.com/dmarx/nucleation/issues/965), both appending a dated note to [QUESTION-458](../questions.d/QUESTION-458.md). [RETRO-015](RETRO-015.md) had
   found the same: filings that annotate the same entries conflict on merge.
   I merged in stack order without first listing which pull requests touch
   the same files, so each conflict was met in turn and cost a CI round.
3. **Four lint failures were mine and avoidable.**
   - Quoted H1 headings from my lead generator ([#956](https://github.com/dmarx/nucleation/issues/956)).
   - A code in a lead's title ([LEAD-374](../leads.d/LEAD-374.md), [#960](https://github.com/dmarx/nucleation/issues/960)), against the
     read-and-file skill's rule that titles carry no codes.
   - A history entry put first, not last ([LIT-3480](../literature.d/LIT-3480.md), [#969](https://github.com/dmarx/nucleation/issues/969)).
   - A scripted edit that matched text from before CI's repair. The repair
     had turned the codes into links, so the edit failed its assertion, and
     the commit went out without it, to be fixed in a second commit ([#966](https://github.com/dmarx/nucleation/issues/966)).

   Each failure cost a CI run of several minutes. The first three are rules
   lint states. The fourth is the bot's repair changing text under a
   scripted edit.
4. **A promotion the owner merged was never brought back into staging.**
   The owner merged the promotion pull request [#947](https://github.com/dmarx/nucleation/issues/947) by hand on 2026-12-05 at
   00:16. Main's docs workflow then concretized the batch's codes and
   regenerated the views, in a commit marked `[skip ci]`. Only the Promote
   workflow back-merges main into staging, and its next run had nothing to
   promote, so its back-merge job was skipped. Staging went on diverged.
   Three things followed:
   - [#954](https://github.com/dmarx/nucleation/issues/954) conflicted;
   - five temporary codes were still cited on staging after main had
     renamed them;
   - a work registered twice on 2026-12-04 ([LIT-3480](../literature.d/LIT-3480.md) and [LIT-3484](../literature.d/LIT-3484.md), one
     DOI) became a lint violation only when both histories met in [#969](https://github.com/dmarx/nucleation/issues/969).

   Not established here: why staging's lint did not flag the pair before
   the promotion, and how the second registration got past [ADR-154](../decisions.d/ADR-154.md)'s search
   of open pull requests.
5. **The merge classifier and a late go-ahead.** One merge into staging was
   denied earlier in the session, and [#963](https://github.com/dmarx/nucleation/issues/963) waited for the owner as a result.
   The rule held, but the stacked pull requests below it waited too.

## Recommendations

1. **After a change to `luria.yaml` that adds or alters a reference, run the
   document scan once locally** (`ref_status.scan()`), as the devlog note
   says. [ADR-054](../decisions.d/ADR-054.md) keeps repair and lint in CI. This scan is narrow and reads
   documents, which config-level checks do not.
2. **Before merging a batch, list the files each pull request touches, and
   merge those that share files consecutively.** Merge staging into each
   later one before its turn, and watch especially for dated notes on the
   same entry and edits to `luria.yaml`. A small script over the pull
   requests' file lists would do. The read-and-file skill or a merge brief
   is the place for it, in the pull request of the next batch that uses it.
3. **Check the entries a pull request touched before pushing, beyond the
   title**: `check_title`, no code in a title or H1, and history ascending
   and ending at `version`. This is the narrow local check the skill already
   allows. And after CI's repair, match an edit on the code, not the
   surrounding text, since the repair rewrites codes as links.
4. **Back-merge after any merge into main, not only the Promote workflow's.**
   Either main's docs workflow opens a back-merge pull request after it
   concretizes, or the assistant checks, at the start of a session and
   before merging into staging, that staging is not behind main
   (`compare/main...staging`, `behind_by` 0). The first is a CI change and
   waits for the owner; the second can start now. The owner deferred the choice to a
   revisit of the workflow, tracked in issue [#971](https://github.com/dmarx/nucleation/issues/971).
5. **When a reading is a controlled study of the same mechanism in another
   domain, file the evidence edge as the leading alternative**, not the
   no-edge parallel. The skill's "an analogy gets a note and no edge" fits a
   passing resemblance. The owner's ruling here suggests a cross-domain
   test of the same coupling counts as evidence. A change to the skill's
   wording would go with the next filing that applies it.

## The devlog notes it answers

No note was earmarked since [RETRO-015](RETRO-015.md).

- 2026-12-05, 05:33: the remote-converse crash. Answered by what did not
  go well 1 and recommendation 1.
- 2026-12-02, 03:29 and 21:50 are from an earlier session, as [RETRO-015](RETRO-015.md)
  said, and are left for its review.

## What it does not say

It does not judge the filings' content or the decisions adopted, which are
the owner's. It does not say whether the owner should stop merging
promotion pull requests by hand. Recommendation 4 makes that path safe
either way.
