---
status: Proposed
title: 'Three curation flags sort what could be published: a publishable result, an untried study, an unchecked idea'
version: 1
tags:
- record
- taxonomy
date: '2026-12-05'
summary: >-
  At the owner's direction of 2026-12-05, to find results that could be
  published, the closed `topics` vocabulary gains three curation flags,
<<<<<<< HEAD
  carried after an entry's topics as `anthology-candidate` is ([ADR-005](ADR-005.md)):
  `publishable`, on a claim, a result held correct (Active, with a
  demonstrated or empirical warrant) that an Open publication lead would
  write up; `untried`, on a lead, a study or experiment that as far as the
  record has read nobody has done; and `novelty-unchecked`, on the
  record's own entries, an idea not yet checked against what others have
  written. First applied to five results, one study and eleven unchecked
=======
  carried after an entry's topics as `anthology-candidate` is (ADR-005):
  `publishable`, a result held correct (Active, with a demonstrated or
  empirical warrant) that could be written up; `untried`, a study or
  experiment that as far as the record has read nobody has done; and
  `novelty-unchecked`, an idea not yet checked against what others have
  written. All three go on leads, and on the claims, questions and cases
  the leads advance. First applied to five results, one study and eleven unchecked
>>>>>>> claude/novelty-tags
  claims. Rejected: flags for suspected and established novelty. The
  wording is the assistant's (Claude, in this session); adopting it is the
  owner's call.
---

# ADR-tmp9ies6: Three curation flags sort what could be published: a publishable result, an untried study, an unchecked idea

## Context

The publication leads of ADR-tmpyaxqj raised the question of which of the
record's results could be published. The owner asked on 2026-12-05 for a
simple way to tell three things apart: results confirmed correct that a
publication lead would write up; a lead proposing an experiment nobody has
done; and an idea nobody has checked the literature for. A first version
of this decision proposed flags for suspected novelty and for an
opportunity for it; the owner found that more than the need, and set the
three classes.

## Decision

- **Three flags join `topics`**, after `anthology-candidate` and in the
  LIT scheme's `flags` group with it. Like it they are curation flags, not
  subjects: carried after an entry's topics, never first.
  - `publishable`: a result the record holds as correct, its status
    Active and its warrant demonstrated or empirical, that could be
    written up. On a lead, it marks the publication lead that would write
    such a result up; on a claim, the result. It goes when the result
    stops being in force.
  - `untried`: a study or experiment that, as far as the record has
    read, nobody has done. On a lead, it marks the lead that proposes it;
    on a claim, question or case, the entry that proposes or designs it.
    The entry, or one it cites, says what was read.
  - `novelty-unchecked`: an idea nobody has yet checked against what
    others have written, on a lead or on the entry that holds the idea.
    It is removed, with a note saying what was read, when someone checks.
- **All three go on leads**, at the owner's word of 2026-12-05 ("I meant
  for all three of those to be on LEADs ... all three of those tags apply
  where any of them do"). A lead is where the backlog sorts work, so the
  three classes are found there first; the entries they advance may carry
  them too.
- **They combine.** A publishable result whose novelty nobody has checked
  carries both flags; a reader sees it is correct and that the literature
  is still to be read.
- **What the flags do not say.** Neither flag says a result is new. A
  partial check, such as a reading of the nearest precursors, is recorded
  in the entry's text, and removes `novelty-unchecked`.
- **First application.**
<<<<<<< HEAD
  - `publishable`: [CLAIM-1099](../claims.d/CLAIM-1099.md), [CLAIM-237](../claims.d/CLAIM-237.md), [CLAIM-245](../claims.d/CLAIM-245.md), [CLAIM-537](../claims.d/CLAIM-537.md) and
    [CLAIM-572](../claims.d/CLAIM-572.md), the demonstrated Active claims the publication leads of
    the pull request filing A's shortlist leads would write up. The
    corrective-capacity claims ([CLAIM-705](../claims.d/CLAIM-705.md), [CLAIM-704](../claims.d/CLAIM-704.md), [CLAIM-1624](../claims.d/CLAIM-1624.md)) and
    [CLAIM-1639](../claims.d/CLAIM-1639.md) are demonstrated but Proposed, so not yet.
  - `untried`: [LEAD-085](../leads.d/LEAD-085.md), the governed schema comparison. None of the ten
    systems read for [QUESTION-458](../questions.d/QUESTION-458.md) varies governance against
=======
  - `publishable`: CLAIM-1099, CLAIM-237, CLAIM-245, CLAIM-537 and
    CLAIM-572, the demonstrated Active claims the publication leads of
    the pull request filing A's shortlist leads would write up. Those
    leads take the flag in that pull request, once this one has merged. The
    corrective-capacity claims (CLAIM-705, CLAIM-704, CLAIM-1624) and
    CLAIM-1639 are demonstrated but Proposed, so not yet.
  - `untried`: LEAD-085, the governed schema comparison. None of the ten
    systems read for QUESTION-458 varies governance against
>>>>>>> claude/novelty-tags
    performance-gating.
  - `novelty-unchecked`: the claims of the publication leads nobody has
    checked: [CLAIM-1672](../claims.d/CLAIM-1672.md), [CLAIM-1700](../claims.d/CLAIM-1700.md), [CLAIM-761](../claims.d/CLAIM-761.md), [CLAIM-1093](../claims.d/CLAIM-1093.md), [CLAIM-1099](../claims.d/CLAIM-1099.md),
    [CLAIM-1357](../claims.d/CLAIM-1357.md), [CLAIM-1606](../claims.d/CLAIM-1606.md), [CLAIM-1639](../claims.d/CLAIM-1639.md), [CLAIM-705](../claims.d/CLAIM-705.md), [CLAIM-704](../claims.d/CLAIM-704.md) and
    [CLAIM-1624](../claims.d/CLAIM-1624.md).

## Alternatives rejected

- **Flags for suspected and established novelty** (this decision's first
  version). They answer whether a result is new, which no search settles,
  and not the owner's question, which is what could be written up and
  what still needs reading.
- **A field with its own vocabulary.** Tags exist on every scheme, and a
  tag's page lists what carries it.

## Consequences

- The three tag pages list the publishable results, the untried studies
  and the unchecked ideas.
- A filer who promotes a demonstrated claim with a publication lead adds
  `publishable`; a filer who reads for a claim's precursors removes
  `novelty-unchecked`.
- The rest of the record is not swept; a sweep is a unit of its own.
