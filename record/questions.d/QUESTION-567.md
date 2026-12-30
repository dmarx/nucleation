---
number: 567
status: Open
formerly:
- QUESTION-tmpelcox
title: "When a party's authority to withdraw information from a memory conflicts with the memory's keeping the history that makes past action accountable, what should govern removal, and what must removal leave behind?"
short_label: "Erase or keep history?"
version: 1
tags:
- privacy
- design-rationale
- ethics
date: '2026-12-02'
line:
- record-as-apparatus
- records-of-inquiry
works:
- organizational-origins-of-misalignment
refines:
- QUESTION-552
summary: >-
  A62 §9.25.5 of the exchange "Branch · Branch · Propose Executive
  Summaries" (ChatGPT, 2026-11-30), "Historical preservation has
  legitimate limits", against A62 §§9.25.3 and 9.25.4 on historical
  continuity and supersession. It sharpens [QUESTION-552](QUESTION-552.md)'s third part
  ("What to erase"), which asks it for retrieval economy, into a normative
  conflict: a person's authority to withdraw information against
  [CLAIM-1594](../claims.d/CLAIM-1594.md)'s fourth ground for keeping an entry, historical
  accountability, and against the record's own rule of retirement by
  status, never deletion. The question's wording is the assistant's
  (Claude, in this session), from A's (ChatGPT, at A62 of the exchange
  "Branch · Branch · Propose Executive Summaries").
---

# QUESTION-567: When a party's authority to withdraw information from a memory conflicts with the memory's keeping the history that makes past action accountable, what should govern removal, and what must removal leave behind?

## Why it is a question

A62 §9.25.3: "Suppose a service performs an operation under an
authorization subsequently withdrawn. Understanding the earlier operation
can require retaining the authorization that governed it at the time."
§9.25.4: "Superseding it can preserve that history while establishing that
a different object or interpretation should govern subsequent activity."
Then §9.25.5: "The preceding argument does not establish an unrestricted
obligation to retain every historical object indefinitely. Privacy,
confidentiality, security and other independently justified requirements
can require deletion or restricted access. A person can possess authority
to withdraw information from a service. An organization can have
obligations to avoid maintaining unnecessary personal information." And:
"Historical continuity is valuable where it serves justified purposes. It
does not independently override every competing requirement."

A gives no rule for the conflict. The record has one side of it.
[CLAIM-1594](../claims.d/CLAIM-1594.md) counts historical accountability as a ground for keeping
an entry that frequency does not price, and the record retires by status
and never deletes. Nothing it holds says when withdrawal should win, or
what a removal must keep so that what depended on the removed entry is
still accountable: a tombstone, the fact of the withdrawal, the
dependencies without their content.

## What would count as an answer

A rule, or a family of them, that says for a kind of entry and a kind of
withdrawal whether to delete, restrict access or supersede, and what the
memory keeps in each case, with a showing that it keeps past action
accountable to the degree the governing purpose requires (§9.25.3) while
honouring the withdrawal. A partial answer would separate the cases where
restricted access meets both demands from those where only deletion meets
the withdrawal. [QUESTION-552](QUESTION-552.md)'s third part asks the economic version; an
answer to this one has to be checked against it.

## Note of 2026-12-13: Nystrom, Crafting Interpreters, read

Crafting Interpreters ([LIT-4172](../literature.d/LIT-4172.md), [NOTE-2566](../notes.d/NOTE-2566.md), §20.4.5) gives the
data-structure answer to "what must removal leave behind": in an
open-addressed table, deleting an entry outright breaks the probe chains
that pass through it, so deletion leaves a tombstone with "some of the
characteristics of a present entry, and some of the characteristics of an
empty one", counted against capacity until the table is rebuilt. What a
removal must leave is what others' lookups pass through. A parallel only;
the question's conflict of authority has no counterpart in it.
