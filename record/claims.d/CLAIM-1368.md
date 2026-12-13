---
number: 1368
status: Proposed
formerly:
- CLAIM-tmp6tc1j
title: 'Retention by observed use confirms itself'
statement: >-
  In a record that its own readers search, how often an entry is retrieved
  is partly produced by how available the record makes it, so a retention
  policy that grants availability by observed use confirms its own earlier
  allocations of attention, and a record that forgets solely by its own
  usage can optimize away the material its later development would need;
  retrieval frequency is to be kept apart from substantive use and both
  from independent importance, with some retrieval reserved for dormant
  material
version: 1
role: thesis
warrant: interpretive
defeated_if: >-
  A record whose retrieval counts, after an entry's availability is
  changed at random, do not move with the change, so that use is not
  produced by availability; or a usage-based policy that, over the
  record's history, cooled nothing that later work needed.
tags:
- information-retrieval
- design-rationale
- network-science
date: '2026-11-26'
line:
- records-of-inquiry
- record-as-apparatus
bears_on:
- QUESTION-552
summary: >-
  A29 §8 of the exchange "Alignment consequences brainstorm" (ChatGPT,
  2026-11-26): "an AI research agent's requests are partly determined by
  what the memory system makes visible", so "the original allocation of
  attention becomes self-confirming"; "A knowledge system that forgets
  solely according to its own observed usage risks optimizing away the
  conditions of its intellectual development." A's remedy is a small
  exploration budget for dormant material, alternative perspectives and
  underexplored questions. Ordinary caches take requests as given; this is
  where the cache analogy breaks. The wording is A's (ChatGPT, in the
  exchange of 2026-11-26); adopting it is the owner's call.
---
<!-- inactive-ok-file: ARG-tmp0n928 THEORY-tmpf2eat — Proposed; readings and arguments of the forgetting lead (LEAD-tmp7hpp8), cited with their standing -->
<!-- inactive-ok-file: CLAIM-1223 CLAIM-1369 — Proposed or Deferred; held claims and a work cited -->

# CLAIM-1368: Retention by observed use confirms itself

## The claim

A29 §8: "If Luria makes a claim prominent, agents may retrieve and cite it
more often. If prominence is then justified by citation frequency, the
original allocation of attention becomes self-confirming." After a figure:
"This is the attention economy problem recreated inside the research apparatus." So
"Nucleation should therefore distinguish retrieval frequency from
substantive use, and both from independent importance."

The remedy: "some protected retrieval opportunities for dormant material,
alternative perspectives, and underexplored questions. A small exploration
budget could help detect relevance that the normal retrieval policy
systematically misses."

## Where it sits in the record

- It is why the cache literature's admission and eviction policies
  ([LIT-3271](../literature.d/LIT-3271.md), [LIT-3310](../literature.d/LIT-3310.md)) do not carry over unchanged: they treat
  the access stream as exogenous.
- [CLAIM-1223](CLAIM-1223.md) is the same loop with people in it: a count taken from the
  record, used as a score, is shaped by those it scores. Here the loop
  runs through the record's own retrieval, with no one gaming it.
- [CLAIM-266](CLAIM-266.md) (Active) is the general form: a family of probes that
  supplies the training signal cannot also certify what is preserved.
  Usage that sets availability is such a signal.
- [CLAIM-1369](CLAIM-1369.md), filed from U17 to U19 of the same exchange, is a
  second source of unearned prominence: an entry repeated across many
  generated pages is met many times by an unrestricted search.
- The exploration budget is a form of [CLAIM-1148](CLAIM-1148.md)'s maintained nuclei
  applied to attention.

## How it could be tested

Change some entries' availability at random and watch their retrieval: if
use follows availability, the loop is real (the `defeated_if`).
Survival curves from the record's history ([LEAD-294](../leads.d/LEAD-294.md)) cannot show it
alone, since they observe
use under one availability policy.

## Note of 2026-12-13: Anderson and Schooler (1991), read

Bounds it from the other side ([LIT-tmpxnb1l](../literature.d/LIT-tmpxnb1l.md), [NOTE-tmplypih](../notes.d/NOTE-tmplypih.md),
[THEORY-tmpf2eat](../theory.d/THEORY-tmpf2eat.md)). The best-known account of retention by use, availability
by need estimated from frequency, recency and spacing of past use, is
optimal for a memory whose demands come from an environment it does not
produce: headlines, speech heard, mail received. It does not consider a
store whose retrieval shapes its later demand, which is this claim's case.
[ARG-tmp0n928](../arguments.d/ARG-tmp0n928.md) argues that the account therefore lends no support to granting
a record's availability by observed use. The paper's model of the
environment also lets an item's desirability rise and fall for reasons
outside its use history (p. 407), the case this claim's exploration budget
is for. The note is the assistant's (Claude, in this session).

## Note of 2026-12-13: Bjork and Bjork (1992), read

A parallel to the loop ([LIT-tmpi6yze](../literature.d/LIT-tmpi6yze.md), [NOTE-tmpx4xos](../notes.d/NOTE-tmpx4xos.md)); no relation.
Retrieval strengthens what is retrieved and weakens its competitors under
the same cue: "The information retrieved becomes more retrievable in the
future, and other information can become less retrievable" (p. 37). Use
then reinforces access within a cued set. The chapter calls this adaptive
on the assumption that disuse tracks replacement or a context left behind,
and has no guard for an item disused because of the loop itself. In the
theory the loop costs access, not content. The note is the assistant's
(Claude, in this session).

## Note of 2026-12-13: Yalnizyan-Carson and Richards (2022), read

Qualifies, by analogy ([LIT-tmpft3pf](../literature.d/LIT-tmpft3pf.md), [NOTE-tmpgsg2o](../notes.d/NOTE-tmpgsg2o.md)); no relation. Forgetting
the least recently accessed entries helped an episodic-control agent, but
its demand came from a task through a fixed maze, not from its own
retrieval, and the benefit depended on a representation that let kept
neighbours stand in for forgotten states. The note is the assistant's
(Claude, in this session).

## Note of 2026-12-13: Lieberman and Hewitt (1981) and Ungar (1984), read

Bounds, by contrast. In the collectors ([NOTE-tmp388wa](../notes.d/NOTE-tmp388wa.md), [NOTE-tmph2o1v](../notes.d/NOTE-tmph2o1v.md)) age
and tenuring decide only how often an object is examined, never whether it
is kept, so no allocation of attention can confirm itself: a lifetime
choice "will have no effect upon the semantics of the program" (Lieberman
and Hewitt §10, p. 19). This claim's loop needs the step the record adds,
a policy that decides what stays in view. The note is the assistant's
(Claude, in this session).
