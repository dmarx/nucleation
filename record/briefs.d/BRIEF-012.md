---
number: 12
status: Active
title: A membership sweep of one work
short_label: "Sweep a work's members"
slug: membership-sweep
summary: 'applying [ADR-178](../decisions.d/ADR-178.md) (a citation is membership) to one work''s manuscript:
  members added (claims filed for it included), mispairings noted, a curation entry'
revision: 6
date: '2026-12-24'
preface:
- SEC-025
purpose: 'Apply ADR-178 (a citation is membership) to one work: find every CLAIM
  or ARG its manuscript cites that is not yet a member, read each citation against
  the entry, and add the members, note the mispairings, and record the pass in a
  curation entry, in one pull request.'
used:
- date: '2026-12-07'
  pr: 'The sweep of 2026-12-07, one pull request per work: dmarx/nucleation#989
    (governance-of-possibility), #990 (hyperarticles), #991 (from-obstruction-to-reorganization),
    #992 (atlas), #993 (organizational-origins-of-misalignment), #994 (governance-of-becoming).'
  outcome: 'v1. Five workers over every work; 1,067 members added, five citations
    mispaired. v1 was silent on claims filed for the manuscript, and two workers
    split: one held them for the owner under ADR-144''s gap-fill clause, one added
    them. The owner ruled they are members (fixed in v2). No worker could write
    the report file; each returned it as its reply.'
---

# BRIEF-012: A membership sweep of one work

<!-- pattern-ok-file: retired_in_working_document ADR-104 CLAIM-1219 — the superseded rule the brief tells the worker to read, and a past run its Changes record -->

## Parameters

- `{WORK}`: the `works` term, e.g. `governance-of-possibility`.
- `{DECISION}`: the decision that added the work and its first application.
- `{SOURCES}`: the manuscript text to read: the draft files, and any
  passages A explicitly offered for the manuscript. Anything not listed
  (reviews, audits, fact-checks, READMEs, background notes, superseded
  drafts) is not manuscript text and does not make membership.
- `{BRANCH}`: the branch to create, cut from `origin/staging`.
- `{SCRATCH}`: a folder of your own for helper scripts and your report.

## Read first

1. `CLAUDE.md`, then `docs/record.md` on the `works` field.
2. [ADR-178](../decisions.d/ADR-178.md) (the rule) and [ADR-177](../decisions.d/ADR-177.md) (an application of it, with its
   table). [ADR-104](../decisions.d/ADR-104.md) is the superseded rule; read its reasons so you know what
   changed.
3. `{DECISION}` and the work's curation entry or entries (search
   `record/curation.d` for the work's term), especially any "near but not
   members" section.

## The rule, as you apply it

A CLAIM or ARG is a member when `{SOURCES}` states its proposition, uses it as
a step, or cites it anywhere: running text, a reference list, a provenance
table, an anchor list, a table cell. Only CLAIM and ARG carry `works`; ignore
other schemes' codes.

A citation is rebutted only by a **mispairing**: reading the citing passage
against the entry shows the entry does not hold what the passage draws on it
for (a wrong code, a neighbour's claim, a passage on another subject). A weak,
partial, hedging or unargued use is a use. When the passage does not show the
use at all but the subject fits, the entry is a member, classed **use not
visible**. Membership says nothing of status: a Proposed or Rejected
entry that is cited is a member; list retired ones separately in your
report.

**A citation of a Superseded entry passes to its successor** ([ADR-178](../decisions.d/ADR-178.md) as
revised 2026-12-07). Read the passage in context. Make the entry named in its
`superseded_by` the member. Do not add the work to the Superseded entry, unless the
passage draws on something only the superseded entry holds. A passage that
names a superseded entry only to record its supersession does not use it.
List each such citation in the report, so the manuscript can be repointed.

**A citation of a Rejected entry passes to an entry that holds its finding**
([ADR-178](../decisions.d/ADR-178.md) as revised 2026-12-07). A manuscript that cites a Rejected
argument or claim, as an example or for its rejection, draws on what the
rejection found. Find the in-force CLAIM or CASE that states it ([ADR-136](../decisions.d/ADR-136.md)
often filed one; the Rejected entry's summary names it). If one exists, make
it the member. If none does, do not file one yourself: list the citation in
the report as "needs a holder", with what the passage draws on, for the
lead to file. Do not add the work to the Rejected entry.

**Never remove a work from a retired entry** ([ADR-178](../decisions.d/ADR-178.md), at the owner's
word of 2026-12-07). Retiring is by status, and the views filter retired
entries out. A `works` value a retired entry already carries is provenance.

**A claim filed for the manuscript is a member** like any other: a gap
fill, a join, a counter. An older decision or skill clause that kept gap
fills out unless the owner added them was revised at the owner's ruling of
2026-12-07 ("GAP FILLS ARE MEMBERS"; [ADR-144](../decisions.d/ADR-144.md) v2). List such claims apart in
the curation entry and the pull request, to draw the owner's attention; do
not hold them back.

**A list that says an entry is not cited** (an apparatus's "points of contact
not cited", a "not used" list) is not a citation: the author says the passage
does not draw on the entry. Do not count it, and say in the report how many
you set aside so.

If `{WORK}`'s blurb declares it part of another work, each member you add also
gets the umbrella term ([ADR-177](../decisions.d/ADR-177.md)'s rule). The reverse does not hold.

## Steps

1. `git fetch origin staging && git checkout -b {BRANCH} origin/staging`.
2. Extract by script every `CLAIM-n`, `ARG-n` and `CLAIM-tmp…`/`ARG-tmp…` code
   in `{SOURCES}`, with file, line and the citing sentence. Drop those whose
   entry already carries `{WORK}`. Drop codes that resolve to no file and say
   so in the report.
3. For each remaining code, read the citing sentence (and its paragraph when
   the sentence is not enough) against the entry's `statement` and title.
   Class it: stated, used, cited, use not visible, or mispaired. Judge each
   one; a script may gather, it may not decide.
4. Write the members: add `{WORK}` (and any umbrella) to the entry's `works:`
   list, keeping existing values and order; if the entry has none, add a
   `works:` block after its `line:` block, else after `date:`. Change nothing
   else in the frontmatter; do not bump `version`.
5. For each mispairing, append to the entry a dated note,
   `## Note of <date>: cited by {WORK}, mispaired`, saying where the
   manuscript cites it, what it draws on it for, and why the entry does not
   hold that. End it "The note is the assistant's (Claude, in this session)."
6. File a curation entry with `luria new curation` recording the pass: the
   sources read, the counts, a table of members added (code, source file and
   section, class), the mispairings, the retired members, and what was not
   read. Put an `<!-- pattern-ok-file: retired-citations CODES — reason -->` line under its
   frontmatter for every cited code whose status is not in force (CLAIM, ARG
   Active; QUESTION, LEAD Open). Write bare codes; never hand-write link
   targets.
7. Add a changelog fragment (`luria new changelog --name sweep-{WORK}`) with
   one Changed bullet: the work, how many members added, how many mispaired.
8. Commit with a message naming the work and the counts, ending with the
   trailer lines your invoking message gives. Before pushing, merge
   `origin/staging` (`git fetch origin staging && git merge --no-edit
   origin/staging`) so the pull request starts current. Do not run `luria
   repair`, `link --fix`, `index` or `lint` ([ADR-054](../decisions.d/ADR-054.md)).
9. Push, and open a pull request into `staging` with `gh api` (REST only),
   titled "Membership sweep: {WORK}", whose body gives the counts, the
   mispairings and the limits, and ends with the footer your invoking message
   gives. Do not merge it.

## Never

- Never send an email address to any outside service ([ADR-008](../decisions.d/ADR-008.md)).
- Never edit an entry's statement, status or relations other than `works`.
- Never edit `docs/` or `luria.yaml`.

## Your report

Write the report to `{FINDINGS}` (see your standing instructions; keep
{SCRATCH} for scripts): the pull request URL, the
counts by class, every mispairing with its reason, the retired members, codes
that resolved to nothing, and anything in `{SOURCES}` you were unsure counted
as manuscript text.

## Changes

- v1: first version.
- v5: cites [ADR-054](../decisions.d/ADR-054.md) and [ADR-008](../decisions.d/ADR-008.md) where it carried them uncited, the first
  application of [ADR-183](../decisions.d/ADR-183.md) (a brief cites by code each rule it carries).
- v4: a citation of a Rejected entry passes to an in-force entry that
  holds its finding, and no work is ever removed from a retired entry, both
  at the owner's word of 2026-12-07.
- v3: a citation of a Superseded entry passes to its successor, after the
  run of 2026-12-07 made [CLAIM-1219](../claims.d/CLAIM-1219.md) a member again on a passage that only
  recorded its supersession.
- v2: claims filed for the manuscript are members, and "not cited" lists
  are not citations; both after the run of 2026-12-07, where v1's silence
  on the first split two workers. The report is returned as the reply.
- v6 (2026-12-07): the report is a file, `{FINDINGS}`, on the worker's own
  branch, and the reply points to it ([ADR-190](../decisions.d/ADR-190.md)).

## Known failure modes

- **Silence on claims filed for the manuscript** (v1, 2026-12-07): a worker
  that found an older decision excluding gap fills held them back, another
  added them. Fixed in v2 by the owner's ruling.
- **Superseded entries counted as cited** (v2, 2026-12-07): [CLAIM-1219](../claims.d/CLAIM-1219.md) rejoined
  governance-of-becoming on a passage that named it only as superseded by
  [CLAIM-1270](../claims.d/CLAIM-1270.md). Fixed in v3.
- **Report files refused**: every v1 worker was refused `{SCRATCH}/report.md`.
  Fixed in v2.
