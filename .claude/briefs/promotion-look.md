---
name: promotion-look
version: 1
status: current
purpose: >-
  Read one shard of a promotion review (the promotion-review skill): the
  Proposed entries a manuscript cites, pre-sorted by script, and return a
  verdict on each, promote or leave, with the reason. Read-only.
used: []
---

# Brief: a promotion review, one shard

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

The owner ruled on 2026-12-07 (ADR-tmp0ao99, the decision this review
carries out): **an entry worked into a manuscript's argument is held by the
record.** Its wording is adopted, whoever wrote it, and it is promoted
(Active; a SYNTHESIS, Current) unless the record says otherwise. Proposed
marks doubt (ADR-179); a manuscript's use is the owner's adoption. So the
question for each entry is not "should we believe this?" but "does the
record say anything against holding it?" The record says something
against it when:

- **an objection stands**: an Active or Proposed entry `objects_to`,
  `undercuts`, `counterexample_to`, `denies` or `rivals` it, and nothing on
  the record answers that objection;
- **a dated note tells against it**: a "Note of …" section says a reading
  qualifies or contradicts it, that it is mispaired, too broad, or awaiting
  something, and nothing later settles that;
- **its own text marks it unheld**: `role: counter`, `supposed` or
  `disclaimed` (a position the record states in order to answer or
  suppose, not to hold), a `status_note` giving a reason it stays Proposed,
  or a `defeated_if` the record already meets;
- **it rests on a retired entry**, which no promotion fixes;
- **an ARG**: an argument's status is a verdict on its route (ADR-061,
  ADR-136). Promote one only if its body answers its form's critical
  questions and its grounds carry its conclusion; otherwise leave it, saying
  which question is open;
- **a SYNTHESIS**: Current only if it still maps its scope's components as
  they stand (ADR-084, ADR-151); leave it if components have been retired,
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

1. Read `CLAUDE.md`, `docs/record.md` on the kinds in your shard, ADR-179,
   ADR-061 and ADR-084.
2. For each row, open the entry at `{TREE}/<path>` and read its title,
   statement or body, frontmatter and every dated note. For each code in
   `against_in_force` and `against_proposed`, open that entry and read what
   it says against this one and whether anything answers it. Do not judge
   from the script's fields alone: they say where to look (ADR-181).
3. Give a verdict:
   - **promote**: nothing on the record tells against holding it;
   - **leave**: something does; give the reason in one line, citing the
     code or note that carries it (ADR-183).
   A `blocked` row's verdict is conditional on its premises; say
   "promote if premises promoted" where that is the only obstacle.
   For the blocking-premises shard, the entries are not cited by a
   manuscript; they are premises of entries that are. Apply the same test.
4. Where you find something the record should fix (a mispaired citation, a
   stale note, an objection that was answered without a relation), note it
   in a separate list. Do not fix it.

## Never

- Never edit, commit or push anything. This brief is read-only.
- Never send an email address to any outside service (ADR-008). You need
  no outside service.

## Report

Return as your reply, not a file:

1. A table `code | verdict | reason`, one row per entry, in the shard's
   order, `reason` empty for a plain promote.
2. Counts: promote, leave, conditional.
3. The list of things the record should fix.

## Changes

- v1: first version, for the promotion review of 2026-12-07.

## Known failure modes

None yet.
