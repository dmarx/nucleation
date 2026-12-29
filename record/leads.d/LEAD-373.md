---
number: 373
status: Open
formerly:
- LEAD-tmp1ua6u
title: 'Add a relation registry and reusable field definitions to luria, and apply them to this record'
short_label: "Add a relation registry"
version: 3
history:
- version: 2
  date: '2026-12-05'
  note: >-
    The luria issue for the relation registry opened, dmarx/luria#423, at
    the owner's go-ahead. A dated note in the body; no other change.
- version: 3
  date: '2026-12-05'
  note: >-
    The registry built in luria (dmarx/luria#424, #426, #427), waiting on a
    release. A dated note in the body; no other change.
stage: idea
method:
- operationalization
tags:
- design-rationale
- software-engineering
date: '2026-12-05'
line:
- record-as-apparatus
advances:
- QUESTION-579
summary: >-
  From A1 §§5 and 6 of the exchange "Consolidate Luria Config" (ChatGPT,
  shared 2026-12-05), which A1 calls "the biggest structural opportunity
  for Luria itself", and the owner's request of 2026-12-05 for "a
  relation registry to make groups of relations reusable". The wording
  is A's; adopting it is the owner's call.
---

# LEAD-373: Add a relation registry and reusable field definitions to luria, and apply them to this record

## What it would do

In luria: a top-level `relations:` table declaring a relation once, with
both ends (its forward field on the source schemes, its converse on the
targets), from which each scheme's declarations are derived; and reusable
field definitions that a scheme takes with `use:`, narrowed locally where it
must be. A1: "It would make it structurally impossible to forget to declare
a converse on one of the target schemes. In a sense, Luria has already
implemented this principle at the instance level: derived edges are computed
instead of stored. This would apply the same principle at the schema level."
Then migrate this record's `luria.yaml`, reporting the declarations that
differ for no reason.

## What is not yet settled

A1's figures check, on 2026-12-05: 198 field and reference declarations, 35
of them textual repeats of another (about 173 lines); `tags` identical on
ten schemes and `line` on eight; `integrated_by` identical on seven, which
`SYNTHESIS.integrates` already lists; 112 references declare a converse. A1
suggests YAML anchors as a stopgap and had not tested them: luria reads its
configuration with `yaml.safe_load`, which resolves anchors, aliases and
`<<` merge keys (checked on 2026-12-05), but an anchor declares no relation
and checks nothing. Whether a group of related flags, such as
[ADR-171](../decisions.d/ADR-171.md)'s, is a reusable field or a vocabulary group is for the design.

## Note of 2026-12-05: the luria issue opened

At the owner's go-ahead, 2026-12-05, opened as dmarx/luria#423: a
top-level relation registry declaring a relation once with both ends, and
reusable field definitions taken with `use:`, with a migration that groups
identical declarations and reports near-identical ones. Measuring for the
issue found the drift A1 predicted, not only the volume: `superseded_by`
is declared on 16 schemes and names its converse on 6; `bears_on` to
QUESTION names its converse `bearing` on 4 and not on SYNTHESIS or EXEC.
Whether each difference is intended is for the migration's report, not
this note.

## Note of 2026-12-05: built in luria, waiting on a release

At the owner's go-ahead of 2026-12-05, three luria pull requests:
- dmarx/luria#424 (merged, released in 1.18.0): the opt-in lint class
  `divergent-relations`. It found the converse drift that dmarx/nucleation#961
  fixes.
- dmarx/luria#426: an acknowledgement scoped to the converses it accepts.
- dmarx/luria#427: the registry (`relations:`) and shared fields
  (`fields:`, `use:`), expanded at load, with `luria upgrade
  relation-registry`.

Fired on a copy of this record's config, the upgrade registered 31
relations and 5 shared fields, and cut 3,209 lines to 2,268. The result
loaded to the same declarations. Two of the planner's assumptions were
wrong on this record: a remote target (ANTH) and an intended `required`
difference (`reviews`, per [ADR-115](../decisions.d/ADR-115.md)). Both were found by the dry run's
notes and fixed before the pull request opened.

What remains is this record's migration. It waits for a luria release
that carries [#427](https://github.com/dmarx/nucleation/issues/427), because a release without it would read the
`relations:` table as nothing.

## History

- v2 (2026-12-05): the luria issue opened.
- v3 (2026-12-05): the luria work built; migration waits on a release.
