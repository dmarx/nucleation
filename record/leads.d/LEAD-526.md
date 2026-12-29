---
number: 526
status: Open
formerly:
- LEAD-tmpcsplt
title: 'Split the CASE scheme, with observations of the world as a scheme of their own'
short_label: "Split the CASE scheme"
stage: idea
delegation: agent
method:
- operationalization
urgency: medium
priority: 40
tags:
- design-rationale
- databases
date: '2026-12-21'
line:
- records-of-inquiry
- record-as-apparatus
advances:
- QUESTION-503
summary: >-
  The owner, on 2026-12-21: "we should probably split the CASE scheme, and
  at least one of the resultant splits should probably be in the vein of
  "observation"". CASE now holds 509 entries of six kinds that do
  different work. Some report what was found in the world, and the others
  build a scenario or a design. Their kind and standing combine in ways
  the scheme cannot keep apart. The plan's wording is the assistant's
  (Claude, in this session).
---

<!-- pattern-ok-file: retired-citations CASE-509 — Proposed; named as an observation of the record filed among cases -->
# LEAD-526: Split the CASE scheme, with observations of the world as a scheme of their own

## Why

CASE is "an example the argument uses" ([ADR-042](../decisions.d/ADR-042.md)). Its `kind` and
`standing` axes are orthogonal by design. On 2026-12-21 the 509 cases
counted as follows:

| kind | standing | cases |
|---|---|---|
| executed-study | documented | 101 |
| specimen | documented | 91 |
| proposed-study | stipulated | 63 |
| construction | stipulated | 60 |
| construction | fictional | 56 |
| thought-experiment | fictional | 43 |
| thought-experiment | stipulated | 42 |
| reported-study | documented | 24 |
| specimen | stipulated | 15 |
| executed-study | stipulated or fictional | 10 |
| other combinations | | 4 |

Two families do different work under one scheme:

- **Observations.** These are documented specimens, executed studies
  and reported studies, 216 cases. Each says what was found, and a
  reader can check it against its sources. They are the record's
  evidence about the world, including about the record itself:
  [CASE-509](../cases.d/CASE-509.md) counts the record's own history. Their relations are
  evidential (`grounds`, `bears_on`, `reported_in`). They are corrected
  when a measurement is wrong, not when an argument changes.
- **Constructions.** These are thought experiments, formal
  constructions and stipulated specimens. Each is built to hold
  something fixed, and it shows what is coherent, not what is common.
  Its relations are `illustrates`, `variant_of` and `counterexample_to`.

**A proposed study is a third thing.** It is a design not yet run. It
has no results, and it is closer to a LEAD's plan than to evidence.
When it is run, the record's practice is to file the executed study as a
new case, so one design becomes two entries in the same scheme.

**The scheme already strains.** Ten executed studies are stipulated or
fictional. [CASE-030](../cases.d/CASE-030.md) is one: a run whose texts the assistant wrote to
order, filed as a fictional executed study. The kinds and standings that
can be filed include combinations with no clear meaning. DP-016 reads
that as the model no longer expressing a distinction. An observation
also does a job a construction cannot: a claim with an empirical warrant
should rest on one, and today nothing structural says so. A check of
the form "an empirical claim grounds at least one observation" cannot
be written while observations and constructions share a scheme.

## What would do

A proposal, as a decision document, that:

1. Names the split. At least one resulting scheme collects observations,
   meaning what was found, with a checkable source. Candidates for the
   rest:
   - one scheme for constructions and thought experiments;
   - the proposed study moved to a LEAD (or to its own scheme), whose
     execution `operationalizes` it.
2. Says what happens to `standing` in each new scheme. An observation
   may need only `documented`, so the axis may not survive the split.
   It also says where the ten executed studies that are not documented
   go.
3. Gives each scheme its relations, and the check an empirical warrant
   then admits.
4. Gives the migration, which renumbers or moves 509 entries and the
   citations to them. It also weighs a lighter path that defers the
   migration: a `kind` group on CASE (as `status` has groups) that
   checks can read, with the move done later.

A survey of how the 509 cases are cited would tell whether the families
are cited differently. If claims ground on constructions as often as on
observations, the record is using constructions as evidence, which is
itself a finding.

The split is also a case of [QUESTION-503](../questions.d/QUESTION-503.md) in the record's own design. That question asks whether knowledge of a made thing differs in kind from knowledge of a given one. A construction is made, with its facts fixed by its definition, while an observation is given and checked against a source.

## Where it came from

Tracked in dmarx/nucleation#1138.

From the owner's turn of 2026-12-21, after the upkeep study
([CASE-509](../cases.d/CASE-509.md)) and while reviewing the notes the upkeep sweep took off
its entries. That study is itself an observation of the record, filed
as an "executed study" case beside thought experiments.
