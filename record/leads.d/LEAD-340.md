---
number: 340
status: Open
formerly:
- LEAD-tmptd2xm
title: 'Add a version-pinned citation to luria, a code that names the version or commit it relied on beside the code that follows the entry'
short_label: "Add version-pinned cites"
version: 1
stage: idea
delegation: human
method:
- operationalization
tags:
- software-engineering
- design-rationale
date: '2026-12-02'
line:
- record-as-apparatus
- scholarly-publishing
advances:
- CLAIM-1290
summary: >-
  A8 of the exchange "Propose Executive Summaries" (ChatGPT, 2026-11-30)
  lists "Version-resolvable scholarly references" among the development
  opportunities its Luria batch exposed: "Distinguish references intended
  to follow a maintained identity from citations intended to identify a
  historical version." [CLAIM-1290](../claims.d/CLAIM-1290.md) shows a code citation resolves to the
  current version and that reaching a cited version takes a commit; this
  lead would add the citation form that claim's defeated_if names. Stage
  idea: the two kinds of tie are named; the syntax, what the repair
  writes, and what lint checks are not. The wording is A's (ChatGPT, at
  A8 of the exchange "Propose Executive Summaries"); adopting it is the
  owner's call.
---

<!-- pattern-ok-file: retired-citations CLAIM-1304, CLAIM-1273 — Proposed; the claim this lead would move and A's claims on citing a version -->

# LEAD-340: Add a version-pinned citation to luria, a code that names the version or commit it relied on beside the code that follows the entry

## The plan

A8, under "Research and development opportunities exposed by this pass":
"**Version-resolvable scholarly references** — Distinguish references
intended to follow a maintained identity from citations intended to
identify a historical version." Its draft summary of the publishing line
puts it among "the missing guarantees in the record's own implementation":
"Version-resolvable citation, authenticated attribution, independent
registration and preservation of host-dependent artifacts should be
treated as distinct requirements."

[CLAIM-1290](../claims.d/CLAIM-1290.md) holds the gap: a code "resolves to the entry's current version
and not to the version cited", a content pin detects change "without
making the vouched version reachable", so "a citation that must reach the
version it relied on has to name a commit". Its defeated_if names the fix:
"A luria citation form, or a convention this record follows, that resolves
a code to a stated version of the entry".

## What it would do

- Specify a second citation form beside the bare code: one that names the
  entry's `version` or a commit, and that the link repair spells as a link
  to the file at that commit ([CLAIM-1290](../claims.d/CLAIM-1290.md): "The entry's `version` number is
  not enough", so the form must resolve to a commit).
- Say which tie each use wants: inside the record, the following tie stays
  the default; a citation that vouches for what an entry said then
  ([CLAIM-1273](../claims.d/CLAIM-1273.md)'s "the version they used", [CLAIM-1304](../claims.d/CLAIM-1304.md)'s versioned
  scholarly object) takes the pinned one.
- Check it lints: a pinned citation whose version does not exist, or whose
  entry has since been revised, is reported, not silently followed.

## What it would not settle

Whether pinned citations change how a reader outside the record uses it.
The work is in luria, so it goes to luria as an issue or pull request once
the owner rules on the form.
