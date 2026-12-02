---
number: 16
status: Proposed
formerly:
- SYNTHESIS-tmpllsy7
title: 'Nucleating-argument: three accounts, one rule'
statement: >-
  The nucleating-argument line is three accounts that meet at the rule for
  when to code an argument: what fails when an argument is restated, how
  coding at the second occurrence stops it, and when filing pays; the one
  claim the line makes beyond its parts is that the rule's drift-catching
  and cost-competitive justifications part when filing is dear
version: 3
history:
- version: 2
  date: '2026-11-07'
  note: >-
    Restructured before merge, at the owner's review: version 1 was the
    unadmitted account of the whole line before it was split (ADR-
    tmpyb8vm). Its parts are now the accounts SYNTHESIS-014,
    SYNTHESIS-013 and SYNTHESIS-015, and the two new lines'
    accounts SYNTHESIS-017 and SYNTHESIS-012. Version 2 is the
    line's synthesis over its three parts, admitted by derivation; its
    regime is corrected to F ≥ 2d.
- version: 3
  date: '2026-11-08'
  note: >-
    At the decision that a SYNTHESIS is an account (ADR-084), as its
    demonstration. Version 2 was a derivation, one claim, admitted as the
    line's synthesis; it is now CLAIM-630. This entry is the line's account
    over its three part accounts and that claim: it maps them and adds
    nothing. Role, warrant, admission, route and premises leave with the
    scheme's fields; the title and defeater are an account's.
defeated_if: >-
  A part account or component misstated or misattributed here; an
  in-force component of the line that no part account integrates; or a
  link stated here that neither a part account, a component nor CLAIM-630
  states.
tags:
- design-rationale
- epistemology
date: '2026-11-07'
line:
- nucleating-argument
integrates:
- SYNTHESIS-014
- SYNTHESIS-013
- SYNTHESIS-015
- CLAIM-630
- CLAIM-176
- CLAIM-177
- CLAIM-185
- CLAIM-186
- CLAIM-303
- CLAIM-308
bears_on:
- QUESTION-037
- QUESTION-098
summary: >-
  The account of the nucleating-argument line, over the accounts of its
  three parts: drift ([SYNTHESIS-014](SYNTHESIS-014.md)), anchors ([SYNTHESIS-013](SYNTHESIS-013.md))
  and the costs of anchoring ([SYNTHESIS-015](SYNTHESIS-015.md)). They meet at
  [ADR-032](../decisions.d/ADR-032.md)'s rule for when to code an argument, which the anchors part
  justifies by drift ([CLAIM-176](../claims.d/CLAIM-176.md)) and the costs part by effort
  ([CLAIM-308](../claims.d/CLAIM-308.md)). Where the two justifications part is [CLAIM-630](../claims.d/CLAIM-630.md)'s, a
  derivation in the assistant's voice. The account adds nothing of its
  own; its standing is its components'.
---
<!-- inactive-ok-file: CLAIM-176 CLAIM-185 CLAIM-186 CLAIM-191 CLAIM-192 CLAIM-301 CLAIM-630 SYNTHESIS-012 SYNTHESIS-013 SYNTHESIS-014 SYNTHESIS-015 SYNTHESIS-017 — Proposed; components and citations, with their standing -->

# SYNTHESIS-016: Nucleating-argument: three accounts, one rule

*The account of the nucleating-argument line, over the accounts of its three parts ([ADR-083](../decisions.d/ADR-083.md)). Version 1 was the account of the whole line before it was split ([ADR-082](../decisions.d/ADR-082.md)). Version 2 was a derivation filed as the line's synthesis; it is now [CLAIM-630](../claims.d/CLAIM-630.md) ([ADR-084](../decisions.d/ADR-084.md)).*

## The parts

The three part accounts state the rest of the line. Drift
([SYNTHESIS-014](SYNTHESIS-014.md)) says what fails at a restatement. Anchors
([SYNTHESIS-013](SYNTHESIS-013.md)) says that coding at the second occurrence stops it. Costs
([SYNTHESIS-015](SYNTHESIS-015.md)) says when filing pays. They meet at [ADR-032](../decisions.d/ADR-032.md)'s rule for when to code an argument.
The line's other two former parts are now lines of their own, with accounts
[SYNTHESIS-017](SYNTHESIS-017.md) and [SYNTHESIS-012](SYNTHESIS-012.md).

## Where they meet

The rule has two justifications on the record, one from each side.

- **Drift, from the anchors part.** [CLAIM-176](../claims.d/CLAIM-176.md) (Proposed): coding at the
  second occurrence catches each failure [CLAIM-177](../claims.d/CLAIM-177.md) (Active) lists the first
  time it could happen. The mechanism is [CLAIM-186](../claims.d/CLAIM-186.md)'s and [CLAIM-185](../claims.d/CLAIM-185.md)'s: a
  claim that is never coded is restated, and restating is where
  redefinition creeps in.
- **Effort, from the costs part.** [CLAIM-308](../claims.d/CLAIM-308.md) (Proposed): the break-even
  rule files at use ⌊F/d⌋ + 1, and is [ADR-032](../decisions.d/ADR-032.md)'s rule when filing costs
  about one reconstruction's overpayment. [CLAIM-303](../claims.d/CLAIM-303.md) prices reusing a stale
  filed argument.
- **Where they part, [CLAIM-630](../claims.d/CLAIM-630.md)** (Proposed, the assistant's derivation): the two
  coincide for d ≤ F < 2d and part from F ≥ 2d, and [CLAIM-308](../claims.d/CLAIM-308.md)'s guarantee
  prices none of the drift between them. It is the one link between the
  parts that no part account states, and it is filed as a claim, not here.

## Not stated on the record

Links across the parts that were tested at the line's review and not filed
as claims:

- [CLAIM-191](../claims.d/CLAIM-191.md) with [CLAIM-192](../claims.d/CLAIM-192.md): a free parameter, what counts as beyond the
  members;
- built-on with productive anchors, and one criterion of persisting, being
  addressable and being reused: a free parameter, the target, comparator
  and horizon;
- [CLAIM-186](../claims.d/CLAIM-186.md)'s damping with [CLAIM-595](../claims.d/CLAIM-595.md)'s deadline: the same free parameter;
- [CLAIM-301](../claims.d/CLAIM-301.md)'s case for [CLAIM-192](../claims.d/CLAIM-192.md): a scope mismatch, question drift within
  one exchange;
- [CASE-183](../cases.d/CASE-183.md)'s count as silent on productivity: trivial.

## Note of 2026-12-02: the exchange "Propose Executive Summaries", A8 §1

<!-- inactive-ok-file: CLAIM-772 CLAIM-773 CLAIM-779 — Proposed; the line's newer contraction and drift claims and the claim the rule note concerns -->

A8 §1 of the exchange "Propose Executive Summaries" (ChatGPT, 2026-11-30)
drafts an executive summary of this line and says "The record's current
filing rule treats recurrence as evidence that an argument should acquire
an address ([ADR-032](../decisions.d/ADR-032.md))". Auditing that draft against this account found two
places where the account has fallen behind the record.

- **The rule it meets at is no longer the record's rule for arguments.**
  This account meets at "[ADR-032](../decisions.d/ADR-032.md)'s rule for when to code an argument".
  [ADR-072](../decisions.d/ADR-072.md) (Active, 2026-11-04, three days before this account) confines
  the second-time rule to ADRs and DPs: "A TERM, CASE, QUESTION, CLAIM or
  ARG drawn from a source is filed when it has content of its own and the
  record does not already hold it. That holds even if it turns up only
  once." [CLAIM-176](../claims.d/CLAIM-176.md), [CLAIM-308](../claims.d/CLAIM-308.md) and [CLAIM-630](../claims.d/CLAIM-630.md) still stand as results about
  a second-occurrence rule and a cost-weighted one. What lapses is their
  identification with the rule the record follows for its own arguments.
  A8's sentence repeats the lapsed reading.
- **It predates the line's contraction and drift claims.** [CLAIM-772](../claims.d/CLAIM-772.md),
  [CLAIM-773](../claims.d/CLAIM-773.md) and [CLAIM-779](../claims.d/CLAIM-779.md) (all 2026-11-20, all on this line) give the
  formal account of what restatement keeps. This account does not
  integrate them, and A8's draft has to cite them from outside it.

The revision I would propose is one synthesis review: restate where the
parts meet as the question of when to code an argument, now that [ADR-072](../decisions.d/ADR-072.md)
files insights on content rather than recurrence, and integrate [CLAIM-772](../claims.d/CLAIM-772.md),
[CLAIM-773](../claims.d/CLAIM-773.md) and [CLAIM-779](../claims.d/CLAIM-779.md). That revision waits on the owner. Bearing: a note;
no change to `integrates`, the title or the status. The wording is the
assistant's (Claude, in this session).
