---
status: Proposed
title: 'The dialectic regime is renamed the handsfree regime'
version: 1
tags:
- record
- process
date: '2026-12-11'
summary: >-
  At the owner's request of 2026-12-11, the regime of [ADR-127](ADR-127.md), in which the
  assistant files the argument of an exchange as it goes without asking
  first, is called the handsfree regime, switched with "handsfree on" and
  "handsfree off". Nothing else in [ADR-127](ADR-127.md) changes. The old words "dialectic
  on" and "dialectic off" still switch it, and entries written before the
  rename keep the old name, since they record what was said at the time.
  Rejected: rewriting the old name throughout the record, and keeping the
  old name. The reasons beyond the owner's request are the assistant's
  (Claude, in this session); adopting them is the owner's call.
---
# ADR-tmpaez1g: The dialectic regime is renamed the handsfree regime

## Context

[ADR-127](ADR-127.md) set up a regime, switched on and off by the owner, in which
the assistant files the argument of an exchange as it goes rather than
offering to file and waiting to be told. It called it the dialectic regime,
switched by "dialectic on" and "dialectic off". On 2026-12-11 the owner
switched it on and asked: "let's change the name of this mode from
'dialectic' to 'handsfree'. so, handsfree on."

Two further reasons, the assistant's. The record already uses "dialectic"
for something else: the `dialectic` view (`docs/dialectic.md`), which
threads an objection with its replies, and the record's argument schemes
generally. A reader meeting "the dialectic regime" may take it to be about
those. And what the regime changes is who acts, not what is argued: the
owner's hands are off the filing step. "Handsfree" says that.

## Decision

- **The regime of [ADR-127](ADR-127.md) is the handsfree regime.** The owner switches
  it with "handsfree on" and "handsfree off", or any equally clear words.
  Its rules, its reservations to the owner and its mechanics are [ADR-127](ADR-127.md)'s,
  unchanged.
- **The old words still work.** "Dialectic on" and "dialectic off" switch
  the same regime, so an owner's habit or an old instruction does not
  silently fail.
- **The old name stays where it was written.** Decisions, retrospectives,
  curation entries, devlog notes and other entries filed before 2026-12-11
  that say "the dialectic regime" are not rewritten: they record what was
  said at the time, and a search for the old name still finds them. The
  standing instructions (CLAUDE.md) use the new name.
- **The `dialectic` view keeps its name.** It is a different thing, and the
  rename is what frees the word for it.

## Alternatives considered

- **Rewrite "dialectic regime" throughout the record.** Over a hundred
  entries mention it, many of them dated notes, retrospectives and
  curation entries that report what happened under that name. Rewriting
  them alters the record of past exchanges for a change of label, and the
  rule is to retire by status, never by rewriting history.
- **Keep the old name.** The owner asked for the new one.
- **Supersede [ADR-127](ADR-127.md) with a full restatement under the new name.** It
  would copy a long decision to change one word, and a copy drifts from its
  source ([DP-2](../../docs/design-principles.md#dp-2)). A rename that cites [ADR-127](ADR-127.md) keeps one text of the rules.

## Consequences

- CLAUDE.md names the regime handsfree; a new session reading it learns the
  new switch words, and still honours the old ones.
- A search for the regime by name must look for both words. [ADR-127](ADR-127.md)
  carries a dated note pointing here, so a reader starting from it finds
  the new name.

## First application

CLAUDE.md's section on the regime, and its mention under the devlog
entries, use the new name, and [ADR-127](ADR-127.md) carries a dated note of 2026-12-11 pointing here. The
regime was switched on under its new name in the same message that asked
for the rename.
