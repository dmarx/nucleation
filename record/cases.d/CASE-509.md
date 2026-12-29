---
number: 509
status: Proposed
formerly:
- CASE-tmpupk02
title: 'Touches, upkeep and revisions of claims with inbound edges'
short_label: "Touches on cited claims"
statement: >-
  Over the record's history to 2026-12-21, claims with inbound rests_on or
  grounds edges are touched (any non-mechanical change to their file) about
  1.65 times as often as claims of the same age with none, and a touch is
  no likelier to be a substantive revision on them (odds ratio 0.93); most
  touches are upkeep, and the forms of upkeep that concentrate on cited
  claims are written-back relations, dated notes and membership
version: 1
history:
- version: 1
  date: '2026-12-21'
  note: >-
    Filed 2026-12-21 by the assistant, at the owner's "File the result, and
    classify the various forms of upkeep so we can be more targeted in our
    sweeps", from a rerun of CASE-307's scripts that the owner's suspicion
    prompted: that the workflow's notes on settled entries make them look
    revised. Scripts, tables and hand-checks are under
    scratch/studies/upkeep-attention/.
standing: documented
kind: executed-study
tags:
- design-rationale
- epistemology
date: '2026-12-21'
line:
- nucleating-argument
- record-as-apparatus
bears_on:
- QUESTION-552
summary: >-
  [CASE-307](CASE-307.md)'s count, rerun on staging's full history (4,540 commits to
  2026-12-21, 2,047 claims) with its own classifier, reproduces its result
  (1.50 at matched age, 95% interval 1.23 to 1.83). Each change to a claim
  file is then sorted by what the commit changed and by its occasion. Of
  13,656 touches, 7 % are substantive revisions; the rest are directive
  comments (20 %), dated notes added (19 %), history items with no counted
  change (16 %), membership in works, lines and tags (11 %), re-pointed codes
  and citation parentheses (9 %), relation fields (8 %), status changes
  (5 %) and smaller kinds. Cited claims are touched 1.65 times as often
  (1.57 to 1.76); per touch, a substantive revision is no likelier on them
  (Mantel-Haenszel odds ratio by age 0.93, 0.77 to 1.10). The touches that
  concentrate most are relation fields (2.53), dated notes (2.30) and
  membership (2.25); directive comments (0.97) and warrant backfills (1.02)
  do not. Substantive revisions concentrate under every occasion, status
  reviews (31 % of them, ranked by reliance by design), readings, rulings
  and exchanges alike; only sweeps (1.27, interval including 1) and the
  residual group do not. Of the record's 6,677 dated notes, a blind
  hand-labelled sample of 154 puts about 42 % as upkeep: status reports
  nearly always, no-relation readings four times in five, readings'
  bearings and developments rarely.
---

# CASE-509: Touches, upkeep and revisions of claims with inbound edges

## What was counted

[CASE-307](CASE-307.md)'s population, classifier and exposure, rerun on staging's history to 2026-12-21 (scripts in `scratch/studies/upkeep-attention/`, copied from `scratch/studies/lead-199/` and extended):

- **Touch.** Any change to a claim's file in a commit that [CASE-307](CASE-307.md)'s classifier does not set aside as mechanical (the CI bot; repair, regenerate, promote and concretization commits) or as the claim's creation or deletion. 13,656 touches.
- **What a touch changed** (`touchkinds.py`), in order: a substantive revision as [CASE-307](CASE-307.md) defines it; a status change; a dated note added; a history item with nothing counted; a dated note edited; a warrant or role backfill; works, line or tags only; relation fields; the status note; other frontmatter; directive comments only; link markup or re-wrapping; text the classifier masks (cited codes, the H1, parentheses of citations).
- **Occasion and form of a substantive revision** (`forms.py`): the occasion from the commit's subject (status review, defect or synthesis review, owner's ruling, reading, exchange, sweep, other), the form from the word-level diff (content, an added section, status or relation wording, a pointer to another entry, vocabulary, warrant).
- **Rates** as [CASE-307](CASE-307.md): Mantel-Haenszel by age bin and risk-set matching over seven days, cluster bootstrap over claims. **Per touch** (`per_touch.py`): the odds that a touch is a substantive revision, cited against uncited, stratified by age bin.
- **Dated notes** (`notekinds.py`): the 6,677 notes on staging sorted into eleven kinds from heading and opening. Two workers labelled a stratified sample of 154 (14 per kind) blind to the sorter, each note with a kind, whether it is upkeep (it changes nothing about what its entry says or how it stands with the evidence) and whether its content is held in an entry it names.

## Results

Rates, cited against uncited at matched age (95 % intervals; bootstraps of 40 to 300 draws):

| Events counted | n | MH by age | Matched, 7 days |
|---|---|---|---|
| Substantive revisions ([CASE-307](CASE-307.md)'s count) | 969 | 1.50 [1.23, 1.83] | 1.48 [1.21, 1.80] |
| Touches of any kind | 13,656 | 1.65 [1.57, 1.76] | 1.85 [1.76, 1.97] |
| Relation fields | 1,053 | 2.53 [2.18, 2.94] | 2.85 |
| Dated notes added | 2,636 | 2.30 [2.03, 2.58] | 2.33 |
| Membership (works, line, tags) | 1,464 | 2.25 [2.07, 2.57] | 1.91 |
| History items, nothing counted | 2,206 | 1.81 [1.60, 2.00] | 1.85 |
| Masked text (codes, citation parentheses) | 1,236 | 1.70 [1.55, 2.01] | 1.65 |
| Status changes | 686 | 1.53 [1.34, 1.70] | 1.66 |
| Directive comments | 2,681 | 0.97 [0.92, 1.04] | 1.40 |
| Warrant or role backfill | 313 | 1.02 [0.82, 1.27] | 0.86 |

**Per touch**, a substantive revision is 5.3 % of touches on claims with an inbound edge and 8.6 % on claims without; stratified by age the odds ratio is 0.93 [0.77, 1.10].

Substantive revisions by occasion: status reviews 298 (1.58 [1.25, 2.03]), readings 166 (1.84 [1.24, 2.68]), owner's rulings 110 (1.63 [0.98, 2.58]), defect and synthesis reviews 105 (1.40 [0.93, 2.23]), exchanges 95 (1.70 [0.98, 2.94]), sweeps 90 (1.27 [0.71, 1.91]), other 105 (0.87 [0.44, 1.37]). By form: content 650 (1.48 [1.12, 1.86]), added sections 111, status, reading-state and relation wording 79, pointers to other entries 71, vocabulary 47, warrant 11; the small forms' intervals all include 1.

Dated notes, hand-labelled share that is upkeep by the sorter's kind: status reports 13 of 14, readings with no relation 11 of 14, exchanges' citation checks 9 of 14, pointers, owner's words, exchanges' content and developments 7 of 14, access attempts 6 of 14, readings' bearings 3 of 14, lead runs and derivations 2 of 14. Weighted by the kinds' counts, about 2,800 of the 6,677 notes. The sorter and the labellers agree on kind for 89 of 154; status reports and lead runs are the reliable kinds, "development" the least.

## What it shows and what it does not

- **The excess is in touching.** Cited claims take more substantive revisions per unit of time because they are touched more; a touch is no likelier to revise them. So [CASE-307](CASE-307.md)'s rate ratio measures attention, as its own validity section suspected (148 of 303 revisions within a day of a first edge).
- **Most attention is upkeep, and the upkeep that concentrates is the record writing onto the entry that is cited.** Relation fields are converses that `luria link --fix` writes on a target from its sources' `grounds` and `objects_to`; membership is the target added to a work or line that cites it ([ADR-178](../decisions.d/ADR-178.md)); dated notes are readings and exchanges written on every entry they bear on (the file-reading brief's step 4). All three grow with the entry's citations by construction.
- **The status review chooses by reliance.** [ADR-057](../decisions.d/ADR-057.md) ranks its worklist by transitive dependents, so the review that makes 31 % of substantive revisions looks at cited entries first.
- **It does not measure audits.** A touch is not an audit: a written-back relation reads nothing. Per audit, [CLAIM-863](../claims.d/CLAIM-863.md)'s form, would need the touches that read the entry, which this count cannot separate.
- **Limits.** The same young record (about 75 days). The touch kinds are mechanical and checked only by their definitions; the note kinds were checked by hand on 154 notes. Sorting a commit's occasion from its subject is rough, and the residual group is mostly owner's rulings the patterns missed.
