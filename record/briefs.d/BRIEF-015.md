---
number: 15
status: Active
title: Where the owner stands on a set of alternatives
short_label: "Infer the owner's stance"
slug: owner-choice-lean
summary: inferring from the record's neighbourhood which of a set of alternatives
  the owner's views favour
revision: 2
date: '2026-12-24'
preface:
- SEC-008
purpose: 'For a set of alternatives filed for the owner to choose between, read
  the record''s neighbourhood and say which the owner''s own stated views favour,
  with the evidence. Read-only: it infers a lean, it does not choose.'
used: []
---

# BRIEF-015: Where the owner stands on a set of alternatives

## Parameters

- `{SETS}`: the alternative sets, each a list of codes (or one code and
  the readings its notes name).
- `{TREE}`: a checkout of `staging` to read from.

## What counts as evidence

The owner's own voice only: entries whose summary or history says they are
the owner's (claims, terms, questions in the owner's voice), the owner's
quoted words in dated notes, history entries and decisions ("at the
owner's word", "the owner:"), and the owner's rulings in ADRs. An
assistant's lean, an exchange's other assistant (A), or a filer's
preference is **not** the owner's and is reported apart. Also count what
the owner has built on: a manuscript the owner workshopped that relies on
one alternative and not the other ([ADR-187](../decisions.d/ADR-187.md)), and entries the owner
adopted that rest on one side.

## Steps

1. Read `CLAIM.md`'s scheme in `docs/record.md` and [ADR-187](../decisions.d/ADR-187.md).
2. For each set, open every alternative whole (statement, body, notes) and
   say in one line what separates them.
3. Search the neighbourhood: the entries each alternative rests on, is
   rested on by, objects to or is objected to by, the question or lead
   they were filed under, and the manuscripts citing them
   (`scratch/manuscripts/`). Search the record for the owner's words on
   the same point (`grep -i "the owner"` near the key terms).
4. Say which alternative the owner's record favours, with the strongest
   two or three pieces of evidence, quoted and cited by code; or say the
   record does not tell, and what single question would settle it.
5. Rate your confidence: clear, leaning, or open.

## Never

- Never edit, commit or push. Never send an email address to an outside
  service ([ADR-008](../decisions.d/ADR-008.md)). Never present an assistant's lean as the owner's.

## Your report

Write to `{FINDINGS}` (see your standing instructions): per set, the alternatives in one line each, what
separates them, the lean (or "open"), the evidence, confidence, and the
settling question where open.

## Changes

- v2 (2026-12-07): the report is a file, `{FINDINGS}`, on the worker's own
  branch, and the reply points to it ([ADR-190](../decisions.d/ADR-190.md)).
- v1: first version, 2026-12-07, for the promotion review.
