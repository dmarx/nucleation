---
number: 10
status: Active
title: Judge whether a lead proposes untried work, or work nobody has checked for
short_label: "Judge if a lead is new"
slug: judge-novelty
summary: judging, for each of a list of LEADs, whether its study is untried or its
  precedent unchecked, with the record's evidence
revision: 3
date: '2026-12-24'
preface:
- SEC-008
purpose: Judge, for each of a list of LEADs, whether it proposes work nobody has
  done as far as the record has read (`untried`), work whose precedent nobody has
  checked (`novelty-unchecked`), or neither, and report the verdicts with the record's
  evidence. The lead applies them.
used:
- date: '2026-12-05'
  pr: the pull request sweeping the Open leads for the novelty flags
  outcome: 'First use (v1); four workers over the 296 Open leads that are not reading-only:
    34 untried, 211 novelty-unchecked, 51 neither, 73 unsure. The workers split
    on what counts as evidence for untried, on studies run on the record itself,
    and on formal leads whose precursor was read; the lead reconciled ten verdicts
    to the rules v2 states: 27 untried, 215 novelty-unchecked, 54 neither.'
---

# BRIEF-010: Judge whether a lead proposes untried work, or work nobody has checked for

## Parameters

- `{TREE}`: the working tree, shared with other workers.
- `{LIST}`: a file listing your lead codes, one per line.
- `{OUT}`: your findings file, `{FINDINGS}` (see your standing
  instructions), one line per lead.

## The brief

[ADR-171](../decisions.d/ADR-171.md) (`record/decisions.d/ADR-171.md`) adds three curation
flags. Two of them go on leads. Read the ADR first.

- `untried`: the lead proposes a study or experiment (a simulation counts)
  that, as far as the record has read, nobody has done.
- `novelty-unchecked`: the lead's idea has not been checked against what
  others have written.

The owner's purpose is to find what could be published: a lead whose
study nobody has done is an opportunity, and one nobody has checked is a
reading still owed.

### Hard rules

- **Do not edit any file in the tree.** Write only `{OUT}` and files in a
  folder of your own under the scratchpad. Do not commit, push, stage,
  stash, checkout, reset or pull. Do not run `luria repair`, `link --fix`,
  `index` or `lint`.
- **No network.** Judge from the record alone.
- **Never claim more than the record holds.** `untried` needs a sentence
  in the record, which you quote, saying that the works it read do not do
  this study, or that none of them does it. Your own sense that a study is
  new is not evidence. An unsearched belief of novelty is
  `novelty-unchecked`, not `untried` ([ADR-160](../decisions.d/ADR-160.md), rule 5).

### How to judge

Read the whole lead: its plan, its "not yet settled", any history note,
and the entries it `advances` or `operationalized_in`, as far as their
prior-art notes go (search them for "prior art", "precursor", "novel",
"no work read", "none of", "not addressed", "nearest", "already"). Then:

- **`neither`** when the lead proposes no work of its own whose novelty is
  in question: a reading of others' works, a replication or recomputation
  of a result (the record's or another's), coding or tallying the record's
  own entries, an audit, or a study the record says others have already
  run (cite where).
- **`untried`** when the lead's work is a study or experiment, and an
  entry the record holds says that the works it read do not do it. Quote
  that sentence and give its entry code.
- **`novelty-unchecked`** when the lead proposes a study, experiment,
  derivation, model, construction or distinction of its own, and nothing
  in the record says what others have done on it, or the record says the
  check is still to be made.
- **A lead with a reading step that checks its own precedent** (it reads
  the nearest works first) is still `novelty-unchecked` until that reading
  is done.
- **A formal or conceptual lead** is never `untried` (that flag is for
  studies and experiments); it is `novelty-unchecked` or `neither`. When
  its nearest precursors have been read, it is `neither`: a check, even a
  partial one, removes `novelty-unchecked` ([ADR-171](../decisions.d/ADR-171.md)).
- **What counts for `untried`.** A sentence about the works the record has
  read or holds counts, whether it names them ("Xu does not test it") or
  speaks of them together ("No work the record holds has run the
  comparison"). These do not: an unscoped "nobody has run this"; a claim
  of novelty that A or another source made without a search; a sentence
  about the record's own runs ("not yet run here"); and a sentence about a
  neighbouring point, not this study.
- **A study run on the record itself** (its entries, history or apparatus)
  that tests a general claim is judged like any study. Tooling, audits and
  coding of the record's entries, which test nothing general, are
  `neither`.
- **Unsure:** say so on your line. Prefer `novelty-unchecked` to
  `untried` when in doubt.

## Your report

Write `{OUT}` as one line per lead, tab-separated:
`CODE<TAB>untried|novelty-unchecked|neither<TAB>sure|unsure<TAB>reason`.
The reason is at most 25 words. For `untried`, it is the quoted sentence
and the entry that holds it; for `neither`, what kind of work it is.
After the last lead, write a line `---` and, under it, in under 40
lines, anything about the brief that did not fit and your "For the
retro" section. Reply with the pointer your standing instructions ask
for and the counts.

## Changes

- v1 (2026-12-05): first version, for the sweep of the Open leads after
  [ADR-171](../decisions.d/ADR-171.md).
- v2 (2026-12-05): what counts for `untried`, studies run on the record
  itself, and formal leads whose precursor was read, after the first
  run's workers split on them.
- v3 (2026-12-07): the report is a file, `{FINDINGS}`, on the worker's own
  branch, and the reply points to it ([ADR-190](../decisions.d/ADR-190.md)).
