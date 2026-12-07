---
number: 1690
status: Active
formerly:
- CLAIM-tmpekjpm
title: 'Automation can transfer execution without transferring judgment'
statement: >-
  An agent who automates a task can transfer its execution without
  transferring the judgment needed to intervene when the automation meets
  conditions it was not built for, since the operating procedure can be
  kept while the understanding behind it is not, and since routine
  operation, now automated, no longer exercises the capacities kept for
  the rare case; so the organization becomes less dependent on people in
  normal operation and can become more vulnerable in abnormal operation,
  and making oneself unnecessary under ordinary conditions is not making
  the service robust to one's absence
version: 3
history:
- version: 2
  date: '2026-12-07'
  note: >-
    Ground THEORY-1551 (Bainbridge, unfetched) replaced by THEORY-1522
    (Active), which holds Ahn's report of Bainbridge, the only part this
    claim uses; its body already says Bainbridge is unread. in the
    follow-up to the promotion review of 2026-12-07, at the owner's word
    ("open the follow-up PR as recommended"; the curation entry of
    2026-12-07 08:56, section 10).
- version: 3
  date: '2026-12-07'
  note: >-
    Active at the owner's word ("open the follow-up PR as recommended"),
    in the follow-up to the promotion review of 2026-12-07 (ADR-tmp0ao99;
    the curation entry of 2026-12-07 08:56, section 10): the review found
    nothing against holding it, and the premises that held it are now in
    force.
role: thesis
warrant: interpretive
defeated_if: >-
  A showing that the judgment needed for abnormal conditions is fully
  carried by the operating procedure, or is kept up by the routine
  supervision of an automated process, so that transferring execution
  transfers it; or evidence that automated operations are no more
  vulnerable in abnormal conditions than the manual operations they
  replaced, other things matched.
tags:
- philosophy-of-technology
- learning-and-conditioning
- software-engineering
date: '2026-12-02'
line:
- readiness
- transient-support
works:
- organizational-origins-of-misalignment
rests_on:
- CLAIM-558
uses:
- TERM-217
- TERM-219
grounds:
- THEORY-1522
summary: >-
  A12 §12 of the exchange "Philosophical Discourse on Care Transfer"
  (ChatGPT, 2026-12-02), "Lisanne Bainbridge: the ironies of automation",
  on the owner's U7, and A's candidate "Automation can transfer execution
  without transferring judgment" (A12 §20). A says the record "already
  registers" Bainbridge's paper, [LIT-2225](../literature.d/LIT-2225.md); it is Unfetched, never read
  here, and the ironies reach the record through Ahn's secondary reading,
  [THEORY-1551](../theory.d/THEORY-1551.md), which this grounds on. The wording is A's (ChatGPT, at A12
  of the exchange "Philosophical Discourse on Care Transfer"); adopting it
  is the owner's call.
---
<!-- inactive-ok-file: THEORY-1551 LIT-2225 SYNTHESIS-010 — Proposed reading, Unfetched work and Superseded synthesis cited for provenance -->

# CLAIM-1690: Automation can transfer execution without transferring judgment

## The claim (A12 §12)

Bainbridge's observation as A gives it: automating ordinary operation "can
leave human operators responsible for exceptional circumstances, even
though automation has reduced the opportunities through which they
maintain the skills necessary to manage those circumstances. The human is
removed from routine operation but retained as a fallback for difficult
situations."

A's application: "When an engineer automates a task, they might preserve
the operating procedure while failing to preserve the understanding needed
to intervene when the automation encounters novel conditions. In that
case, they have successfully transferred execution but inadequately
transferred judgment. The organization becomes less dependent on human
intervention during normal operation while potentially becoming more
vulnerable during abnormal operation." In bold: "**Making oneself
unnecessary under ordinary conditions is not equivalent to making the
service robust to one's absence.**"

A12 §10 lists what an automation embodies, "a history of judgments" about
relevance, equivalence, exceptions, priorities, acceptable failure and
"When the established procedure should be interrupted"; "If those
judgments become inaccessible, the technical artifact can continue
functioning while its human collaborators become alienated from its
genesis and rationale."

## Premises

- [CLAIM-558](CLAIM-558.md) (Active): a capability that operation seldom calls on is kept
  by practice outside operation, not by operation. Once routine operation
  is automated, operation calls on the operator's judgment only at
  failures, so the capability decays unless practised.
- [THEORY-1551](../theory.d/THEORY-1551.md) (Proposed): automation "takes the routine work and leaves the
  operator the atypical cases, recalls the operator at its failure, when
  the system is least predictable". It is a reading of [LIT-2222](../literature.d/LIT-2222.md), not of
  Bainbridge's own text: [LIT-2225](../literature.d/LIT-2225.md) is Unfetched, and [SYNTHESIS-010](../syntheses.d/SYNTHESIS-010.md) notes
  that "Bainbridge's own text ... was not reached".

## What it adds, and its gap

The record holds the operator's skill decay. What this adds is the
transfer framing: what an agent hands on in automating is two things,
execution and judgment, and the first can go without the second. The step
from an operator's skill to "transferred judgment", the rationale of
A12 §10 that a successor would need, is A's and is not derived; it is
where justificatory stewardship ([TERM-217](../terms.d/TERM-217.md)) meets the ironies.
