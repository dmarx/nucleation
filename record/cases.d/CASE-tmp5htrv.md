---
status: Proposed
title: 'The dialectic chain that would not cross schemes'
statement: >-
  Asked to let a claim of the record's own deny a reading, the assistant
  first widened `objects_to` from CLAIM to THEORY; luria refused, because
  the `dialectic` chain walked that relation and a chain is a sequence
  within one scheme. The refusal was answered first by a workaround, a new
  relation `denies` with two patterns translating a denial into a
  claim-to-claim step; reported to the owner, it prompted the owner to
  propose replacing chain invocations with templated views; and the
  dialectic page became a view that reads replies across schemes directly,
  retiring three patterns, while the chains that declare an invariant
  stayed chains
version: 1
standing: documented
kind: specimen
tags:
- design-rationale
- software-engineering
date: '2026-12-05'
line:
- record-as-apparatus
illustrates:
- CLAIM-419
- CLAIM-tmpupmix
- CLAIM-tmp4zmw6
summary: >-
  The episode of 2026-12-05 in which luria's rule that a chain walks one
  scheme forced the record's dialectic page from a chain to a templated
  view ([ADR-tmpbbq8x](../decisions.d/ADR-tmpbbq8x.md), [ADR-tmpow325](../decisions.d/ADR-tmpow325.md)). Filed at the owner's word: "we
  should note the forced migration from chains to views as an example of
  a 'productive constraint' in action". The owner's phrase admits two
  readings, filed as alternatives: [CLAIM-tmpupmix](../claims.d/CLAIM-tmpupmix.md) (productive by refusing
  the narrow fix) and [CLAIM-tmp4zmw6](../claims.d/CLAIM-tmp4zmw6.md) (enabling in [TERM-234](../terms.d/TERM-234.md)'s sense, by
  keeping what a chain checks). The wording is the assistant's (Claude, in
  this session); adopting it is the owner's call.
---

<!-- inactive-ok-file: CLAIM-tmpupmix CLAIM-tmp4zmw6 ADR-tmpbbq8x ADR-tmpow325 TERM-234 CLAIM-181 CLAIM-1234 — Proposed; the readings this case illustrates, the decisions it records and the entries it is set beside -->

# CASE-tmp5htrv: The dialectic chain that would not cross schemes

## What happened

1. The owner, filing Krier (2026) as a rival to Bostrom, asked for it "if
   not as an outright counter". A counter `objects_to` a claim, and
   Bostrom's positions were on the record only as readings (THEORY). The
   owner: "we should make it so CLAIMs can deny THEORYs".
2. The narrow fix was to widen `objects_to` to `between: CLAIM: [CLAIM,
   THEORY]`. luria refused it at config load: the `dialectic` chain names
   `objects_to`, which would then point "at CLAIM or THEORY rather than
   CLAIM alone — a chain is a sequence within one scheme".
3. The answer that kept to the rule was a workaround: a new relation,
   `denies` (CLAIM to THEORY), and two patterns, `denies_ground_of` and
   `denies_corroboration_of`, that turned "denies a reading this claim
   rests on" into a claim-to-claim step the chain could walk
   ([ADR-tmpbbq8x](../decisions.d/ADR-tmpbbq8x.md), dmarx/nucleation#976). The undercut had already needed
   the same kind of pattern ([ADR-061](../decisions.d/ADR-061.md)).
4. The assistant reported the refusal and the workaround. The owner:
   "regarding chains staying within one scheme: maybe we should swap out
   our chain invocations for templated views that support richer
   queries."
5. The dialectic page became a view ([ADR-tmpow325](../decisions.d/ADR-tmpow325.md),
   dmarx/nucleation#977). It reads objections, undercuts and denials
   directly, adds a section of readings the record denies, and retires
   the three patterns. The chains that declare an `invariant` (`argument`,
   `lineage`, `theory`) stayed chains, because only a chain can state the
   line-crossing check.
6. Checked by rendering both pages and comparing their pairs of claim and
   reply: nothing was lost. Four mutual objections, which the chain had
   drawn one way only, now show both sides.

## What it shows

- The misfit (a claim denying a reading) was answered by amending the
  grammar, as [CLAIM-419](../claims.d/CLAIM-419.md) says such moves are. [CLAIM-181](../claims.d/CLAIM-181.md)'s "forced into one"
  was what the workaround did: the denial was forced into a claim-to-claim
  step.
- The constraint came from the tool, not the record's grammar. It refused
  the narrow amendment, and the general one, a view, came from the owner
  after the workaround made the rule's cost visible. It did not come from
  the refusal alone ([CLAIM-tmpupmix](../claims.d/CLAIM-tmpupmix.md)).
- The rule was kept, not eroded. The chains that rely on it still check
  what it guarantees ([CLAIM-tmp4zmw6](../claims.d/CLAIM-tmp4zmw6.md)).
- Unlike [CLAIM-1234](../claims.d/CLAIM-1234.md)'s cases, the misfit was answered inside the record
  with luria's existing view machinery, and luria itself did not change.
