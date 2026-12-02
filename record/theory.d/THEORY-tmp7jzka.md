---
status: Proposed
promote_when: >-
  A reading of the work confirms that Parnas and Clements argue that
  design documentation should be written as if produced by an idealized
  rational process, organized for reference, recording decisions and
  rejected alternatives, though no real design proceeds that way. Whether
  the account is right is not asserted.
title: 'Design documentation should present an idealized rational process'
statement: >-
  Parnas and Clements argue that no real software design proceeds as a
  rational derivation from requirements, but that a team should still
  follow an idealized rational process as a guide and produce the
  documentation that process would have produced, organized as reference
  documents (requirements, module guide, interface specifications) that
  record design decisions with the alternatives considered and rejected,
  and kept current, because that documentation, not the history, is what
  later readers and maintainers need
version: 1
tags:
- software-engineering
- design-rationale
date: '2026-12-02'
source:
- LIT-tmpb8g2g
corroborates:
- CLAIM-tmp3j5li
summary: >-
  Parnas and Clements, A rational design process (1986). The account the
  record expects to draw from the work, attributed at the owner's
  direction of 2026-12-02 ("Thumb through the newly filed LIT items and
  propose new THEORY/CLAIM/CASE/etc items as you are able. Anticipate what
  we would likely file if we had done those readings"). It is stated from
  the assistant's prior knowledge of the work. The work is unread, so the
  statement is unverified until read, and the record may build on it
  meanwhile: a claim resting on it carries its Proposed standing, and is a
  reason to read the work sooner (the owner, 2026-12-02).
  The wording is the assistant's (Claude, in this session); adopting it is
  the owner's call.
---
<!-- inactive-ok-file: LIT-tmpb8g2g — not in force; the unread source and the entries the expected account is read against, cited as not settled -->

# THEORY-tmp7jzka: Design documentation should present an idealized rational process

David Lorge Parnas and Paul C. Clements (1986), "A rational design process:
How and why to fake it", IEEE Transactions on Software Engineering,
[LIT-tmpb8g2g](../literature.d/LIT-tmpb8g2g.md).

## The account, as expected

Parnas and Clements argue that no real software design proceeds as a
rational derivation from requirements, but that a team should still follow
an idealized rational process as a guide and produce the documentation that
process would have produced, organized as reference documents (requirements,
module guide, interface specifications) that record design decisions with
the alternatives considered and rejected, and kept current, because that
documentation, not the history, is what later readers and maintainers need.

This is the account the record expects to find. It is not quoted from the
work, which is unread.

## Bearing on the record

It corroborates [CLAIM-tmp3j5li](../claims.d/CLAIM-tmp3j5li.md): the paper is known for its list of what
makes documentation useless, poor organization, boring prose, inconsistent
terminology and myopia, and for asking that documents be organized for
lookup by the reader who needs them, which is the claim's usable access
rather than volume. It is the engineering precedent for [CLAIM-tmp8o4hl](../claims.d/CLAIM-tmp8o4hl.md) and
stands in tension with half of it. The claim grants that a rational
reconstruction has value for evaluation and maintenance, which Parnas and
Clements argue; it holds that a reconstruction presented as the original
reasoning conceals, and the paper's documentation is a reconstruction whose
title avows the faking but whose documents, as expected, do not announce it.
Recording rejected alternatives, which the paper asks for, is a partial
answer: it keeps some of what the history held. The configuration of
[CASE-tmpuj0wr](../cases.d/CASE-tmpuj0wr.md) is the kind of decision whose rationale the paper would have
recorded.

## What it does not show

That the work states it, until the work is read; whatever rests on it is as provisional as it is. The `promote_when` asks only that a
reading confirm the work states this account. The paper is a prescription
from practice, not an empirical finding about whether such documentation is
maintained or used; and its "fake it" is read by some as licensing exactly
the concealment [CLAIM-tmp8o4hl](../claims.d/CLAIM-tmp8o4hl.md) names.
