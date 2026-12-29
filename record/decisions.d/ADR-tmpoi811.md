---
status: Proposed
title: 'Every document in the graph has a short label'
short_label: "Short graph labels"
version: 1
tags:
- record
date: '2026-12-29'
summary: >-
  At the owner's word, a `short_label` field, 24 characters at most, names a
  document where its title is too long. The graph on a document's page shows it in
  place of the code. Delegated workers write it under [BRIEF-032](../briefs.d/BRIEF-032.md), and a close
  reading takes its paper's. It was optional until every document had one, and is now
  required, as in the anthology. Rejected: cutting titles, and requiring the field
  from the start.
---

# ADR-tmpoi811: Every document in the graph has a short label

## Context

A document's page draws it among up to ten documents it is linked to. Each dot
showed its code, so the drawing said how many documents were linked and of what
kind, and nothing about what they were. Titles here are statements, and few fit
under a dot.

The anthology met the same problem and now has a label on every document (its
[ANTH-ADR-076](https://github.com/dmarx/anthology-of-the-sota/blob/main/record/decisions.d/ADR-076.md)). The owner asked for the same here on 2026-12-29.

## Decision

- **`short_label` is a field on every kind that can be a dot**, and
  `graph.label_by` names it. It is at most 24 characters, which is where mantle
  cuts, and unique within a kind. LINE and WORK documents have none: the graph
  does not draw `line` or `works`.
- **A close reading's label is its paper's**, derived, as its tags are.
- **[BRIEF-032](../briefs.d/BRIEF-032.md) says how to write one.** A worker reads a worksheet of titles,
  statements and links and proposes labels; it changes no document.
  `scratch/tools/short_labels.py` prints the worksheet, checks the labels and
  writes them.
- **A label is a name, not the claim.** It must not suggest the opposite of what the
  document says, nor assert what the record has retired. It may drop a hedge, which
  the title keeps.
- **It is required.** It was optional while the documents were being labelled, so
  that labels could arrive in batches. The templates and the rules for writers ask
  for it.

## Alternatives considered

- **Cut the title at 24 characters.** Titles here begin with their subject or their
  condition, so neighbours in one line of argument would share a cut title.
- **Require it from the start.** Every pull request would have failed until some
  12,000 documents were labelled.
- **Label only what a graph draws.** About 1,600 works are linked to nothing but
  their reading and appear in no graph. They came last; a link added later puts
  them in one.

## Consequences

- The first application is a pilot of 367 documents across every kind but
  POSTMORTEM, filed with this decision. The lead read each label against its title and changed 15. A
  second worker labelled 39 of the documents blind: 10 came out the same, and most of
  the others named the same subject in other words. So a label is one good name among
  several, and is reviewed for what misleads, not for agreement.

- The other 11,680 documents followed in five waves. The lead read about 2,600 of
  those labels, all that the workers were least sure of or that name a retired document
  among them, and changed 13.
- A dot no longer says its code. Pointing at it shows the title, and the lists beside
  the graph give every code.
- A document retired later may need a new label, since the graph does not show status.
- The script is a copy of the anthology's, with the links read from any field instead
  of a list. A fix to one may be owed to the other.
