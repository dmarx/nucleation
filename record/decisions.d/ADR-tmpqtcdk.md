---
status: Active
title: "Cite a rule by its code wherever it is relied on, so a search by code finds the reliance when the rule changes"
version: 2
history:
- version: 2
  date: '2026-12-07'
  note: >-
    Adopted at the owner's word of 2026-12-07, "adopt the six
    working-practice ADRs".
tags:
- style
- record
date: '2026-12-07'
summary: >-
  A decision, skill, brief, filing or note that applies a rule, or holds
  back because of one, names the rule's code where it does so, so that
  luria's references and a search by code find every reliance when the
  rule is revised or superseded. Tagged style at the owner's word.
  Rejected: paraphrasing a rule without its code, which is what let
  [ADR-104](ADR-104.md)'s caution outlive it.
---

# ADR-tmpqtcdk: Cite a rule by its code wherever it is relied on, so a search by code finds the reliance when the rule changes

## Context

[ADR-104](ADR-104.md)'s caution survived its supersession by [ADR-tmpwc5v5](ADR-tmpwc5v5.md) in clauses of
[ADR-144](ADR-144.md), [ADR-145](ADR-145.md), [ADR-147](ADR-147.md) and the write-manuscript skill that carried it
without its code, so a sweep worker obeyed it and held back claims the
owner had already ruled members (the devlog note of 2026-12-07, 03:26).
The owner: "if you or a filing agent sees justification to invoke a rule's
wording like this, the code should be cited to make the invocation
discoverable in the event of modification like this. one of the main value
adds of luria is to take care of this sort of thing for us." The owner
asked for this practice as a decision of its own, tagged for the style
guide ([ADR-157](ADR-157.md)).

[RETRO-tmplq2rz](../retrospectives.d/RETRO-tmplq2rz.md) reviewed the session of 2026-12-06 and 07, and the owner
answered its recommendations on 2026-12-07 (the RETRO quotes the answers).
At the owner's review of the first filing (dmarx/nucleation#1008), each
practice is its own decision, since none is expected to change with
another: "grouping should be an indicator that we suspect that future
changes would impact all members of the group together."

## Decision

A decision, skill, brief, filing or note that applies a rule, or holds
back because of one, names the rule's code where it does so. A paraphrase
without the code is invisible to the record's relations and to a search by
code; with it, luria's references, converses and views find every reliance
when the rule is revised or superseded. A brief cites by code each rule it
carries.

## Alternatives considered

- **Paraphrase without the code.** What happened: the reliance was found
  only when a worker obeyed it.
- **Rely on a wording search when the rule changes** ([ADR-tmplulf0](ADR-tmplulf0.md)).
  Kept as well, for what was written before this decision, but wording
  drifts and a search for it misses.

## Consequences

The first application is this pull request: CLAUDE.md's "Working" section
states the practice; the briefs' README makes citing by code part of how a
brief is written; the membership-sweep brief (v5) cites [ADR-054](ADR-054.md) and
[ADR-008](ADR-008.md) where it carried them uncited. Other briefs and the skills gain
codes when next revised.
