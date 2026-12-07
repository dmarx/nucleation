---
name: promotion-review
description: A review of the Proposed entries the record's manuscripts cite (claims, cases, terms, THEORYs, syntheses, distinctions, arguments), for promotion - an entry worked into a manuscript's argument is held unless the record says otherwise; it gathers the evidence by script, has each shard read by a worker, puts the promote and leave lists to the owner, and applies the ruling premises first. Use it when the owner asks for a promotion review, before manuscripts are linted, or when many cited entries are Proposed. ADR-tmp0ao99 holds the invariants.
---
<!-- .claude/skills/promotion-review/SKILL.md -->
<!-- inactive-ok-file: ADR-tmp0ao99 — Proposed; the decision this skill carries out, until the owner adopts it -->

# Promotion review

ADR-tmp0ao99 decides what holds: an entry worked into a manuscript's
argument is held, and is promoted unless the record says something against
it. This file says how a review runs, and changes when a step proves wrong.
It mirrors the adoption-review skill, which does the same for decisions.

## 1. Gather the evidence

Cut a branch from `staging`. Run

    python3 -I scratch/tools/promotion_signals.py . <scratchpad>/promo.json

which writes, for each Proposed entry the manuscripts cite: where it is
cited, its voice, role, premises and their statuses, the entries objecting
to it, its dated notes, and a pre-sort (`promote`, `look`, `blocked`), plus
the premises outside the manuscripts that block a cited entry. The script
gathers; it decides nothing (ADR-181).

## 2. Read every shard

Split the rows into shards of about 100 to 250, by the work that cites
each most, and the blocking premises as a shard of their own. Give each to
a worker under the brief `promotion-look`, rendered with
`scratch/tools/render_brief.py` (ADR-tmp8hac8), which returns a verdict
and a reason per entry. Every row is read, the pre-sorted `promote` ones
included: the script cannot read a dated note.

## 3. Put it to the owner

File a curation entry holding the lists: promote, promote if premises are
promoted, leave (with reasons), and what the record should fix. Open the
pull request into `staging` with the checklist: one group per list, with
counts. Say how many statuses would change; many at once is a reason to
say so plainly. Do not change a status before the owner rules (ADR-121).

Before the checklist goes up, and again each time the verdicts change, list
the codes to promote in a file and run

    python3 -I scratch/tools/promotion_consequences.py . <scratchpad>/promote.txt

It names every promotion lint would fail: a premise or ground that stays
Proposed, and an Open question an entry would answer. Put each such
question on the checklist as its own item (ADR-049: Answered or split), and
hold its answers until the owner rules on it.

## 4. Apply the ruling

In the same pull request, or one per work when the ruling is split:

- promote premises before what rests on them, so lint's `inverted_premise`
  and `inverted_ground` hold at each step;
- change each status alone: no version, no history item, no dated note
  (ADR-tmpsvjli). A doubt that remains goes in `status_note`. The
  curation entry lists what changed, with the date and the owner's word,
  and the pull request names the review;
- run `promotion_consequences.py` on what is about to change, and push
  only when it reports nothing;
- leave directives to CI's repair.

Fix what the workers found for the record in its own pull request.
