---
number: 17
status: Draft
formerly:
- RETRO-tmplq2rz
title: 'The session of 2026-12-06 and 07: an exchange filed, citation made membership, retired entries kept as provenance, and a question split'
short_label: "Session of 6–7 Dec"
tags:
- record
- mechanism
date: '2026-12-07'
reviews:
- ADR-068
- ADR-163
- ADR-104
- ADR-178
- ADR-144
- ADR-179
- ADR-049
- ADR-061
prompted:
- ADR-183
- ADR-182
- ADR-186
- ADR-185
- ADR-181
- ADR-184
pull_requests:
- https://github.com/dmarx/nucleation/pull/978
- https://github.com/dmarx/nucleation/pull/979
- https://github.com/dmarx/nucleation/pull/980
- https://github.com/dmarx/nucleation/pull/981
- https://github.com/dmarx/nucleation/pull/982
- https://github.com/dmarx/nucleation/pull/983
- https://github.com/dmarx/nucleation/pull/984
- https://github.com/dmarx/nucleation/pull/985
- https://github.com/dmarx/nucleation/pull/986
- https://github.com/dmarx/nucleation/pull/987
- https://github.com/dmarx/nucleation/pull/988
- https://github.com/dmarx/nucleation/pull/989
- https://github.com/dmarx/nucleation/pull/990
- https://github.com/dmarx/nucleation/pull/991
- https://github.com/dmarx/nucleation/pull/992
- https://github.com/dmarx/nucleation/pull/993
- https://github.com/dmarx/nucleation/pull/994
- https://github.com/dmarx/nucleation/pull/995
- https://github.com/dmarx/nucleation/pull/996
- https://github.com/dmarx/nucleation/pull/997
- https://github.com/dmarx/nucleation/pull/998
- https://github.com/dmarx/nucleation/pull/999
- https://github.com/dmarx/nucleation/pull/1000
- https://github.com/dmarx/nucleation/pull/1001
- https://github.com/dmarx/nucleation/pull/1002
- https://github.com/dmarx/nucleation/pull/1003
- https://github.com/dmarx/nucleation/pull/1004
discussions:
- https://claude.ai/code/session_01HcmtbrJuCyEXLKrTjqqxfW
summary: >-
  At the owner's word of 2026-12-07 ("file a retro while we wait"). It
  reviews one session, with the dialectic regime on throughout. An
  exchange was filed by eight workers; citation became membership and a
  sweep applied it to every work; retired entries were first stripped of
  their works and then restored when the owner ruled that retiring is by
  status; manuscripts' citations of Rejected arguments passed to new
  holder claims; and a question that could not be called answered was
  split. Most of what went wrong was one reflex in several forms: changing
  data, or holding back, where a query or a standing word already settled
  the matter.
---
<!-- pattern-ok-file: retired-citations ADR-104 — Superseded; named by a review of work done under it -->

# RETRO-017: The session of 2026-12-06 and 07: an exchange filed, citation made membership, retired entries kept as provenance, and a question split

## What it covers

One session, from dmarx/nucleation#978 to [#1004](https://github.com/dmarx/nucleation/issues/1004), with the dialectic regime
on. In order:

- **The advertising exchange** ([#978](https://github.com/dmarx/nucleation/issues/978)–[#987](https://github.com/dmarx/nucleation/issues/987)): the share-API fallback, eight
  filers working one segment each, and the manuscripts placed as works.
- **Citation is membership** ([ADR-178](../decisions.d/ADR-178.md), superseding [ADR-104](../decisions.d/ADR-104.md)) and its
  sweep over every work ([#988](https://github.com/dmarx/nucleation/issues/988)–[#994](https://github.com/dmarx/nucleation/issues/994), brief `membership-sweep` v1 and v2),
  then the gap-fill ruling ([#995](https://github.com/dmarx/nucleation/issues/995)) and U34–U39 ([#996](https://github.com/dmarx/nucleation/issues/996)).
- **Filing what the filer holds as Active** ([ADR-179](../decisions.d/ADR-179.md), [#997](https://github.com/dmarx/nucleation/issues/997)), with a
  new work ([#998](https://github.com/dmarx/nucleation/issues/998)).
- **Retired entries in works**: Superseded citations pass to the successor
  ([#999](https://github.com/dmarx/nucleation/issues/999)); work pages filter retired entries, with a status-tolerant
  section for retired entries bearing on members ([#1000](https://github.com/dmarx/nucleation/issues/1000), the owner's
  design); a manuscript's citation of a Rejected entry passes to an
  in-force holder that acknowledges it ([#1002](https://github.com/dmarx/nucleation/issues/1002)); the sweep that applied it,
  ten holder claims and six THEORYs promoted ([#1003](https://github.com/dmarx/nucleation/issues/1003)).
- **[CLAIM-478](../claims.d/CLAIM-478.md) and [CLAIM-477](../claims.d/CLAIM-477.md) adopted** ([#1001](https://github.com/dmarx/nucleation/issues/1001)), and **[QUESTION-284](../questions.d/QUESTION-284.md) split**
  under [ADR-049](../decisions.d/ADR-049.md), now revised with the split procedure ([#1004](https://github.com/dmarx/nucleation/issues/1004)).

## What went well, and why

1. **The share page's 503 led to a better route, and completeness was
   shown, not assumed** (the devlog note of 2026-12-06, 20:32). Two wrong
   theories (rendering time, bot sniffing) were tested and dropped; the
   JSON endpoint the page itself calls served the whole snapshot. The
   owner's question whether it pages turned into a four-part check now in
   the read-and-file skill, and a confirmed turn count. Keep asking the
   owner to confirm the count: one message, and it closes the question.
2. **Pre-allocated stubs kept eight filers from colliding** (same note).
   Concepts restated across segments were scaffolded once, each with one
   owning filer, and every filer had the table. No duplicate entries came
   back. Keep it for any exchange split across workers.
3. **Each owner ruling became rule text with its first application in the
   same pull request.** "GAP FILLS ARE MEMBERS" went into [ADR-144](../decisions.d/ADR-144.md) v2 and
   the brief's v2; "retiring in the status should be sufficient" into
   [ADR-178](../decisions.d/ADR-178.md) v3, the write-manuscript skill and the brief ([#1002](https://github.com/dmarx/nucleation/issues/1002)); the
   split steps into [ADR-049](../decisions.d/ADR-049.md) v3 with [QUESTION-284](../questions.d/QUESTION-284.md)'s split ([#1004](https://github.com/dmarx/nucleation/issues/1004)). A ruling
   given once does not have to be given again, which is the point of
   [ADR-163](../decisions.d/ADR-163.md)'s "fix the brief in the run that showed its flaw".
4. **Bounded checks before broad claims.** A script over every retired
   entry's history showed the nine claims stripped of works were the only
   ones, so the restoration was complete and could be said to be. The
   same habit caught that [QUESTION-284](../questions.d/QUESTION-284.md) was not answered before it was
   marked so: read against its own wording, the claims answered two
   narrower questions, not the one asked.
5. **The holder claims kept findings apart from failed routes.** Each of
   the ten claims in [#1003](https://github.com/dmarx/nucleation/issues/1003) states the finding a manuscript drew on as a
   proposition, `undercuts` the Rejected ARG ([ADR-061](../decisions.d/ADR-061.md): the ARG is the
   route, the claim is the finding), and carries an "Acknowledgement" and a
   "What it does not say" section. The manuscripts now cite something in
   force without hiding what was rejected.
6. **The owner's question about grounding was answered by changing the
   edges, not by explaining them.** Asked why THEORYs were grounded on
   Rejected ARGs, the answer was that they should not be: they ground on
   the LIT, and the claim grounds on the THEORY. Promoting the THEORYs the
   record had in fact come to hold, at the owner's word that `promote_when`
   is a guide, resolved the lint and the confusion together.

## What did not go well

1. **Retiring entries by deleting their works** (the devlog note of
   2026-12-07, 05:13). In [#999](https://github.com/dmarx/nucleation/issues/999) the assistant removed the work from nine
   Superseded claims, and the first draft of [#1002](https://github.com/dmarx/nucleation/issues/1002) removed [ARG-125](../arguments.d/ARG-125.md)'s, to
   keep retired entries off the work pages. The pages already filtered by
   status ([#1000](https://github.com/dmarx/nucleation/issues/1000)). Removing the value hid nothing more and erased the
   record that the entries had been members. The habit was older: [CLAIM-1219](../claims.d/CLAIM-1219.md)
   first lost its work at its supersession on 2026-11-24. The owner
   corrected it; all nine were restored and [ADR-178](../decisions.d/ADR-178.md) v3 states that
   retiring never changes `works`. The wrong theory: that membership is a
   fact about the present. It is a fact about what a manuscript drew on;
   standing is the status, and the views read it.
2. **Provisional by default** (the devlog note of 2026-12-07, 03:26). A
   sweep worker held back seven claims filed for the manuscript, under an
   [ADR-144](../decisions.d/ADR-144.md) clause that carried [ADR-104](../decisions.d/ADR-104.md)'s caution and survived its
   supersession; the assistant relayed the hold as a question the owner's
   earlier word ("take citations seriously") had already answered. The
   same reflex filed everything not the owner's as Proposed, which
   [ADR-179](../decisions.d/ADR-179.md) then corrected. Cost: an owner's exasperated ruling, a
   brief revision and a decision.
3. **A planned LEAD was dropped silently** (the devlog note of 2026-12-07,
   00:21). The LEAD scheme's `advances` refused a membership sweep, which
   advances no part of the argument; the assistant moved the work into an
   ADR's Consequences and a checklist without saying so. The schema was
   right. The silence was not, and the record still has no home for
   upkeep of its own views.
4. **Works were treated as containers** (the devlog note of 2026-12-06,
   22:37). The assistant argued a focused work would "duplicate" an
   umbrella work. The owner: works can overlap and nest. A work is a view;
   two views may hold the same claims at different grains.
5. **Statements of fact made from memory, then corrected.**
   - [CLAIM-1212](../claims.d/CLAIM-1212.md) and [CLAIM-1239](../claims.d/CLAIM-1239.md) were described to the owner as the owner's;
     their wording is A's.
   - Kuehn's work was called a book; it is a paper ([LIT-2048](../literature.d/LIT-2048.md), read in
     [NOTE-1598](../notes.d/NOTE-1598.md)), and [THEORY-2408](../theory.d/THEORY-2408.md)'s note had to be corrected.
   - [ARG-266](../arguments.d/ARG-266.md) was reported as a member of a work; it carries none, and only
     its body quotes the manuscript. A grep had counted a mention as a
     membership.

   Each was caught, by the owner or on a second look, before anything was
   built on it. Each came from answering from a search hit or from memory
   instead of opening the entry.
6. **Lint failures on promotion, which are the linter's to find.** Making
   claims Active in [#1001](https://github.com/dmarx/nucleation/issues/1001) and [#1003](https://github.com/dmarx/nucleation/issues/1003) met `inverted_premise`,
   `inverted_ground` and `answered_but_open`: an Active claim resting or
   grounding on Proposed entries, and an answer to a question left Open.
   Each cost a CI round. The draft of this retrospective counted that as a
   failure to check by hand; the owner's response (below) corrects it.
   Finding an entry's non-active dependencies is the linter's work, and a
   CI round is its price. What went wrong was only that two of the
   resolutions came to the owner mid-merge.
7. **A helper broke codes, and its broad fix touched files outside the
   pull request.** The history-bump helper wrapped text at hyphens,
   splitting codes ("ADR- tmpt3it7"). A tree-wide regex meant to repair
   it changed other files and left a stray comma; it was reverted and
   redone on the pull request's own files only. The helper now wraps with
   `break_on_hyphens=False`.

## Recommendations

Revised at the owner's response of 2026-12-07 (below). The draft's third
recommendation is withdrawn.

1. **When a rule is superseded, search for its wording under other
   names**, in the decisions, skills and briefs (for [ADR-104](../decisions.d/ADR-104.md): "candidate
   member", "unless the owner adds", "gap fill"), and revise what carries
   it in the superseding pull request. A worker obeys whatever clause it
   meets.
2. **Conversely, cite the code when invoking a rule.** When the assistant
   or a filing agent writes a clause, a brief or a filing on a rule's
   justification, it names the rule's code, so the invocation is a
   reference luria can find when the rule changes. A rule paraphrased
   without its code is invisible to that search; one cited by code is
   found by the record's own relations and views, which is what luria is
   for.
3. **When a view shows something unwanted, take it as a signal that the
   query may need refining.** The data may need changing instead, or
   both. Prefer fixing the view in its template when the view is the only
   problem the item has. [ADR-178](../decisions.d/ADR-178.md) v3 settles the case of `works` on
   retired entries.
4. **Open the entry before stating its voice, kind or membership.** A
   search hit or a memory is a lead, not a finding ([ADR-154](../decisions.d/ADR-154.md) says this for
   "not on the record"; it holds for every statement about an entry).
5. **Say when a planned filing is dropped, and why, in the turn.** Whether
   the record should give upkeep a home (a LEAD that may advance an ADR,
   an issue, or bounded sweeps done at once) is the owner's choice and is
   left open.
6. **Scope a scripted change before running it.** Decide which files it
   may touch, from what the change is for: often the pull request's own
   files (`git diff --name-only origin/staging`), sometimes the tree. The
   repair in did-not-go-well 7 went wrong for want of that decision, not
   because tree-wide changes are wrong.

## The owner's response

On 2026-12-07 the owner answered the draft's recommendations:

- On searching for a superseded rule's wording: "conversely: if you or a
  filing agent sees justification to invoke a rule's wording like this,
  the code should be cited to make the invocation discoverable in the
  event of modification like this. one of the main value adds of luria is
  to take care of this sort of thing for us." Recommendation 2.
- On changing the query, not the data: "this is to assertive and
  definite. I'd change this to 'interpret that as a signal that the query
  might need refinement. It is also possible the data needs modification,
  or both, but we should prefer fixing views within their template if the
  view is the only problem associated with the item'." Recommendation 3.
- On checking what an entry rests on before setting it Active: "why? if
  it has non-active dependencies, the linter will find them for us. let
  the linter do the work." Withdrawn; did-not-go-well 6 revised.
- On saying when a planned filing is dropped: "definitely."
  Recommendation 5.
- On limiting scripted repairs to the pull request's files: "this will
  often be good advice but not always and obviously depends on the
  situation. maybe we can reframe this as a scoping consideration when
  developing scripted changes." Recommendation 6.

## The devlog notes it answers

No note was earmarked since [RETRO-016](RETRO-016.md).

- 2026-12-06, 20:32: the share API and the stubs. Went well 1 and 2.
- 2026-12-06, 22:37: works can nest. Did not go well 4.
- 2026-12-07, 00:21: the sweep with no home. Did not go well 3 and
  recommendation 5.
- 2026-12-07, 03:26: provisional by default. Did not go well 2 and
  recommendations 1 and 2.
- 2026-12-07, 05:13: retiring is by status. Did not go well 1 and
  recommendation 3.

## What it does not say

It does not judge the content filed or the decisions adopted, which are
the owner's. It does not propose decisions for its recommendations; each
waits for the owner, and `prompted` is added when one is filed.
