# Promotion review of 2026-12-08: blocking premises and session THEORYs

Worker: promotion-look brief, version 4 (ADR-187, ADR-179, ADR-189, ADR-190).
Read from origin/staging at db0781d40f. These verdicts are proposals for the
owner. I read each entry's frontmatter, body and every dated note, opened
each entry that objects to it or rivals it, and checked each premise's
status. For shard 2 I also opened each NOTE the dated note names, checked
that it is Read and reads the THEORY's LIT, and spot-checked the passages
the corrections rest on.

Verdicts:
- **promote**: nothing on the record tells against it.
- **promote after correction**: a dated note says the wording misstates or
  overstates the work or the claim. Promote once the named correction is
  made.
- **conditional**: promote if the named premises are promoted.
- **leave**: something on the record tells against it.

Where a premise is still Proposed and is the only thing left open, the row
says promote and names the premise ("Premises in other shards", brief v1).

## Shard 1: blocking premises (32)

These entries are not cited by a manuscript. They are premises of entries
that are. The brief's test applies to them unchanged.

| code | verdict | reason |
|---|---|---|
| CLAIM-1381 | promote | Its premise CLAIM-1406 is Proposed. No objection or dated note. |
| CLAIM-483 | promote | Its status_note and the note of 2026-11-22 wait only on a test that has not been run: a move-by-move reading of an exchange with another owner or another assistant family. Open LEAD-079 carries that test. CASE-306 did not meet the defeater on a second exchange. The status_note should be cleared when it is promoted. |
| CLAIM-811 | promote after correction | The note of 2026-12-02 (A18 §7) finds that the statement's first clause, "gradient flow into a degenerate minimum relaxes algebraically, not exponentially", reads as general. The body and the defeater confine it to the balanced line. Correction: make the first clause carry the restriction, e.g. "on the balanced line of a k-fold product loss, gradient flow relaxes algebraically …". The change is waiting on the owner. |
| TERM-137 | promote after correction | The note of 2026-11-21 (Transtrum et al.) qualifies sense 4: "identified given enough data" holds only locally, near the point where I is evaluated. Globally, a sloppy combination can run to a boundary where it is unidentified. Correction: write sense 4's "what small means" as "identified locally given enough data". |
| CLAIM-170 | leave | Its status_note says that CLAIM-168 (Proposed, `objects_to`) is unanswered in the part that bears on this claim: several self-consistent factorizations at a fixed level. CLAIM-174's reply grants that this part is open. |
| THEORY-2399 | promote | Read in NOTE-2540 (2026-12-08), and the promote_when is met. The filing was an expected reading; this reading of the work is independent of it. No rival. |
| CLAIM-1372 | promote after correction | The note of 2026-11-27 (DISTINCTION-002) says that, relative to approval, sycophancy is a proxy optimum (TERM-108), not a shortcut. It is a shortcut only relative to the correctness that approval was meant to track. The statement does not say which objective it means. Correction: say "a shortcut relative to the correctness approval was meant to track". Its premises CLAIM-1406 and CLAIM-1387 are Proposed. |
| TERM-200 | leave | Its status_note says the definition is unsettled: TERM-201 refines it while doing what clause 3 excludes (DISTINCTION-008), and the owner has not ruled. The note of 2026-12-06 adds a second pressure on clause 3. |
| THEORY-2375 | leave | An expected reading: LIT-3403 (Walker) is unread and no NOTE reads it. |
| CLAIM-1405 | promote | Its premises CLAIM-1258 and CLAIM-1424 are Proposed. CLAIM-1424 is in this shard (promote). The note of 2026-11-28 records a complement, not an objection. |
| THEORY-2376 | leave | An expected reading: LIT-3402 (Brighouse and Swift) is unread and no NOTE reads it. It also has a declared rival, THEORY-2371, which CLAIM-1697 uses. |
| THEORY-2407 | leave | Read in NOTE-2477 (2026-12-08), and the promote_when is met. But `rivals` THEORY-2548 (Krier) is unsettled, and the record uses that rival (CLAIM-1400, CLAIM-1620; the owner called Krier "extremely close to the position we are taking"). The note of 2026-12-08 finds the two closer than the rivals note says and leaves narrowing the edge to the owner. The reading itself is sound, so the only hold is the rivals edge: if the owner narrows or drops it, promote. |
| CLAIM-1392 | promote | Its premise CLAIM-1381 is in this shard (promote). |
| THEORY-794 | promote | Read in NOTE-525. No rival, and THEORY-117 (Active) is its evidence. It is held back only because its checkpoints were chosen by oracle selection on the test pairs, which is waiting on a test. **Needs a LEAD**: rerun the volume-against-diversity comparison with model selection on a validation split disjoint from the unseen pairs. No LEAD names THEORY-794 or QUESTION-207. |
| THEORY-2410 | leave | An expected reading: LIT-3380 (Geirhos et al.) is unread and no NOTE reads it. LEAD-286 plans the reading. |
| THEORY-2402 | leave | An expected reading: LIT-3376 (Manheim and Garrabrant) is unread and no NOTE reads it. LEAD-311 plans the reading. |
| CLAIM-1358 | promote | Its premises CLAIM-1424 (this shard) and CLAIM-1408 are Proposed. The note of 2026-12-08 (Moles Velázquez) records a limit, not a defeater: the claim does not say its class is exhaustive. It leans on dual-process accounts that are unread; Open LEAD-309 reads them. |
| CLAIM-1424 | promote | Its premise CLAIM-1408 is Proposed. CLAIM-1360 and CLAIM-1450 are Active. |
| CLAIM-1382 | leave | It is Alternative B of an open fork whose Alternative A is CLAIM-1373 (Proposed). The two are exclusive, and choosing between them is the owner's call. Promote if the owner takes its use by CLAIM-1379, CLAIM-1401, CLAIM-1446 and CLAIM-1584 as choosing B. |
| CLAIM-1489 | conditional | Promote if CLAIM-649 and CLAIM-651 are promoted. That is its status_note's only hold. A15's narrowing of part 1 is already recorded in the body, and the statement's wording ("communicate") fits it. |
| CLAIM-1473 | promote | Its premise CLAIM-1471 is Proposed. The note of 2026-12-08 records a parallel with no relation. The test against standard models is LEAD-321. |
| TERM-066 | leave | Its status_note: the owner has not chosen between the fidelity-relative sense and the institutional sense, and QUESTION-087 is Open. The term's own "What would settle it" names that choice. |
| TERM-129 | promote after correction | The note of 2026-12-06 (A17 §3) says that "a restriction on one is not a restriction on another" holds only at an instant: where competence is kept by exercise, a restriction on exercise erodes competence over time (CLAIM-605). Correction: "independent at a time, and coupled over time where competence is kept by exercise". The question in the note of 2026-12-04 (whether practical authority is a fifth component) would add to the term; it is not against it. |
| THEORY-076 | leave | Read in NOTE-464, but `rivals` THEORY-067 (Ainslie) is unsettled ("Neither tests the other"), and the record uses that rival widely (CLAIM-027, CLAIM-156, CLAIM-169, CLAIM-198, ARG-206, SYNTHESIS-037 and others). |
| CLAIM-169 | conditional | Promote if THEORY-067 is promoted. Its status_note makes that the only hold, and THEORY-067's hold is its untested mechanism, which is waiting on a test (Open LEAD-078). The note of 2026-11-26 records a complement. |
| THEORY-444 | promote | Read in full in NOTE-735. No rival is declared (THEORY-511 extends it). The body already records that Strawson's watcher case shows the three intentions are not sufficient. |
| THEORY-2381 | leave | An expected reading: LIT-3370 (Topkis) is unread and no NOTE reads it. |
| CLAIM-286 | leave | Its status_note: ARG-036, the one argument that concludes it, fails its critical question, and CLAIM-467 (Active) undercuts that argument. The note of 2026-11-22 adds LEAD-077's run (CASE-338, CLAIM-906), which answers ARG-036's question against the claim. |
| THEORY-1114 | promote | Read in NOTE-1284 and NOTE-1253. Its status_note waits only on a study that has not been read: a primary study that varies only the frame, from outside the originating group or preregistered. Its declared rival THEORY-1112 is not used by any claim. **Needs a LEAD**: that study. |
| THEORY-1548 | promote | The source's argument is read (NOTE-1688), and the report is held Active in THEORY-1504. This entry's promote_when asks for a computation or the cited numerics, which is waiting on a test. No rival. **Needs a LEAD**: the cubic–quintic CGLE simulation that its promote_when (i)–(iv) describes. |
| THEORY-1507 | promote after correction | Its status_note and version 2 find the reading (NOTE-1694 v2) confirms each clause for Tong's BPS solitons only. Saturation of the bound holds where the couplings are "tuned to critical values". Correction: replace "and the soliton saturates the bound" with "and a BPS soliton, at critical couplings, saturates it". The general wording still waits on a standard treatment of kinks. **Needs a LEAD** for that reading: none names THEORY-1507, and LEAD-092 is generic. |
| THEORY-120 | leave | It has four declared rivals, all unsettled: THEORY-029, THEORY-054 and THEORY-122 (Proposed) and THEORY-121 (Active). Its status_note adds that the texts which settle the later criteria are Unavailable, and that the record has not run THEORY-029's dilemma against the 1971 text. |

Counts for shard 1: **promote 12**, **promote after correction 5**,
**conditional 2**, **leave 13** (32 in all).

## Shard 2: THEORYs read on 2026-12-08 (15)

The test, as the lead gave it:
- (a) a NOTE on the record reads the work, and the THEORY's dated note of
  2026-12-08 says its promote_when is met;
- (b) on reading that note and the NOTE, I agree that the promote_when is
  met (it asks only for what the title asserts, ADR-065);
- (c) nothing on the record tells against it.

For all 15, every NOTE cited is `status: Read` and reads the THEORY's
source. No entry `objects_to`, `undercuts`, `counterexample_to`, `denies` or
`rivals` any of them, except THEORY-2498, which THEORY-2631 `corrects`.

| code | verdict | reason |
|---|---|---|
| THEORY-2462 | promote after correction | (a) and (b) hold in NOTE-2519. But the statement's "given a budget of detected overfitting events" misstates Theorem 25: the condition is on Z_i, the number of queries whose training estimate is in fact more than τ/2 off, not on detections (NOTE-2519, CLAIM-1968). Also, the max-information bounds hold for pure differential privacy only (NOTE-2519, p. 4). Correction: "given a budget of queries whose training estimates are in fact more than τ/2 off", and "pure differential privacy … bound it". |
| THEORY-2463 | promote | (a) and (b) hold in NOTE-2512: Theorems 9–11, Theorem 2 and Corollary 16, and §1.1. CLAIM-1970 finds a false lemma (Lemma 30) in the written proofs of Theorems 9 and 10. It grounds on this THEORY and does not object to it: the paper states what the THEORY says, and the transfer by McDiarmid (Theorem 11) is sound. See the fix list. |
| THEORY-2225 | promote | Read in NOTE-2315. The promote_when's second branch, "the same group's longitudinal follow-up, read, confirms the direction", is met by NOTE-2494 (LIT-3084): continuity did not predict later concern (β = 0.01, p = .497). Cautions for the owner: the same authors, and a baseline sample that may overlap this work's. The promote_when explicitly allows the same group. |
| THEORY-2311 | promote | (a) and (b) hold in NOTE-2471: each clause on p. 165, the Searle model on pp. 173–176. The precisions (speech-act analogues rather than speech acts; "Imperative" or demand; a doubted fifth move) do not contradict the statement, which says "like utterances". Its "Bearing on the record" needs a correction, which the note itself supplies (see the fix list). |
| THEORY-2328 | promote | (a) and (b) hold in NOTE-2497 (pp. 184–187). The one precision, that affective reactions include changed liking as well as contagion, is already in the statement ("emotion or liking"). |
| THEORY-2314 | promote after correction | (a) and (b) hold for the four levels in NOTE-2539. The note gives two corrections to the statement. "Coordinating action" is the dyad's function in the paper, not the group's (whose functions are boundaries, roles, status and shared goals). And the cultural level also perpetuates "cultural ideologies and power structures" (ms. p. 8). Correction: move "coordinating" to the dyad, give the group "helping meet shared goals", and add ideology and power structures to the culture. |
| THEORY-2380 | promote | (a) and (b) hold in NOTE-2477: the thesis is quoted from §1.2, p. 3, and the conclusion from p. 14. The precisions ("modulo some weak constraints"; possibility, not ease) fit the statement's "more or less" and "in principle". No rival. |
| THEORY-2409 | promote | (a) and (b) hold in NOTE-2498: the definition is from the abstract, the five desiderata from §2, Theorems 1, 2 and 6 show the failures, and p. 9 says the field "remains wide open". The statement's "keep the shutdown mechanism working" is Desideratum 4 in its successor form, as the note says. The note of 2026-12-05 (Krier) does not engage the formal problem. |
| THEORY-2404 | promote | (a) and (b) hold in NOTE-2528: the abstract, p. 4, §2 and Table 2. Precision: in the experiment the scarce trusted labour is GPT-4 standing in for humans (pp. 4–5). The statement's "trusted human auditing" is the paper's framing, not its experiment; this is a wording point, listed below. |
| THEORY-2418 | promote | (a) and (b) hold in NOTE-2534: the abstract, §2, §3 and §§4.2–4.4. The qualification in the note of 2026-12-08 is about the THEORY's bearing on CLAIM-1601, not about its statement. |
| THEORY-2403 | promote | (a) and (b) hold in NOTE-2467: pp. 1, 5, 9 and 11. The precision, that the AI is to read and predict normative structure rather than embed particular norms, fits the statement's "model and draw on that structure". The note of 2026-12-05 (Krier) gives a compatible remedy, not an objection. |
| THEORY-2420 | promote after correction | (a) and (b) hold in NOTE-2532 for the drops, the preserved order and the linear fit. But the statement says the authors attribute the drop "rather than to adaptive overfitting". The authors call the distribution gap "the primary reason" and say their experiments "do not exclude" a roughly constant adaptivity drop (p. 11). On ImageNet the gap is close to constant (CASE-475). Correction: "attribute the drop mainly to the new sets' harder distribution, finding no growing adaptivity gap, without excluding a constant one". The title's "points to" can stand. |
| THEORY-2475 | promote after correction | (a) and (b) hold in NOTE-2489 for what the title asserts (pp. 8–9). The dated note gives two corrections. **"instead" overstates**: Bich grounds purposiveness in *regulated closure*, closure together with regulatory control, and does not put regulation in place of closure (p. 9). **"triggered by perturbations"** is the 2016 paper's wording (THEORY-2221); here control constraints are "sensitive to the state of the system or the environment" (p. 8). Correction: "purposiveness is grounded in regulated closure, closure together with regulatory control: dedicated second-order constraints … that, sensitive to the state of the system or its environment, modulate …". |
| THEORY-2507 | promote | (a) and (b) hold in NOTE-2536: Theorem 2. The precisions (monotone real-analytic kinetics; Prop. 5.4 needs neither conservation nor bounded solutions) correct the body's "bounded trajectories" aside, not the statement. The statement's "whatever its rate constants" is narrower than the paper's class and true. See the fix list. |
| THEORY-2498 | promote after correction | (a) and (b) hold in NOTE-2480 for the definition, for every network containing a core, and for the five types. But the statement's "from a single reaction that makes more of its own reactant" is wrong. Under the paper's non-ambiguity convention, reaction graphs have no self-loops and every core is strongly connected, so the smallest core is a two-species Type I cycle with its bound intermediate. THEORY-2631 `corrects` this entry on this point. Correction: drop the single-reaction clause, e.g. "fall into exactly five structural types, each a strongly connected cycle of at least two species". The body's Bearing paragraph, which draws on the single-reaction core, should be revised as the note says (the bearing holds on the RAF side, CLAIM-1972). |

Counts for shard 2: **promote 10**, **promote after correction 5**,
**leave 0** (15 in all).

## What the record should fix (not fixed here)

1. **CLAIM-483**: its status_note names a hold that, under the owner's
   ruling of 2026-12-07, is a LEAD (LEAD-079). Clear it at promotion.
2. **THEORY-794, THEORY-1114, THEORY-1548, THEORY-1507**: the tests their
   promote_when names have no LEAD. Each needs one: an honest-selection
   rerun; a frame-only primary study from outside the originating group; a
   cubic–quintic CGLE simulation; a reading of a standard treatment of kinks.
3. **THEORY-2407 and THEORY-2548**: the note of 2026-12-08 finds the
   `rivals` edge broader than the texts support. Whether to narrow it is
   the owner's call. It is the only thing holding back a confirmed reading.
4. **CLAIM-1382 and CLAIM-1373**: the fork has been open since 2026-11-27,
   while four claims rest on Alternative B. Put the choice to the owner.
5. **THEORY-2311**: its "Bearing on the record" section still says the
   directive function is the candidate for CLAIM-1437's precedence and
   that uptake is a grant. The note of 2026-12-08 corrects both: precedence
   is in the commissive move, and uptake is a perlocution analogue. Revise
   the section.
6. **THEORY-2498**: its Bearing paragraph draws a conclusion from the
   single-reaction core that the note of 2026-12-08 says does not follow.
7. **THEORY-2463**: "What it does not show" could cite CLAIM-1970, the gap
   in the written proofs of Theorems 9 and 10. I did not check whether
   Corollary 16's quadratic count goes through Theorem 10.
8. **THEORY-2404**: the statement's "trusted human auditing" could read
   "trusted high-quality labour (GPT-4 in the experiment)".
9. **THEORY-2507**: the body's "in a network with bounded trajectories" is
   more than Prop. 5.4 needs. The kinetics class could be named (monotone,
   real-analytic).
10. **THEORY-2462**: QUESTION-196's title drops the budget condition
    (CLAIM-1968). That is already filed; it is listed here because it is
    the same error as this THEORY's.
11. **THEORY-076**: its body says "The `rivals` relation should be declared
    once that theory is complete", but `rivals: THEORY-067` is already in
    the frontmatter. The sentence is stale.
12. **THEORY-1548**: its body defers wholly to THEORY-1504 and has no
    reading of its own. Its promote_when asks for numerics the review only
    cites. A LEAD (item 2) is the route.

## For the retro

- **Went right**: dumping each entry together with every entry that
  `objects_to`, `undercuts`, `counterexample_to`, `denies` or `rivals` it
  showed the holds at once. Checking whether a rival is *used* by a claim
  then split the THEORY rivals cleanly: THEORY-1112 is unused, so
  THEORY-1114 is promoted; THEORY-067, THEORY-2548 and THEORY-121 are used,
  so their rivals are left.
- **Went right**: shard 2's dated notes were written in one pattern
  ("confirmation, with N precisions"), which made (a) and (b) quick to
  check against each NOTE.
- **Went wrong, or was unclear**: the line between "precision" and
  "correction" in the dated notes is soft. THEORY-2462's note calls
  "detected overfitting events" a precision, but CLAIM-1968 shows it is a
  misstatement. THEORY-2404's note calls "human auditing" a precision, and
  I read it as wording. A brief could ask the reader to say plainly
  whether the statement as written is false.
- **A theory I held that turned out wrong**: I expected the blocking
  premises mostly to be held back by other premises, and so mostly to be
  conditional. Most were held back instead by unread expected readings
  (5), unsettled rivals (3) or open owner choices (3). Only 2 were
  conditional.
