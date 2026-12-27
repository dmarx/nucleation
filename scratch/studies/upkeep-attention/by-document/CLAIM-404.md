# CLAIM-404, note by note (2026-12-22)

This is the second document in the note-by-note pass (ADR-200, point 4; queue rank 2, 20 notes). The rule is the one used for CLAIM-478. A note comes off only if both of these hold:

- what it says about this claim is now in the claim's body, or is held in full where its subject lives;
- nothing still in the record cites it by its date.

One thing has changed since CLAIM-478: readings now name the entries they bear on in their own `bears_on`, and the entry lists them through `bearing` (ADR-tmpassmt v3). The reason CLAIM-478 kept its prose-only support notes, "without them the claim's page would not show them", no longer holds. Each reading below was checked to name CLAIM-404 in `bears_on` and to carry the note's content in its bullet.

Abbreviations, as for CLAIM-478:
- **fold**: the content is now stated in the body;
- **held**: carried by the reading or entry named.

| # | Note | Decision | Reason |
|---|---|---|---|
| 1 | 2026-11-12: outside governance across organisms, platforms and newsrooms | off: fold + held | The extensions (CLAIM-660 and CASE-244, CLAIM-656) are now in the new "only routes" bullet. The X feed point, and its correction, are held in NOTE-1742's bullet on this claim. The platform point is CLAIM-342's. |
| 2 | 2026-11-12: Sabour, Liu et al. | off: held | NOTE-1762. |
| 3 | 2026-11-12: the transaction test | off: held | NOTE-1783: "leaves open", an analogy. |
| 4 | 2026-11-12: Liang, Li, Aroles and Granter | off: held | NOTE-1743, including the shadowbanning loop. |
| 5 | 2026-11-12: Boxer, McFowland and Neill | off: held | NOTE-1741. |
| 6 | 2026-11-12: Bisiani et al. | off: held | NOTE-1745. |
| 7 | 2026-11-12: Radsch | off: held | NOTE-1795. |
| 8 | 2026-11-12: Étienne Brown | off: held | NOTE-1792. |
| 9 | 2026-11-12: Gauthier et al. | off: held | NOTE-1742, with the caveat about populations. |
| 10 | 2026-11-12: Lefèvre et al. | off: held | NOTE-1777. |
| 11 | 2026-11-15: a third route, through circumstances | off: fold + held, repointed | Now in the "only routes" bullet, with A11 §4's normative manipulation. The open question it left, third route or a case of evidence, was answered by notes 15 and 18: CLAIM-703 holds it as a route. CLAIM-701 cited this note by date; it now cites the body (v6). |
| 12 | 2026-11-16: Umpleby | off: held | NOTE-2017 ("Left open"; "Relation: none"). |
| 13 | 2026-11-16: Keller | off: held | NOTE-2005. Its bullet on this claim was under "From the reading of 2026-11-16", outside the bearing section. It moves into the bearing section, so that `bears_on` names it (v3). Keller's p. 20 is also quoted in the body. |
| 14 | 2026-11-16: de Boer and Raaphorst | off: held | NOTE-1997. Its leads were not bold, so `bears_on` missed it. They are now bold. The note's caveat (a partial fit: INSPECT is the organization's own system) was not in the bullet at first; the review of #1154 found it, and it is now there. |
| 15 | 2026-11-17: reflexive control again | off: fold + held | The route that moves neither a*(e) nor U, and CLAIM-713's condition and CLAIM-726, are in the "only routes" bullet. A11 §6's caution is in "That any institution is captured". |
| 16 | 2026-11-22: the loop between two institutions | off: fold + held, repointed | The body said "the two-institution version has not been derived". That was stale, and the note corrected it only below the body. The bullet now states CASE-401's condition (CLAIM-1000), CLAIM-1202's four cases and CLAIM-1021. The owner's ruling on the warrant is LEAD-tmpow089, whose provenance is repointed to the bullet. |
| 17 | 2026-11-24: "Memes, Contracts, and Systemic Normativity" | off: fold + held | CLAIM-1307 (formation) is in the "only routes" bullet; it `rests_on` this claim. A7's miscitation of CLAIM-340 is in that exchange's curation log (2026/11/24/205621, line 292), and does not touch this claim. |
| 18 | 2026-11-25: a correction ("three routes") | off: fold | It corrected note 17. The body now lists the routes. |
| 19 | 2026-11-27: the training loop | off: fold + held | CLAIM-1438 `rests_on` this claim, and the objection is CLAIM-1363's. Both are named in the "only routes" bullet. |
| 20 | 2026-12-11: Mississippi's Parole Board | off: held | NOTE-2559 and NOTE-2560. Their leads were not bold either; they are now bold. |

All 20 come off. Two citations by date are repointed: CLAIM-701 and LEAD-tmpow089. The claim's statement is unchanged (v16).

## What this document teaches

1. **The derived list is what made the difference.** 13 of the 20 notes stood only because the readings they reported had no other way onto the claim's page. Now that `bears_on` gives them one, CLAIM-478's notes 10, 12, 14 and 15, which stayed for that reason alone, are owed the same review.
2. **The backfill missed leads that were not bold.** In 3 of the 14 readings here, the bearing bullet led with a plain link, so `note_bearings.py` never saw it. Across the record, 122 NOTEs have 295 such leads. A separate fix is owed: the tool should read plain-link leads too, and `write` should add the codes missing from a field that already exists.
3. **A correction below the body is a stale body.** Note 16 corrected "has not been derived" for a month while the body went on saying it. Notes 11, 17 and 18 did the same to "Two routes", one note correcting another. Folding fixed both.

## Review of #1154 (2026-12-23)

A second reader checked all 20 notes cold. 15 were held as the table says. Fixed after review:

| Finding | Fix |
|---|---|
| Note 14's caveat was not in NOTE-1997's bullet, though the NOTE now `bears_on` CLAIM-404 | The bullet states the partial fit and the weak evidence (NOTE-1997 v2) |
| NOTE-1742's bullet pointed at note 1, now removed | The bullet states A23 §2's point and its caveat itself (v2) |
| LEAD-tmpow089's body still cited the note of 2026-11-22, and "though the note said Proposed" | Both places now point to the bullet, and say all three are Active |
| NOTE-2560 dropped note 20's "the converse case" | Restored, with the direction the evidence runs (v2) |
| The routes bullet listed newsrooms (CLAIM-656) and the training loop (CLAIM-1438), which are applications | Moved to "Where it comes from" as applications |
| "flattery on its evidence" did not match CLAIM-1438 | Its rungs as it states them |
| The body named one of CLAIM-1202's four cases | It names all four |
| Notes 15 and 17's labels ("agency-mediated control", "governance character") were held nowhere | Restored in "Where it comes from" |
| NOTE-2005's "Relation: none beyond that" | "the general form only" (v4) |

The hand-written link targets in the routes bullet came over from the removed notes and resolve. They were left alone.
