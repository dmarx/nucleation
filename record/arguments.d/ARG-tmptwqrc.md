---
status: Rejected
title: 'Generational collectors'' savings, by analogy, show that a record would save review work by reviewing young entries often and old ones rarely'
statement: >-
  Generational collectors save reclamation work by examining young objects
  often and old ones rarely, because most objects die young; by analogy a
  record whose new entries mostly see little later use would save review
  work by reviewing young entries often and old ones rarely. It does not
  follow: the collectors' saving comes from a scavenge whose cost grows
  with what survives, so that dead objects cost nothing to find, and from
  an age policy that changes only when the unreachable is found; a review
  of a record's young entries reads every one of them, used or not, and
  decides what stays in view
version: 1
form: analogy
grounds:
- THEORY-tmp2muzl
- THEORY-tmp89gzb
concludes:
- CLAIM-1361
tags:
- software-engineering
- databases
date: '2026-12-13'
line:
- records-of-inquiry
- record-as-apparatus
summary: >-
  The support A29 §3 drew for [CLAIM-1361](../claims.d/CLAIM-1361.md)'s review schedule from generational
  collection ("They collect young objects frequently while avoiding the
  cost of repeatedly inspecting long-lived ones"), checked against Ungar
  ([NOTE-tmph2o1v](../notes.d/NOTE-tmph2o1v.md)) and Lieberman and Hewitt ([NOTE-tmp388wa](../notes.d/NOTE-tmp388wa.md)) and rejected for
  the saving: the form transfers, the economics do not. Whether the
  record's entries are short-lived is untouched; that standing lives on
  [CLAIM-1361](../claims.d/CLAIM-1361.md) and its test on [LEAD-294](../leads.d/LEAD-294.md). The wording is the assistant's
  (Claude, in this session); adopting it is the owner's call.
---
<!-- inactive-ok-file: THEORY-tmp2muzl THEORY-tmp89gzb — Proposed; readings and arguments of the forgetting lead (LEAD-tmp7hpp8), cited with their standing -->
<!-- inactive-ok-file: CLAIM-1361 CLAIM-1368 CLAIM-1412 — Proposed; the claim this argument concludes, and claims it cites -->

# ARG-tmptwqrc: Generational collectors' savings, by analogy, show that a record would save review work by reviewing young entries often and old ones rarely

## The inference

[CLAIM-1361](../claims.d/CLAIM-1361.md), from A29 §3: generational collectors "exploit the empirical
observation that many newly allocated computational objects die relatively
quickly. They collect young objects frequently while avoiding the cost of
repeatedly inspecting long-lived ones", and a record could exploit a
falling chance of later use "by reviewing young entries often and old ones
rarely".

## Critical questions

- **In what respect are they alike, and is that the respect the
  conclusion needs?** Both would spend examination where most of what is
  examined turns out not to be kept. That is the respect the hypothesis
  needs, and the sources state it as the claim does, as a premise to be
  measured: Lieberman and Hewitt's "plausible assumption" (§8, p. 17),
  awaiting "actual implementation and measurement" (§9, p. 18). The
  conclusion, though, is a saving of work, and that needs more.
- **What relevant difference is there?** Two. (1) Where the saving comes
  from. Ungar's scavenge copies the live and never visits the dead: "Its
  time cost is proportional to the number of live new objects and thus is
  small" (§8.1); his principles are "Young objects die young" and "For
  young objects, fatalities overwhelm survivors" (§11), and "Copying
  survivors is much cheaper than scanning corpses" (§9). A review of a
  record's young entries reads each of them, the ones that will see no use
  included; it scans corpses, so its cost grows with all young entries, not
  with survivors. (2) What the policy decides. In the collectors age sets
  only how often a region is examined; reachability decides what is kept,
  and a lifetime choice "will have no effect upon the semantics of the
  program, it will only affect the efficiency of garbage collection"
  (Lieberman and Hewitt §10, p. 19). Reviewing young entries often and
  cooling old ones changes what the record's readers meet ([CLAIM-1368](../claims.d/CLAIM-1368.md)).
- **What transfers, and what does not?** Transfers: the hypothesis's form,
  its status as empirical, and two failure modes worth measuring, Ungar's
  premature tenuring ("a promoted object soon becomes unreachable and
  wastes old space", §8.4) and old garbage lingering. Does not transfer:
  the saving, unless a review visits only what is reached from declared
  roots ([CLAIM-1412](../claims.d/CLAIM-1412.md)), and the guarantee that the schedule changes nothing
  but cost.

## Verdict

Rejected: the analogy carries the hypothesis, not the saving the claim
draws from it. [CLAIM-1361](../claims.d/CLAIM-1361.md)'s empirical part stands or falls on [LEAD-294](../leads.d/LEAD-294.md).
