---
number: 16
status: Active
title: A promotion review, one shard
short_label: "Promotion review shard"
slug: promotion-look
summary: 'reading one shard of a promotion review ([ADR-187](../decisions.d/ADR-187.md)): a verdict, promote
  or leave, on each Proposed entry a manuscript cites'
revision: 4
date: '2026-12-24'
preface:
- SEC-008
purpose: 'Read one shard of a promotion review (the promotion-review skill): the
  Proposed entries a manuscript cites, pre-sorted by script, and return a verdict
  on each, promote or leave, with the reason. Read-only.'
used:
- date: '2026-12-08'
  pr: https://github.com/dmarx/nucleation/pull/1063
  outcome: Three shards (165, 145, 47 rows) read in full; 84 promote, 10 after a
    correction, 65 conditional on premises, 5 answers held for Open questions, 194
    leave. Conditional verdicts needed cross-shard resolution by the lead; no flaw
    in the brief shown.
---

# BRIEF-016: A promotion review, one shard

## Parameters

- `{SHARD}`: the path of a JSON list of rows, each one Proposed entry with
  the evidence `scratch/tools/promotion_signals.py` gathered: `code`,
  `kind`, `title`, `path`, `works`, `files` (the manuscript files citing
  it), `voice`, `role`, `premises` (code, relation, status),
  `against_in_force` and `against_proposed` (entries objecting to it),
  `notes` (its dated notes' headings), `has_promote_when`, `status_note`,
  and `sort`, the script's pre-sort (`promote`, `look` or `blocked`). The
  blocking-premises shard has only `code`, `kind`, `title` and `n`, the
  number of cited entries each one blocks.
- `{TREE}`: a checkout of `staging` to read from.
- `{SCRATCH}`: a folder of your own for helper scripts.

## The rule you apply

The owner ruled on 2026-12-07 ([ADR-187](../decisions.d/ADR-187.md), the decision this review
carries out): **an entry worked into a manuscript's argument is held by the
record.** Its wording is adopted, whoever wrote it, and it is promoted
(Active; a SYNTHESIS, Current) unless the record says otherwise. Proposed
marks doubt ([ADR-179](../decisions.d/ADR-179.md)); a manuscript's use is the owner's adoption. So the
question for each entry is not "should we believe this?" but "does the
record say anything against holding it?" The record says something
against it when:

- **an objection stands**: an Active or Proposed entry `objects_to`,
  `undercuts`, `counterexample_to`, `denies` or `rivals` it, and nothing on
  the record answers that objection;
- **a dated note tells against it**: a "Note of …" section says a reading
  qualifies or contradicts it, that it is mispaired or too broad, and
  nothing later settles that. **A note that only says the entry is waiting
  on a test, a case or a study not yet run is not against it** (the owner,
  2026-12-07: "promote them and move the untested defeaters into LEADs";
  [ADR-179](../decisions.d/ADR-179.md), Proposed "is a flag … not a waiting room"). Promote it, and name
  the Open LEAD that carries the test, or say "needs a LEAD: <the test>";
- **its own text marks it unheld**: `role: supposed` or `disclaimed` (a
  position the record states in order to suppose or set aside, not to
  hold), a `status_note` giving a reason it stays Proposed, or a
  `defeated_if` the record already meets. **`role: counter` is not unheld**:
  an objection the record holds is a claim like any other ([ADR-032](../decisions.d/ADR-032.md)), and
  many counters are Active. Judge a counter by whether the record answers
  it;
- **it rests on a retired entry**, which no promotion fixes;
- **an ARG**: an argument's status is a verdict on its route ([ADR-061](../decisions.d/ADR-061.md),
  [ADR-136](../decisions.d/ADR-136.md)). Promote one only if its body answers its form's critical
  questions and its grounds carry its conclusion; otherwise leave it, saying
  which question is open;
- **a SYNTHESIS**: Current only if it still maps its scope's components as
  they stand ([ADR-084](../decisions.d/ADR-084.md), [ADR-151](../decisions.d/ADR-151.md)); leave it if components have been retired,
  superseded or added since, and say which;
- **a THEORY**: its `promote_when` is a guide, not a gate (the owner,
  2026-12-07). Promote it if the reading the record holds is stable: read by
  the record (a NOTE), not contested by a rival THEORY the record also uses,
  and relied on. Leave it if it was filed from prior knowledge and never
  read (an "expected reading"), and say so.

A weak or partial use in the manuscript is still a use. Wording you would
improve is not a reason to leave an entry; a factual error is, and you say
what it is.

## Steps

1. Read `CLAUDE.md`, `docs/record.md` on the kinds in your shard, [ADR-179](../decisions.d/ADR-179.md),
   [ADR-061](../decisions.d/ADR-061.md) and [ADR-084](../decisions.d/ADR-084.md).
2. For each row, open the entry at `{TREE}/<path>` and read its title,
   statement or body, frontmatter and every dated note. For each code in
   `against_in_force` and `against_proposed`, open that entry and read what
   it says against this one and whether anything answers it. Do not judge
   from the script's fields alone: they say where to look ([ADR-181](../decisions.d/ADR-181.md)).
3. Give a verdict:
   - **promote**: nothing on the record tells against holding it;
   - **leave**: something does; give the reason in one line, citing the
     code or note that carries it ([ADR-183](../decisions.d/ADR-183.md)).
   A `blocked` row's verdict is conditional on its premises; say
   "promote if premises promoted" where that is the only obstacle.
   For the blocking-premises shard, the entries are not cited by a
   manuscript; they are premises of entries that are. Apply the same test.
4. Where you find something the record should fix (a mispaired citation, a
   stale note, an objection that was answered without a relation), note it
   in a separate list. Do not fix it.

## Never

- Never edit, commit or push anything. This brief is read-only.
- Never send an email address to any outside service ([ADR-008](../decisions.d/ADR-008.md)). You need
  no outside service.

## Your report

Write to `{FINDINGS}` (see your standing instructions):

1. A table `code | verdict | reason`, one row per entry, in the shard's
   order, `reason` empty for a plain promote.
2. Counts: promote, leave, conditional.
3. The list of things the record should fix.

## Changes

- v4 (2026-12-07): the report is a file, `{FINDINGS}`, on the worker's own
  branch, and the reply points to it ([ADR-190](../decisions.d/ADR-190.md)).
- v3: `role: counter` no longer marks an entry unheld; a counter is judged
  by whether it is answered. After the premise check of 2026-12-07 found
  held counters ([CLAIM-184](../claims.d/CLAIM-184.md), [CLAIM-364](../claims.d/CLAIM-364.md)) that dependents rely on, left as
  unheld.
- v2: a note that only waits on an untested test no longer holds an entry
  back; the test goes to a LEAD. After v1's run of 2026-12-07, where
  reviewers left such entries, and the owner's ruling on them.
- v1: first version, for the promotion review of 2026-12-07.

## Known failure modes

- **Counters read as unheld** (v1–v2, 2026-12-07): reviewers left
  counters for their role alone. Fixed in v3.
- **Waiting counted as against** (v1, 2026-12-07): reviewers left entries
  whose only hold was an untested defeater. Fixed in v2 by the owner's
  ruling.
- **Premises in other shards** (v1): reviewers differed on whether a
  Proposed premise reviewed elsewhere made a row conditional. The compile
  resolves premises across shards, on `rests_on` and `grounds`, so a
  reviewer may give promote and name the premise.
