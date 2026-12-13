---
status: Proposed
title: 'Pfenning and Platzer''s neededness, by analogy, shows that which entries are live is relative to roots, provided the roots are what has effects and a use counts only when its user is needed'
version: 1
form: analogy
grounds:
- THEORY-tmpvprs2
- THEORY-tmps0cc6
concludes:
- CLAIM-1412
tags:
- software-engineering
- databases
date: '2026-12-13'
line:
- records-of-inquiry
- record-as-apparatus
summary: >-
  [CLAIM-1412](../claims.d/CLAIM-1412.md) contrasts counting references, which keeps a cluster of
  obsolete entries alive by their citing one another, with tracing from
  roots. Pfenning and Platzer ([THEORY-tmpvprs2](../theory.d/THEORY-tmpvprs2.md)) show the compiler's
  version: liveness keeps a variable that only feeds itself, and only
  neededness, seeded from effects and passed through needed users, frees
  it. The analogy supports the claim and narrows it: reachability from
  roots over any relation still keeps whatever a root merely uses, so the
  claim's tracing must be conditional. Weiser ([THEORY-tmps0cc6](../theory.d/THEORY-tmps0cc6.md)) adds that
  even then the result over-keeps. The wording is the assistant's (Claude,
  in this session).
status_note: 'Proposed: an analogy, and it narrows the claim it supports.'
---
<!-- inactive-ok-file: THEORY-tmps0cc6 THEORY-tmpvprs2 — Proposed; readings and arguments of the forgetting lead (LEAD-tmp7hpp8), cited with their standing -->

<!-- inactive-ok-file: CLAIM-1412 CLAIM-1389 — Proposed; the claim concluded and the claim on per-relation requirements -->

# ARG-tmpj40tn: Pfenning and Platzer's neededness, by analogy, shows that which entries are live is relative to roots, provided the roots are what has effects and a use counts only when its user is needed

## The inference

[CLAIM-1412](../claims.d/CLAIM-1412.md): "tracing from roots finds what present work reaches, where
counting references keeps alive a cluster of obsolete entries that cite
one another". In Pfenning and Platzer ([LIT-tmpqzqcl](../literature.d/LIT-tmpqzqcl.md), L5 §3), z ← z + 1
in a loop keeps z live "even though the value of z does not influence the
final value returned"; neededness, seeded where "an instruction they are
involved in may have an effect" (L5 §4) and passed back only when the
defined value is itself needed, finds the assignment dead.

## Critical questions

**In what respect are they alike, and is that the respect the conclusion
needs?** In both, a use-closure seeded by every use keeps a self-supporting
cluster, and a closure seeded only by designated sinks (effects; the
record's roots) does not. That is the respect [CLAIM-1412](../claims.d/CLAIM-1412.md) needs.

**What relevant difference is there?** Program effects are fixed by the
instruction set; a record's roots are declared and contestable, and the
claim's corrective, developmental and normative liveness have no
counterpart in a program beyond the effect seed (a division kept because
it may fault), which the analogy maps to corrective and normative
reasons to keep.

**What transfers, and what does not?** What transfers is the
narrowing: plain tracing from roots over every relation is liveness, not
neededness, and keeps whatever a root uses in passing; the record's
tracing should pass through a relation only when the user is itself
needed, as in [CLAIM-1389](../claims.d/CLAIM-1389.md)'s per-relation requirements. Weiser
([THEORY-tmps0cc6](../theory.d/THEORY-tmps0cc6.md), Fig. 3) shows that even conditional propagation keeps
some statements that cannot affect the criterion, which supports the
claim's "candidate for review and not for disposal". What does not
transfer: any count of how much a record's tracing over-keeps.

## Verdict

Proposed: supports [CLAIM-1412](../claims.d/CLAIM-1412.md) against counting, and narrows its tracing
to propagation through needed users.
