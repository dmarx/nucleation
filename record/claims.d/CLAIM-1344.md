---
number: 1344
status: Proposed
formerly:
- CLAIM-tmpzsuh2
title: 'A journal can be a feed over editors'
statement: >-
  A journal can be a feed over editors: a view, maintained as a dynamic
  object, on a record the journal does not keep, such as Bluesky and
  GitHub together, where its editors, taggers who attach attributable
  judgements to work wherever it is published, as Bluesky's labellers
  attach labels to posts they do not host, keep those judgements; so
  editorial judgement is separated from publication
version: 4
history:
- version: 2
  date: '2026-11-25'
  note: >-
    Gains the line scholarly-publishing (atlas scope 15) under ADR-
    tmpd3ckn: the entry is in that scope's core fiber in the hyperarticle
    atlas v0.3 (scratch/atlas/atlas-v0.3.md), and each atlas scope is
    documented as a line. No other change.
- version: 3
  date: '2026-11-25'
  note: >-
    Joins the work hyperarticles (ADR-145): Article 3 of A45 in the
    exchange "Hyper article interpretation" states its proposition without
    citing it, in §6. No other change.
- version: 4
  date: '2026-11-30'
  note: >-
    Restated in TERM-197, at the owner's clarification of 2026-11-30:
    "'feed' is important here because the proposal is to implement a
    journal as a view, specifically as a dynamic object. the 'record'
    here would be e.g. bluesky+github." The claim keeps "feed". It now
    uses TERM-197 and TERM-196 in place of the superseded TERM-177, and
    names the record the journal is a view on. Old statement: "A journal
    can be a feed over editors, its editors being taggers who attach
    attributable judgements to work wherever it is published, as Bluesky's
    labellers attach labels to posts they do not host, so that editorial
    judgement is separated from publication".
role: thesis
warrant: interpretive
defeated_if: >-
  A function a journal performs that no feed over its editors' tags can
  perform and that cannot be handed to another party: for example, a
  certification that depends on the journal's controlling what appears
  under its name before it appears, or a review whose worth depends on
  its being confidential until a decision.
tags:
- epistemology
- society-and-governance
date: '2026-11-25'
line:
- records-of-inquiry
- scholarly-publishing
uses:
- TERM-197
- TERM-196
complements:
- CLAIM-1283
- CLAIM-1304
summary: >-
  The owner's, at U4 of the exchange "Hyper article interpretation"
  (2026-11-22): "bsky taggers as journal editors, a journal as a feed over
  editors". A10 develops it, splitting authors, editors and journals, and
  A's refinement of what a tag must carry is [CLAIM-1304](CLAIM-1304.md). Filed in the
  owner's voice.
works:
- hyperarticles
---

<!-- inactive-ok-file: CLAIM-1304 CLAIM-1321 CLAIM-1330 — Proposed; the owner's feed and hyperarticle, A's refinement, the assistant's gap fill, and the owner's U6 -->

# CLAIM-1344: A journal can be a feed over editors

## The claim

The owner's words: "bsky taggers as journal editors, a journal as a feed
over editors".

A10 spells out the split it makes:

- "Authors produce research."
- "Editors curate research." They tag claims, methods, results or
  articles "with attributable editorial judgments".
- "Journals aggregate editors." A journal is "a named, configurable feed
  over the editorial judgments of a group of curators".

So "a journal isn't a place where manuscripts go to be accepted", and the
same work can be in several journals' feeds, since "They aren't publishing
three different papers. They're offering three different editorial
perspectives on the same research." A10's summary: "a journal becomes a
maintained point of view, not a destination for manuscripts."

A10 reports two precedents, neither checked by the record: Bluesky's
separation of custom feed generators from independent labelling
services, and Harvard's Open Access Tracking Project, "launched in 2009",
which "already uses volunteer taggers to curate scholarly information".

## What it does not say

- Not that a tag is a review. A10: "Tagging something as interesting is
  not the same as establishing that it's correct." [CLAIM-1304](CLAIM-1304.md) is
  that refinement.
- Not that every feed over editors is a journal. [CLAIM-1321](CLAIM-1321.md) (the
  assistant's) asks what a feed needs to be one.
- Not who keeps the work available. That is the owner's U6,
  [CLAIM-1330](CLAIM-1330.md).

## Note of 2026-11-28: [TERM-177](../terms.d/TERM-177.md) superseded (the assistant, at the owner's request)

<!-- inactive-ok-file: TERM-177 until 2027-02-28 — Superseded; a premise this claim depends on (`uses`): replaced by the owner's feed (cache), so ask again whether the owner restates this claim in the new terms -->
<!-- inactive-ok-file: CLAIM-1573 DISTINCTION-007 — Proposed or new; the owner's new terms and the assistant's restatement of the feed-memory claim -->

This claim is stated in [TERM-177](../terms.d/TERM-177.md), "a view (with a memory) over data". The
owner's U17 in the exchange "Explain Questions Answer Game" narrows feed
to a cache ([TERM-197](../terms.d/TERM-197.md), which now supersedes [TERM-177](../terms.d/TERM-177.md)) and names the
structured memory a record ([TERM-196](../terms.d/TERM-196.md); [DISTINCTION-007](../distinctions.d/DISTINCTION-007.md)). On those
terms, what this claim's journal keeps (attributable judgements, kept as
events, with a declared rule for combining them) is a record over
editors, which readers consume as a feed. [CLAIM-1573](CLAIM-1573.md) says so.

This claim is the owner's and keeps the owner's words. Whether to restate
it as "a journal can be a record over editors" is the owner's call. The
assistant's recommendation is to restate it, so that no claim in force is
stated in a superseded term. It is left as it is here because a
restatement of the owner's own claim should be the owner's.

## Note of 2026-11-30: a feed over a record kept elsewhere (the owner)

The owner, declining the restatement the note of 2026-11-28 recommended:
"'feed' is important here because the proposal is to implement a journal as
a view, specifically as a dynamic object. the "record" here would be e.g.
bluesky+github."

So the journal is the feed ([TERM-197](../terms.d/TERM-197.md)): a view, computed as a dynamic
object, on a record ([TERM-196](../terms.d/TERM-196.md)) that the journal does not keep, made of the
places the work and the editors' judgements already live, Bluesky's labels
and GitHub's repositories for example. The persistence and provenance of
the judgements are that record's; the journal manages what of them reaches
its readers. The statement is restated to say so (version 4).
