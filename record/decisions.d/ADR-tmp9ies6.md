---
status: Proposed
title: 'Two curation flags mark novelty: an opportunity for it, and a suspicion of it'
version: 1
tags:
- record
- taxonomy
date: '2026-12-05'
summary: >-
  At the owner's proposal of 2026-12-05 ("opportunities for novelty and
  suspected novelty should be identifiable and distinguishable, I propose
  assigning each class a tag"), the closed `topics` vocabulary gains two
  curation flags, carried after an entry's topics as `anthology-candidate`
  is ([ADR-005](ADR-005.md)): `novelty-opportunity`, a problem or gap the literature the
  record has read does not address, where a new result could be made; and
  `novelty-suspected`, a result the record suspects is new and has not
  established is new. First applied to the nine entries a search of
  2026-12-05 found with a novelty check that left part of them standing.
  Rejected: a field with a vocabulary, and a third flag for established
  novelty. The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---

# ADR-tmp9ies6: Two curation flags mark novelty: an opportunity for it, and a suspicion of it

## Context

[ADR-160](ADR-160.md)'s fifth rule keeps the assistant from saying an idea is new
without a search, and the record's entries say in prose what a check of
their precursors found. Nothing let a reader find them. On 2026-12-05 a
search of the argument for entries whose novelty had been checked, for
the publication leads of ADR-tmpyaxqj, had to read every mention of
novelty: most were concessions. The owner proposed a tag for each of two
classes: opportunities for novelty, and suspected novelty.

## Decision

- **Two flags join `topics`**, after `anthology-candidate` and, like it,
  in the LIT scheme's `flags` group. They are curation flags, not
  subjects: carried after an entry's topics, never first.
  - `novelty-opportunity`: the record has found a problem or gap that the
    literature it has read does not address, where a new result could be
    made. It marks where to look, not a result.
  - `novelty-suspected`: the record holds a result, or a stated part of
    one, that it suspects is new and has not established is new. Either
    a reading of its nearest precursors left it standing, or it was
    claimed and is not yet checked. The entry's text says which, and what
    the check missed.
- **One entry may carry both**, when one part is a result and another is
  open.
- **A flag is added or removed with a history note**, like any change to
  an entry's tags. A check that finds the result stated elsewhere removes
  `novelty-suspected`, and the entry says where. A result that closes an
  opportunity moves the flag to the entry that holds it, as
  `novelty-suspected`.
- **First application.** The search of 2026-12-05 found nine entries with
  a check that left part standing. Each check is a reading of the nearest
  precursors, not a systematic search, so no result here is more than
  suspected; a problem the works read leave open is an opportunity:

  | entry | flag | what the check left |
  |---|---|---|
  | [QUESTION-458](../questions.d/QUESTION-458.md) | suspected, opportunity | part 1 after ten systems read; part 2 tested by none |
  | [CLAIM-125](../claims.d/CLAIM-125.md) | opportunity | two problems the works read do not settle |
  | [CLAIM-237](../claims.d/CLAIM-237.md) | suspected | the first problem posed, one direction proved |
  | [CLAIM-245](../claims.d/CLAIM-245.md) | suspected | counterexamples for signalling data |
  | [CLAIM-088](../claims.d/CLAIM-088.md) | suspected | the sheaf-structured application |
  | [CLAIM-537](../claims.d/CLAIM-537.md) | suspected | condition III, against Ben-Tal et al. alone |
  | [CLAIM-572](../claims.d/CLAIM-572.md) | suspected | the shared-budget theorem |
  | [CLAIM-423](../claims.d/CLAIM-423.md) | suspected | timescale deciding authority; Pierson 2000 unread |
  | [CLAIM-349](../claims.d/CLAIM-349.md) | suspected | the three-way split; Bond 2018 unread |

## Alternatives rejected

- **A field with its own vocabulary** (`novelty: opportunity`). It would
  need adding to each scheme that can carry it. A tag already exists on
  all of them, and the tag pages list what carries one, which is what the
  owner asked for: that the classes be findable.
- **A third flag for established novelty.** Nothing here establishes
  novelty; a search can only fail to find a precursor. Retiring the
  suspicion when one is found is the useful move.
- **Tagging the claims A's audit proposes as papers** (stewardship, stored
  work, matched performance, non-composition). They were proposed for
  publication, not claimed new, and none has been checked. They are left
  untagged until someone suspects novelty in them; the owner may decide
  otherwise.

## Consequences

- The tag pages for the two flags list what carries them.
- A filer who checks an entry's precursors adds or removes the flag with
  the note that records the check.
- The rest of the record is not swept; the nine are what one search
  found, and a sweep is a unit of its own.
