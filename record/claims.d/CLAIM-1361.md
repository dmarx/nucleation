---
number: 1361
status: Proposed
formerly:
- CLAIM-tmp48l62
title: 'Most new entries are short-lived, by hypothesis'
statement: >-
  Many newly filed distinctions in a record of inquiry are exploratory and
  see little later use, while a smaller share survive criticism, acquire
  dependants and become reusable, so that the chance of an entry's later
  substantive use falls with its age in a way a record could exploit, as
  generational collectors exploit that most new objects die young, by
  reviewing young entries often and old ones rarely; whether it holds is
  empirical, and an entry's generation is in any case separate from how
  readily it should be reached
version: 1
role: thesis
warrant: empirical
defeated_if: >-
  Survival curves from the record's history in which the rate of later
  substantive use does not fall with age, or falls no faster for new
  entries than for old ones, so that age carries no information a review
  schedule could use.
tags:
- databases
- software-engineering
- information-retrieval
date: '2026-11-26'
line:
- records-of-inquiry
- nucleating-argument
bears_on:
- QUESTION-552
summary: >-
  A29 §3 of the exchange "Alignment consequences brainstorm" (ChatGPT,
  2026-11-26): "I suspect Nucleation exhibits something like an epistemic
  generational hypothesis", and "The generational hypothesis is empirical,
  not something we should assume transfers from software memory
  allocation." A proposes it as a more refined alternative to the
  recurrence-based filing convention: cheap provisional entries, promoted
  by corroboration, downstream use, repeated application or assigned
  importance. [LEAD-294](../leads.d/LEAD-294.md)'s replay, with its survival analysis, would
  test it. The wording is A's (ChatGPT, in
  the exchange of 2026-11-26); adopting it is the owner's call.
---
<!-- inactive-ok-file: ARG-tmptwqrc — Proposed; readings and arguments of the forgetting lead (LEAD-tmp7hpp8), cited with their standing -->
<!-- inactive-ok-file: CLAIM-176 CLAIM-1365 — Proposed; held and filed claims cited -->

# CLAIM-1361: Most new entries are short-lived, by hypothesis

## The hypothesis

A29 §3: generational collectors "exploit the empirical observation that
many newly allocated computational objects die relatively quickly. They
collect young objects frequently while avoiding the cost of repeatedly
inspecting long-lived ones." For the record: "Many newly formulated
distinctions are exploratory. A smaller proportion survive criticism,
acquire dependencies, become reusable abstractions, and contribute to
sustained development."

A reads it against the record's filing convention ([CLAIM-176](CLAIM-176.md), coding a
thing the second time it turns up): new claims "could be cheap to
articulate and provisionally preserve without immediately imposing the
maintenance burden associated with mature intellectual structure", and
promotion "could be justified by independent corroboration, substantive
downstream use, repeated successful application, or deliberately assigned
developmental importance". The record's Proposed status already does part
of this.

## Generation is not temperature

A29 §3:

| Dimension | What determines it |
|---|---|
| Generation | Developmental history |
| Temperature | Present accessibility requirements |
| Standing | Epistemic judgment |
| Fidelity | Required representational detail |

This widens [CLAIM-1365](CLAIM-1365.md) by one dimension.

## Held evidence nearby

[CLAIM-863](CLAIM-863.md) and [CLAIM-864](CLAIM-864.md) are about revision, not use: whether a claim with
inbound edges is revised less or more per audit. They are the same kind of
measure from the same history. A29 VII's "retention survival curves"
from the record's git history, substantive use against age beside the share
still maintained, are the test; [LEAD-305](../leads.d/LEAD-305.md)'s event log would supply the
events and [LEAD-294](../leads.d/LEAD-294.md)'s replay the analysis, with recent entries
right-censored. A's chart of such curves is labelled "Hypothetical curves
illustrating the empirical question, not repository data".

## Note of 2026-12-13: Nystrom, Crafting Interpreters, read

Chapter 26's Design Note of Crafting Interpreters ([LIT-tmpa4ids](../literature.d/LIT-tmpa4ids.md),
[NOTE-tmp4rk7n](../notes.d/NOTE-tmp4rk7n.md)) states the software original, the generational hypothesis
that "most objects are very short-lived", as empirical, as this claim
does, and describes promotion after "often just a single collection".
Background: it says nothing about records.

## Note of 2026-12-13: Wilson (1992), read

Wilson's survey ([LIT-tmpel7o9](../literature.d/LIT-tmpel7o9.md), [NOTE-tmp4uqhb](../notes.d/NOTE-tmp4uqhb.md), §4, pp. 24-25) states the
software original of this claim's analogy: "usually between 80 and 98
percent of all newly-allocated objects die within a few million
instructions", and "Of the ones that do survive to be copied once, however,
a large fraction survive through many collections." Both are cited from
other studies of programs, and stated as empirical, as this claim is.
Background: it says nothing about records.

## Note of 2026-12-13: Lieberman and Hewitt (1981) and Ungar (1984), read

The originals of this claim's analogy ([NOTE-tmp388wa](../notes.d/NOTE-tmp388wa.md), [NOTE-tmph2o1v](../notes.d/NOTE-tmph2o1v.md)).
Supports the claim's caution: Lieberman and Hewitt held the premise as this
claim does, as "the plausible assumption that the proportion of garbage is
higher in younger generations" (§8, p. 17), whose test "must await actual
implementation and measurement" (§9, p. 18); their "thinking material"
for "hypothetical worlds, which may eventually be thrown away" (§1, p. 3)
is close to A's exploratory distinctions. Ungar's "Measurements of object
lifetimes proved that young objects die young" (§8) gives no data.
Qualifies the transfer: the collectors' saving comes from a scavenge whose
"time cost is proportional to the number of live new objects" (Ungar
§8.1), and from a schedule that changes only when the unreachable is found.
A review of young entries reads every one, and changes what is in view.
[ARG-tmptwqrc](../arguments.d/ARG-tmptwqrc.md), Rejected, files the judgement: the analogy carries the
hypothesis, not the saving. Ungar's tenuring problem, "a promoted object
soon becomes unreachable and wastes old space" (§8.4), is the matching
risk for promotion "by corroboration, downstream use": an entry promoted
after a few reviews and retired soon after. The note is the assistant's
(Claude, in this session).
