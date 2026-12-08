# Promotion review, shard gob: findings

Worker report under the promotion-look brief (v4), for the promotion review of
2026-12-08 under ADR-187. Shard: the 165 Proposed entries the
governance-of-becoming manuscript cites most (95 CLAIM, 41 SYNTHESIS, 9 CASE,
9 THEORY, 6 TERM, 5 ARG). Read on `origin/staging` at db0781d40f. Every verdict
is a proposal for the owner; nothing in the record was changed.

**How the shard was read.** Each entry was opened: statement, frontmatter
(role, status_note, defeated_if, premises and grounds) and every dated note,
the longer ones in full where they bore on the verdict. Each code in
`against_in_force` and `against_proposed` was opened for what it says and
whether anything answers it. Premise statuses were checked against the tree,
not the script's fields (several the script listed as Proposed premises, such
as CLAIM-039, CLAIM-271, CLAIM-1148 and ARG-228, are now Active).

**Syntheses.** A SYNTHESIS was read for its notes and its components, and
checked by script (`syn2.py`, `cov.py` and `scope.py` in
`/tmp/claude-0/s/977116762353/scratchpad/promo-gob/`) for two kinds of drift since its last version: (a) for a line's
own account, Active entries whose first line is that line and that no account of
the line integrates, directly or through a part; (b) for every account, entries
filed after its last version, in its line, that rest on, bear on, answer or
object to one of its components and that no account integrates anywhere. A
synthesis is left when a dated note says it is out of date, or when (a) or (b)
finds Active entries (the defeaters speak of in-force components). Where only
Proposed or Open entries turned up it is promoted, and the entries are named
here. Retired components were checked too: every Superseded component found
(in SYNTHESIS-036, -037, -050, -052) has its successor integrated, and the
Rejected ARGs and Answered or Deferred questions they integrate are mapped as
such, so none of these is a reason to leave.

**Alternatives.** Where the record files two or three readings as alternatives
for the owner to choose, each objecting to the other, every one is left: a
promotion would hold readings the record states are exclusive. They are listed
for the owner under the fix list.

## 1. Verdicts

| code | verdict | reason |
|---|---|---|
| SYNTHESIS-031 | leave | Line account; its coverage defeater is met: Active readiness entries filed since its version of 2026-11-23 (CLAIM-1360, CLAIM-1355, CLAIM-1690, CLAIM-1623) and older ones (CLAIM-1114, CLAIM-921) are integrated by no account, and its note of 2026-12-02 says SYNTHESIS-124's four Active readiness claims lie outside it. |
| SYNTHESIS-038 | leave | Line account; coverage defeater met: 37 Active organizational-normativity entries newer than its last version are integrated nowhere (e.g. CASE-445, TERM-216, CLAIM-1663, CLAIM-1681), and its note of 2026-12-02 says Active CLAIM-1064 is left out, revision waiting on the owner. |
| CLAIM-747 | promote | Premise CLAIM-670 Proposed (in this shard, promote); nothing against. |
| CLAIM-1024 | leave | Active objection CLAIM-1185 stands: its concession on this claim (ADR-059) is due and the owner's to write, not written (notes of 2026-11-24 and 2026-11-25); Proposed CLAIM-1282 states its general form. |
| SYNTHESIS-043 | leave | Line account; coverage defeater met: Active realizability entries filed since 2026-11-19 are integrated nowhere (CASE-374 on CLAIM-566, CASE-389, CLAIM-1646, CLAIM-1439, CLAIM-922). |
| CLAIM-711 | leave | Its status_note (2026-11-23): whether its counterexample removes or relocates friction turns on the sense of TERM-125 left to the owner; promoting it would make a concession due on the owner's CLAIM-710. |
| CLAIM-710 | promote | Objection CLAIM-711 is Proposed and held back on an open sense (TERM-125); it reaches only the hedged "characterizes" reading, which the claim's defeated_if already concedes, and CASE-316 supports "exposes" (note of 2026-11-22). |
| SYNTHESIS-124 | leave | Its note of 2026-11-25 says Active CLAIM-921 (and CLAIM-1288) state part of its theme and are not integrated, which its defeater names; Active CLAIM-1439 and CLAIM-1613 on its component CLAIM-571 are also unintegrated. |
| CLAIM-1343 | promote |  |
| SYNTHESIS-125 | leave | Its note of 2026-11-25 says two parts (institutional sociopathy, CLAIM-1322; the U4 item) predate the owner's rulings of 2026-11-24 and wait on the next synthesis review; a second note corrects its count of Part II's joins (19 stated, 17 actual). |
| SYNTHESIS-047 | leave | Part account dated 2026-11-11; Active entries since then on its components are integrated nowhere (CASE-362 and CASE-367 on QUESTION-276, CASE-365 on QUESTION-361, CASE-411 on CLAIM-328), so it no longer maps its scope. |
| SYNTHESIS-122 | promote |  |
| SYNTHESIS-049 | leave | Line account; coverage defeater met: 27 Active distributed-agency entries newer than 2026-11-23 integrated by no account (e.g. CASE-442, TERM-202, CLAIM-1608, CLAIM-1612, CLAIM-1636); 94 counting older ones. |
| CLAIM-730 | leave | role: supposed; and TERM-124's status_note names its title ("the rule dominates them") as a use that departs from the term. |
| SYNTHESIS-032 | leave | Line account of transient-support; Active entries of the line integrated by no account (CASE-365, CASE-308, CASE-268, CASE-262, CASE-265, CLAIM-951), Active CLAIM-1662 on its component CLAIM-673; its own history (2026-11-26) says the per-component list waits for the line's rewrite. |
| CLAIM-603 | leave | Its status_note (2026-11-06) keeps two holds: the title states the favoured loss generally against NOTE-1685, NOTE-1684, NOTE-1669, and its ground THEORY-1459 (Moore) is not held. |
| CLAIM-728 | leave | Its status_note and note of 2026-11-22: the read sources (THEORY-1985, THEORY-1979) tell against clause 3 ("exercised, and seen, only when an uncovered contingency arises"), ARG-210 is Rejected, and revising clause 3 (alternatives A/B) is the owner's call, unsettled. |
| SYNTHESIS-104 | promote |  |
| TERM-124 | leave | Its status_note (2026-11-18): CLAIM-730's use makes a rule the holder where relatum 2 requires an agent or role; either CLAIM-730 names the holder or the term widens. Otherwise held; a one-line fix to CLAIM-730 would clear it. |
| CLAIM-1060 | promote |  |
| CLAIM-755 | leave | Its status_note (2026-11-20): the witness for the second direction may meet its own defeated_if (arm C's archive counts as a slower variable); a definition of dynamical separation or a new witness is missing. |
| CLAIM-327 | leave | Its status_note (2026-11-20): beside the untested stage two and three (needs a LEAD: the intervention on members' access its defeated_if names), Flack 2017 (NOTE-1216, THEORY-1061) puts weak downward causation at use alone, against its summary's "only the third makes the variable an endogenous level", and the claim has not replied. |
| CLAIM-1287 | promote |  |
| SYNTHESIS-093 | leave | Dated 2026-11-15; Active entries on its components since then integrated nowhere (CASE-377 on CLAIM-685, CLAIM-1658 on CLAIM-673), with Proposed CLAIM-1897, CLAIM-1712, CLAIM-1628. |
| SYNTHESIS-094 | leave | Its note of 2026-12-02 says Active CLAIM-1064 belongs in its scope and is left out (revision waiting on the owner); Active CLAIM-1953 and CLAIM-1954 on its components are also unintegrated. |
| CASE-427 | promote |  |
| CLAIM-1270 | promote | Ground CASE-427 Proposed (in this shard, promote). Its note of 2026-11-25 (no term separates "characteristic structure" from TERM-041's reserved "character") is a wording gap, not against. |
| CLAIM-1280 | promote | Premise CLAIM-1329 Proposed (in this shard, promote). |
| CLAIM-708 | leave | Its status_note (2026-11-18): it is stated in TERM-127, not adopted, and does not say which sense of "answer for that wrong" (culpability, remedial, constitutive) it means, on which its content turns. |
| TERM-127 | leave | Its status_note (2026-11-18): the list of senses has unanswered readings against it (Miller's outcome responsibility, Shoemaker's answerability; note of 2026-11-17), and CLAIM-708, CLAIM-713, CLAIM-726 do not say which sense they use; its note of 2026-12-02 adds a naming collision with "constitutive responsibility". |
| CLAIM-624 | promote | Premise CLAIM-614 Proposed (in this shard, promote). Which sense of TERM-074 bears the duty is left to the owner between CLAIM-876 and CLAIM-877 (note of 2026-11-22); that is an open reading, not an objection. |
| CLAIM-670 | conditional | Promote if premises promoted: it rests on CLAIM-603, which this review leaves on its status_note; nothing else against. |
| THEORY-1483 | leave | Its status_note (2026-11-06): a reconstruction of the model did not reproduce the stability of the high-aid point M that its statement asserts ("a stable high-aid, low-capacity equilibrium"); the paper's own sense of "locally stable" is unread. A possible factual error. |
| CLAIM-960 | promote | Its objector CLAIM-959 is role: supposed and covers only thick membership, which CLAIM-960 excludes. |
| CLAIM-959 | leave | role: supposed. |
| SYNTHESIS-101 | leave | Dated 2026-11-18; Active entries on its components since then integrated nowhere (CASE-364 and CLAIM-950 on QUESTION-478, CLAIM-1625 on CLAIM-737). |
| CLAIM-911 | leave | One of three alternative readings (a, b, c) of CASE-336's variants filed for the owner to choose; CLAIM-912 objects to it and the owner has not ruled (CLAIM-913's note of 2026-11-25). |
| CLAIM-912 | leave | Alternative reading (c), against (a) CLAIM-913 and (b) CLAIM-911; the owner has not chosen among them. |
| CLAIM-913 | leave | Alternative reading (a); CLAIM-911 and CLAIM-912 object to it and the owner has not ruled among the three. |
| SYNTHESIS-103 | leave | Dated 2026-11-18; Active entries on its components integrated nowhere (CASE-443 on QUESTION-480, CLAIM-1658 on CLAIM-727), with Proposed CLAIM-876, CLAIM-1883, CLAIM-1900. |
| SYNTHESIS-098 | leave | Dated 2026-11-18; Active CASE-316 (on CLAIM-710, CLAIM-730) and ARG-228 (on CLAIM-723) bear on its components and are integrated nowhere. |
| SYNTHESIS-099 | leave | Dated 2026-11-18; Active CASE-449 and ARG-283 (on CLAIM-713) and CLAIM-1663 (on CLAIM-703) integrated nowhere. |
| SYNTHESIS-100 | leave | Since 2026-11-18 the account of the line rightful-power (its note of 2026-12-02); 67 in-force rightful-power entries newer than its last version are integrated nowhere, Active entries on its components among them (CASE-443, DISTINCTION-015, CLAIM-1608, CLAIM-1653, CLAIM-1658). |
| CLAIM-729 | leave | Proposed objection CLAIM-752 stands unanswered: no case separates the duty to comply from the duty to support (its status_note of 2026-11-18, after Rawls via THEORY-1977). |
| CLAIM-1331 | conditional | Promote if premises promoted: rests on CLAIM-670 (conditional on CLAIM-603) and CLAIM-1287 (promote). |
| CLAIM-876 | leave | Reading (a) of who bears CLAIM-624's duty, filed as an alternative to CLAIM-877 (CLAIM-624's note of 2026-11-22); the choice is the owner's. Its premises CLAIM-624, TERM-124, TERM-129 are also Proposed. |
| CLAIM-465 | leave | Its status_note (2026-11-06): its one case, CASE-135, shows a release not carried out rather than escalation without a release condition, and its defeated_if's second clause (why release is not TERM-017's suspension) is unanswered; a second case also needs a LEAD. |
| CLAIM-314 | leave | Its status_note (2026-11-18): conceded by CLAIM-308, but its title says without condition that each filing raises the cost of later reuse while its body says most reuse is lookup by code; the title overstates. |
| CLAIM-417 | leave | Its status_note (2026-11-20): the third disjunct of its defeated_if is live (habitus and schemas explain the same transitions; ARG-025 fails that grade), and it cites Swidler and Wacquant, who disagree, for sense 2 without saying which it means (note of 2026-10-22). |
| CLAIM-430 | leave | Its note of 2026-10-29 (Lemmer and Wagner, NOTE-1419): between studies, programmes with no taking part do about as well as taking part, which "weighs toward" its second defeater, unanswered; the within-study tests its status_note names need a LEAD. Its summary's "coined in A3" is also wrong (note of 2026-11-25: the phrase is the owner's, U2). |
| CLAIM-1329 | promote | Proposed counter CLAIM-1276 says of itself that it "does not refute" this claim and only qualifies it (clarification is one productive route, not the only one); the claim's body cites the qualification. |
| CASE-163 | leave | Its status_note (2026-11-24): its figures have not been re-read from dmarx/PerspectiveLab@9f82bfd, as CASE-161 and CASE-162 were before promotion; it goes Active when they agree (a check, not an objection; attach that repository and re-read). |
| CLAIM-487 | leave | Proposed objection CLAIM-024 still holds on the institutional front (CLAIM-024's note of 2026-11-22; CLAIM-890: institutional theory already writes the relations as rules-in-use), leaving only the cross-realizer gain, which one realizer cannot test. |
| CLAIM-024 | leave | Counter answered in part: CLAIM-159 (Active) concedes a difference of question and the Northstar comparison (CASE-325, CLAIM-889) finds a difference control-only models miss, against its "every mechanism"; it holds only on the institutional front (CLAIM-890). Its statement is too broad as it stands. |
| CLAIM-890 | conditional | Promote if premises promoted: grounds include THEORY-076 (Proposed; not in this shard; its promote_when says its two source readings, LIT-488 and LIT-596, are Deferred). Nothing else against. |
| SYNTHESIS-087 | promote |  |
| SYNTHESIS-044 | leave | Dated 2026-11-11; Active CASE-355 (on QUESTION-270) and CLAIM-923 (on CLAIM-347, CLAIM-549) integrated nowhere, with Proposed CLAIM-1939, CLAIM-1793, DISTINCTION-025. |
| CLAIM-440 | leave | Its status_note (2026-11-29): three objections unanswered, CLAIM-441 (flow, exits 1 and 2), CLAIM-468 (clause 3's sign; CLAIM-505's reply only Proposed) and CLAIM-1411 (conceded since 2026-11-30); Active CLAIM-448 also objects. Its premises THEORY-055 and TERM-076 are Proposed. |
| CLAIM-437 | leave | Rests on CLAIM-440 (left), and its status_note leaves its second defeater unanswered (pursuit and consummation individuated only by the dissociations they explain; TERM-072 takes perspectives as given), so it stays even if CLAIM-440 goes Active. |
| CLAIM-442 | leave | Rests on CLAIM-437 and uses TERM-076 (both left); its note of 2026-11-11 records an unresolved disagreement with CLAIM-432 over whether remorse is read on claims or grants. |
| SYNTHESIS-020 | leave | Its note of 2026-11-25 says its "What it does not say" is out of date (CASE-330 has read a record of wins); CLAIM-899 (now Active) and Active CASE-366 bear on its components and are integrated nowhere. |
| CLAIM-432 | leave | Proposed objection CLAIM-431 stands: part 5's test (CASE-405, 2026-11-23) found no case meeting its standard, and nothing answers the objection; its note of 2026-11-11 records CLAIM-442's rival reading of remorse, unresolved. Ground THEORY-055 Proposed (in this shard). |
| CLAIM-431 | leave | Its status_note (2026-10-30): the disanalogy it needs, what about a corporation, unlike a person whose installed remorse is not called prudence, keeps an installed concern answerable to the end it was installed for, is not argued; its first answer's test (CASE-405) settled nothing. |
| SYNTHESIS-037 | leave | Dated 2026-11-11; Active CASE-382, CLAIM-981 and CLAIM-998 on its components integrated nowhere. |
| CLAIM-162 | conditional | Promote if premises promoted: rests on CLAIM-169 (Proposed, not in this shard). Its other wait, a choice probe within a flow episode, needs a LEAD (LEAD-054 reads flow reports, not probes). |
| CLAIM-441 | conditional | Promote if premises promoted: rests on CLAIM-162 (conditional on CLAIM-169). The counter is unanswered (exits 1 and 2 open; exit 3 removed by CLAIM-872), so held as an objection. It uses TERM-076, which is held back by this objection (see the fix list). |
| THEORY-101 | leave | Its status_note (2026-11-29): the thesis is argued in Veit 2023, which the record has not read; NOTE-187 reads only a reply that presupposes it, and its rival THEORY-090, also Proposed, is used beside it (CLAIM-440's note of 2026-10-23). |
| SYNTHESIS-096 | promote |  |
| TERM-163 | promote |  |
| CLAIM-426 | leave | Its status_note (2026-10-30): its own second defeater is unanswered (whether circulation that helps bring about what it says is a new ground, leaving CLAIM-425's rule intact), and its read sources (Land, Soros) give no condition for which judgements' circulation helps make them true. |
| CLAIM-415 | leave | Its status_note (2026-10-30): the one read result for the first clause (LIT-1857) works by compliance under fear of censure, and the claim has not said whether that is the conformity of expression its defeated_if excludes; the third clause has no read result (needs a LEAD: a reading or test of resistance making a judgement consequential). |
| ARG-043 | leave | Critical question 2 is open in its own body: the rival, that the verdict depends on present attribution (the community named in one case, not the other), is not separated; a pair matched on present attribution would be needed. |
| CLAIM-608 | promote | Active objection CLAIM-512's broad horn is taken in as its condition (note of 2026-11-06), so the claim is conditional on A27 §10's tests; its status_note only waits on them. Needs a LEAD: run one of the three tests (counterfactual discrimination, transfer, causal specificity). |
| CLAIM-1184 | leave | Answered: the argument its status_note names, ARG-228, is now Active, as are its premise CLAIM-723 and ground THEORY-1972; whether it goes Rejected is the owner's call (its status_note, now out of date). |
| CLAIM-750 | leave | Proposed objection CLAIM-1062 (single postmortems are the wrong unit) is unanswered (its status_note of 2026-11-23). The rest only waits on CASE-293, the proposed coded corpus. |
| THEORY-468 | leave | Its status_note (2026-11-06): the negative half ("behaviour unrelated to cooperation is morally neutral") has no blind test, and where non-cooperative items appear the programme's own data show them moralized. |
| SYNTHESIS-092 | leave | Active CASE-451, CASE-443 and ARG-283 on its components (CLAIM-682, CLAIM-690) integrated nowhere, with several Proposed (CASE-466, CLAIM-1695, CLAIM-1915, CLAIM-1920). |
| SYNTHESIS-068 | leave | Dated 2026-11-11; its note of 2026-11-25 records gap G3.4 (the invocation of a relationship unmapped); Active CASE-367 and CLAIM-954 on QUESTION-028 integrated nowhere. |
| CLAIM-151 | leave | Its status_note (2026-10-30): Proposed objection CLAIM-221's residue is unanswered (whether standing entering through the content of the speaker's intention, as in Strawson's orders, is a relation in its sense), and CLAIM-224's (whether a target culture's norms define the same roles) is open. |
| SYNTHESIS-077 | promote |  |
| CLAIM-171 | leave | Its status_note (2026-11-06): the counter faces an answer it has not met, Grice's analysis (THEORY-444, read in full) on which an utterer's meaning is fixed by intention and only identified through a reading, and the reception-side readings it needs (QUESTION-073) are unread. |
| CASE-222 | promote |  |
| SYNTHESIS-025 | promote |  |
| CLAIM-620 | conditional | Promote if premises promoted: rests on CLAIM-336 (conditional on CLAIM-286). Nothing else against. |
| CLAIM-336 | conditional | Promote if premises promoted: rests on CLAIM-286 (Proposed; its one argument ARG-036 is undercut by Active CLAIM-467). Its note of 2026-11-22 answers the "no joint prediction derived" hold within a simulation (CASE-324, CLAIM-888); the test on an interpreter's observations needs a LEAD. |
| SYNTHESIS-052 | leave | Dated 2026-11-15; Active CASE-410 and CLAIM-1026 on QUESTION-119 integrated nowhere, with Proposed CLAIM-1022, CLAIM-1052, CLAIM-1965. |
| CLAIM-493 | conditional | Promote if premises promoted: grounds on THEORY-1114 (Proposed, not in this shard; its frame-varying primary studies are Unavailable). The fanbase test its status_note waits on needs a LEAD. |
| CLAIM-425 | leave | Rests on CLAIM-415 (left), and Proposed counter CLAIM-426 (judgements about the future) is unanswered. |
| CLAIM-1339 | leave | Its note of 2026-11-25: Active CLAIM-1305 shows its test, withdrawing circulation "once the realization has formed", reads provenance only after the bistable threshold is crossed (also CLAIM-953), so the statement's test is mistimed; no relation or revision settles it. |
| SYNTHESIS-074 | leave | Active CLAIM-923 (on CLAIM-549) and CLAIM-1627 (on CLAIM-538), filed since 2026-11-20, integrated nowhere. |
| SYNTHESIS-108 | leave | Active CLAIM-1083 (on QUESTION-218), filed since 2026-11-20, integrated nowhere; Proposed CASE-354 and CLAIM-932 on QUESTION-491 too. |
| TERM-148 | leave | The restorative reading of "shared perspective", filed as a rival to TERM-149 (the evidential reading); the owner has not chosen. |
| CLAIM-332 | leave | Its ground's meaning is filed as two alternatives for the owner, CLAIM-1022 (reading A, corroborates weakly) and CLAIM-1052 (reading B, objects), unchosen (note of 2026-11-23); the defeater is neither met nor discharged by one case. |
| CLAIM-1022 | leave | Reading A of the Juggernaut testimony, the assistant's lean, filed as an alternative to CLAIM-1052; the owner has not chosen. |
| CLAIM-1052 | leave | Reading B, the alternative to CLAIM-1022; the owner has not chosen. |
| CLAIM-1195 | leave | Its note of 2026-11-25 (rerun): one figure does not reproduce, the random-funding run said to end at 1.61 (reruns end 1.74 to 1.84, mean 1.80); it should be restated with its process and seed or dropped. The rest reproduces, and its premises are now Active. |
| CLAIM-1322 | leave | Active CLAIM-1320 (the owner's) objects: "their justified claims gain no authority" is true of every representative institution if authority means direct authority; its note of 2026-11-24 narrows it to effective weight (TERM-170), and the statement is not yet revised (also SYNTHESIS-125's note of 2026-11-25). |
| CASE-164 | leave | Its status_note (2026-11-24): its figures have not been re-read from dmarx/PerspectiveLab (@7e2edc2, @9f82bfd), as its siblings CASE-161 and CASE-162 were; it goes Active when they agree (a check, not an objection). |
| CLAIM-606 | conditional | Promote if premises promoted: grounds THEORY-1548 and THEORY-1507 (Proposed, not in this shard; THEORY-1507's source only Skimmed, NOTE-1694), and THEORY-1500, THEORY-1501, THEORY-1506, THEORY-1509 by its status_note. Nothing on the record objects. |
| CLAIM-1178 | leave | One of two alternative readings of the same result (its body: "the other is CLAIM-1113"); Proposed CLAIM-1113 objects and the owner has not chosen. |
| CLAIM-1113 | leave | The alternative reading to CLAIM-1178; the owner has not chosen. |
| CASE-388 | promote | A proposed study; its note of 2026-11-23 lists what its design leaves open (where independent promise ratings come from, and more), which a run must supply, not an objection. |
| SYNTHESIS-017 | leave | Its note of 2026-12-02 says its framing of feed and record as two kinds of memory is out of date since DISTINCTION-007 v2 (the owner, 2026-11-29: a cache is a view on a record); Active CASE-448, CLAIM-1594, CLAIM-1596 unintegrated. |
| CLAIM-1120 | promote | Its status_note (2026-11-23) leaves to the owner which of it and CLAIM-997 answers LEAD-181's test, and finds the two consistent as measurements; its ground CASE-396 is Active and reproduces, so nothing tells against holding it. |
| CLAIM-752 | promote | Counter to CLAIM-729, unanswered: no case separating the duty to comply from the duty to support is on the record. |
| SYNTHESIS-102 | leave | Its note of 2026-11-25 says "every component is Proposed" is out of date; Active DISTINCTION-012, DISTINCTION-014, CLAIM-1949, CLAIM-1663 (on CLAIM-738) and CASE-336 (on its questions) integrated nowhere. |
| CLAIM-1062 | promote | Counter to CLAIM-750, unanswered. What its status_note waits on, what Google's repeated-incident and cross-functional reviews produce, needs a LEAD. |
| SYNTHESIS-106 | leave | Its notes of 2026-11-24 and 2026-12-02 say it predates CASE-326, CLAIM-891, CLAIM-892, CLAIM-1319 and ARG-246 and gives Active CLAIM-760 and CLAIM-761 as Proposed; a revision is due. |
| CLAIM-1248 | leave | Its note of 2026-11-25 (re-derivation): step 4 does not follow; perturbing the local coupling is a second maintenance-provenance test that parts the two, so "the one maintenance-provenance test among them" is wrong as stated and should be narrowed to provenance with respect to the supervisor. |
| SYNTHESIS-036 | leave | Its note of 2026-11-25 says CLAIM-889 and CLAIM-890 are not integrated; Active CLAIM-1652 (on CLAIM-057, CLAIM-086) also unmapped. |
| CLAIM-1301 | promote | Counter to CLAIM-1315, unanswered. |
| CLAIM-1313 | promote | Counter to CLAIM-1295, unanswered. |
| CLAIM-1266 | promote | Counter to CLAIM-1294, unanswered. |
| CLAIM-1274 | leave | Its defeated_if's first clause (the deficiencies named are not held by the theories as their defenders state them) is what the unanswered counters CLAIM-1301, CLAIM-1313 and CLAIM-1266 argue for originalism, unitarism and conservatism; until the critiques are revised, "precisely" is not carried. |
| CLAIM-1250 | promote | The counters CLAIM-1301, CLAIM-1313 and CLAIM-1266 each leave an internal shortfall standing (amendment cost, correctives inside the executive, who bears the cost of waiting), which is what this claim's "can" needs. |
| CLAIM-1209 | promote |  |
| CLAIM-1309 | promote |  |
| CLAIM-877 | leave | Reading (b) of who bears CLAIM-624's duty, the alternative to CLAIM-876 (CLAIM-624's note of 2026-11-22); the owner has not chosen. |
| SYNTHESIS-050 | leave | Dated 2026-11-15; 45 newer entries on its components integrated nowhere, Active among them (CASE-401, CASE-357, CASE-415, CASE-313, CASE-332, CASE-363); its note of 2026-12-07 leaves CLAIM-1942, CLAIM-1943 and TERM-260 unintegrated. |
| ARG-241 | promote | Its critical questions are answered in its body: the case is computed, and it carries "can include" for arbitration rules, and for contracts only as far as such a rule meets CLAIM-1239's conditions, which is what the conclusion claims. Ground CASE-427 Proposed (in this shard, promote). |
| CLAIM-044 | leave | Its status_note (2026-10-30): the same case fails the statement under each reading of "admits none" (Wang et al.'s tap/box model is contextual with two global assignments; read over distributions, an ambiguous phrase admits none), and its defeated_if cannot be met (Fine's theorem); it waits on the owner's restatement. A factual error as stated. |
| CLAIM-1276 | promote | Counter to CLAIM-1329 that qualifies rather than refutes it (its own text); unanswered. |
| SYNTHESIS-107 | leave | Active CASE-450, CLAIM-891, CLAIM-1617 and CLAIM-1637 on its components (CLAIM-760, CLAIM-761) integrated nowhere. |
| CLAIM-1282 | leave | Its status_note (2026-11-24): a universal ("only through a further protected channel") resting on one model; whether a system can find its anchor's error from inside by another route, such as disagreement among several independent anchors, is unexamined. Its premise CLAIM-1185 is Active. |
| CLAIM-1143 | leave | Its status_note (2026-11-23): the rank result reproduces, but its clause that a standard fixed by definition "is how measurement ends" the regress rests on no reading the record holds; a read source on SI defined constants and traceability, or dropping the clause, would free it. |
| THEORY-055 | leave | Its status_note (2026-11-29): Kuppens et al. (LIT-1872, read in full) weigh against emotions differing by mode of action readiness, and its rival THEORY-057, also cited in the record, is unsettled; Frijda's own books are unread. |
| CLAIM-174 | conditional | Promote if premises promoted: rests on CLAIM-157 (left here); its status_note says that with CLAIM-194 and CLAIM-393 written into its defeated_if nothing else holds it back. |
| CLAIM-553 | conditional | Promote if premises promoted: grounds on THEORY-120 (Proposed, not in this shard; its later texts are Unavailable and the dispute over resigned acceptance unresolved). Nothing else against. |
| CLAIM-500 | promote | Its wait is over: the discriminating experiment was run as CASE-317 (note of 2026-11-22), changing only the conferral rule took violations from 0.95 of steps to 0.05. |
| SYNTHESIS-022 | promote |  |
| TERM-076 | leave | Its status_note (2026-11-30): CLAIM-441's flow case (whose fourth exit would change the nonvacuity condition) and CLAIM-468's objection to the intensity clause are unanswered. |
| SYNTHESIS-021 | leave | Line account; coverage defeater met: Active organizational-affect entries integrated by no part (TERM-208, filed after its version of 2026-11-28; CASE-330, CLAIM-899). |
| CLAIM-614 | promote | Its objector CLAIM-1184 is answered by ARG-228, now Active with its premise CLAIM-723 and ground THEORY-1972. |
| THEORY-457 | leave | Read (NOTE-407), but contested by its rival THEORY-468, which the manuscript also uses; its promote_when's model and experiments are absent. The owner may rule the rivalry. |
| THEORY-072 | promote | Read (NOTE-444, NOTE-468, NOTE-1443) and corroborated by the stand-ins read on 2026-11-22. Its rival THEORY-2479 is an expected reading of a Deferred work (LIT-3546), not a reading the record uses (note of 2026-12-05). Needs a LEAD: read Cusimano and Sterner and apply LIT-582's definitions to a flame. |
| CLAIM-157 | leave | Its status_note (2026-11-23): the necessity half of its defeated_if is unanswered and now pressed (CLAIM-904: closed modes that compensate and that member groupings miss; CLAIM-869: a Life block that compensates and fails), and Active CLAIM-194 objects that the test cannot tell made from imposed boundaries. |
| THEORY-054 | leave | Its note of 2026-11-22: Howard, Gagné and Bureau (NOTE-2313, read) undercut the "by integration" half as measured (integrated regulation correlates .913 with identified and is "practically indistinguishable"); its rival THEORY-120 is used beside it (CLAIM-553). |
| CLAIM-871 | leave | role: supposed; one of two alternative readings with CLAIM-870. |
| CLAIM-870 | leave | role: supposed; one of two alternative readings with CLAIM-871. |
| CASE-173 | promote | Its notes of 2026-10-27 correct what it took from abstracts (the mutual obligacy is cited, not shown; the drift attribution rests on unread LIT-1573), but its statement stands on the read genome paper (LIT-1596). |
| CASE-171 | leave | Its note of 2026-11-22: none of the three works it rests on (LIT-1565, LIT-1569, LIT-1572) could be reached, so every fact it takes from them is unverified; and the note of 2026-10-27 (batch 2) places the imported host protein in Moranella, not Tremblaya. |
| CASE-177 | promote | Its notes correct the body (the six-fold rise is one species; circles not shown to be cells) without contradicting its statement ("up to six times"); LIT-1586 and LIT-1602 now read hold "repeated" and "fragmentation". |
| CLAIM-137 | conditional | Promote if premises promoted: rests on CLAIM-151 (left here). Active objections CLAIM-249 and CLAIM-132 are replied to in its note of 2026-10-10 (an anchored group acting on the situation) and written into its defeated_if. |
| SYNTHESIS-040 | leave | Dated 2026-11-18; Active CLAIM-1439 (on CLAIM-581) and CLAIM-1619 (on CLAIM-557) integrated nowhere. |
| SYNTHESIS-095 | leave | Line account; coverage defeater met: 18 Active dependence-and-domination entries newer than its last version integrated by no account (CASE-450, CASE-443, CASE-449, TERM-215, ARG-283, CLAIM-1629, CLAIM-1658). |
| ARG-109 | conditional | Promote if premises promoted: its critical questions are answered and its grounds bound CLAIM-682 as narrowed at version 2; ground THEORY-1849 is Proposed (not in this shard; a stand-in confirmed against the book read in full, its note of 2026-11-13). |
| SYNTHESIS-105 | promote |  |
| THEORY-1353 | leave | Read (NOTE-1540), but contested by its rivals THEORY-213 and THEORY-293, both Active readings the record uses; its promote_when asks for an independent replication of the three fingerprints. |
| CLAIM-627 | leave | Its status_note (2026-11-18): the step from jurisdiction over relevant contexts to authority over the cover is asserted, not argued; the rival its defeated_if names is what ARG-057's rejection left standing; the restatement objection (CLAIM-143 with CLAIM-197) is not answered. |
| CLAIM-059 | leave | Active CLAIM-208 (the criterion cannot fail) still stands against it: its status_note (2026-11-20) says no metric is fixed in advance and no condition is assigned to a regime, so its defeat test has nothing to test (LEAD-174). |
| CLAIM-653 | leave | ARG-089 (its note of 2026-11-12) weighs the readings: the structural half is not shown, and the one study able to test it (Amano and Simonov) qualifies it, the heaviest spenders not setting what everyone is offered; Adler qualifies the mechanism. |
| ARG-121 | leave | Critical question 2 is open in its body: for arm C, that the archived rule saves the second episode work is implied, not computed in CASE-116; a version with a stated cost of forming the rule is needed (as CLAIM-755's status_note). |
| CLAIM-726 | conditional | Promote if premises promoted: it uses TERM-127 and TERM-124 (both left here), and TERM-127's status_note names it among the uses that do not say which sense of responsibility they mean. Its notes of 2026-11-17 correct its body's Keller attribution only. |
| TERM-118 | leave | Its status_note (2026-11-20): its own condition, that each use says which bearer and sense, is unmet by ARG-069 (the forking disposition's bearer open) and ARG-059 (calls CLAIM-619 a fink, against the term's finking row). |
| CLAIM-527 | conditional | Promote if premises promoted: rests on CLAIM-440 and uses TERM-076 (both left here). Nothing else against. |
| ARG-225 | leave | Its critical questions are open in its body: a rival (the prudence objection CLAIM-431) predicts the same observation, and the comparison arms are not the claim's arms (neither is coded as redesigned). |
| CLAIM-1262 | leave | Its status_note (2026-11-29): its only ground, the SRE workbook's Alerting on SLOs (LIT-3216), is Deferred and no NOTE reads it, so how burn-rate alerting ranks discrepancies rests on no reading (needs a LEAD: read LIT-3216). |
| CLAIM-439 | conditional | Promote if premises promoted: rests on CLAIM-440 (left here). Nothing else against. |
| CLAIM-707 | conditional | Promote if premises promoted: its status_note (2026-11-23) names CLAIM-708 and TERM-127 (both left here) and THEORY-1928 (Elish, read in full, Proposed; not in this shard) as the only holds. |
| CASE-257 | promote |  |
| SYNTHESIS-023 | promote |  |
| THEORY-1534 | promote | Read (NOTE-1485, NOTE-1483), uncontested and relied on; its promote_when asks for Simondon's own text, which is a guide (needs a LEAD: read LIT-1648 or the thesis). |
| CLAIM-610 | leave | role: supposed; and its status_note (2026-11-20) says its own "Admission" section states the case its defeat condition names, so the defeater reads as met until it says why the firm case is not one. |
| CLAIM-956 | leave | One of two alternative readings of CASE-365's loop filed for the owner to choose (its body); the other is CLAIM-958. The assistant's lean is not a choice. |
| CLAIM-958 | leave | The alternative reading to CLAIM-956; the owner has not chosen. |

## 2. Counts

- **promote: 42** (23 CLAIM, 9 SYNTHESIS, 6 CASE, 2 THEORY, 1 TERM, 1 ARG)
- **leave: 106** (56 CLAIM, 32 SYNTHESIS, 7 THEORY, 5 TERM, 3 CASE, 3 ARG)
- **conditional: 17** (16 CLAIM, 1 ARG), each "promote if premises promoted"
- Total 165, the shard's rows. Against the script's pre-sort: of its 74
  `promote`, 25 promote, 45 leave, 4 conditional; of its 79 `look`, 17
  promote, 58 leave, 4 conditional; of its 12 `blocked`, 9 conditional,
  3 leave (CLAIM-437, CLAIM-442, CLAIM-876, each with a reason beyond its
  premise).

Conditionals and what they wait on, inside this shard: CLAIM-670 and
CLAIM-1331 on CLAIM-603; CLAIM-439 and CLAIM-527 on
CLAIM-440; CLAIM-174 on CLAIM-157; CLAIM-137 on CLAIM-151; CLAIM-707 on
CLAIM-708 and TERM-127; CLAIM-726 on TERM-127 and TERM-124; CLAIM-620 on
CLAIM-336. Outside it: CLAIM-890 on THEORY-076; CLAIM-162 and CLAIM-441 on
CLAIM-169; CLAIM-336 on CLAIM-286; CLAIM-493 on THEORY-1114; CLAIM-553 on
THEORY-120; CLAIM-606 on THEORY-1548, THEORY-1507 and four more readings;
ARG-109 on THEORY-1849.

Promotes that name a Proposed premise reviewed in this shard (resolve across
shards on `rests_on` and `grounds`): CLAIM-747 (CLAIM-670), CLAIM-1270 and
ARG-241 (CASE-427), CLAIM-1280 (CLAIM-1329), CLAIM-624 (CLAIM-614).

## 3. What the record should fix

Proposals; nothing was changed.

**Stale or wrong on the record**

1. CLAIM-1184's status_note (2026-11-23) says the argument that answers it,
   ARG-228, is Proposed on Proposed premises. ARG-228, CLAIM-723 and
   THEORY-1972 are all Active now, so the objection to CLAIM-614 and
   CLAIM-1155 is answered by a held argument; whether CLAIM-1184 goes
   Rejected is the owner's call, and its status_note should say so.
2. CLAIM-430's summary and body say "perspectival invitation" was "coined in
   A3"; its note of 2026-11-25 shows the phrase is the owner's (U2). The
   manuscript's Article 7 repeats the error.
3. CLAIM-1195 states a figure (random funding ending at 1.61) that its rerun
   of 2026-11-25 could not reproduce; restate it with its process and seed,
   or drop it.
4. CLAIM-1248's step 4 does not follow (its note of 2026-11-25); narrow "the
   one maintenance-provenance test" to provenance with respect to the
   supervisor.
5. CLAIM-1322's statement still reads "their justified claims gain no
   authority"; Active CLAIM-1320 (the owner's) narrows it to effective weight
   (TERM-170), and SYNTHESIS-125's gloss of it is also out of date.
6. CLAIM-1024 owes Active CLAIM-1185 a concession (ADR-059), the owner's to
   write (notes of 2026-11-24 and 2026-11-25); A53's wording is a candidate.
7. TERM-124 is held back only by CLAIM-730's title ("the rule dominates
   them"); a revision of CLAIM-730 naming the holder (whoever controls the
   slow level's revision) would clear the term. CLAIM-730 is `supposed`.
8. TERM-076 and CLAIM-441 hold each other: CLAIM-441 uses TERM-076, and
   TERM-076's status_note keeps it Proposed on CLAIM-441's flow case.
9. CLAIM-1339 is in tension with Active CLAIM-1305 (when a withdrawal reads
   provenance) with no relation written (its note of 2026-11-25).
10. CLAIM-314's title says without condition that each filing raises the
    cost of later reuse; its body limits it (status_note of 2026-11-18).
    CLAIM-603's title should be narrowed to the organizational case it
    concedes (status_note). CLAIM-024's "every mechanism" is answered on the
    control and executive fronts (CLAIM-159, CLAIM-889) and could be
    narrowed to the institutional front (CLAIM-890).
11. CLAIM-044 waits on the owner's restatement (ambiguity as a mixture of
    several global assignments, contextuality as a mixture of none); as
    stated it is false on either reading.
12. CLAIM-1274's relation to the counters CLAIM-1301, CLAIM-1313 and
    CLAIM-1266 is unwritten: they meet its defeated_if's first clause but
    object only to CLAIM-1315, CLAIM-1295 and CLAIM-1294.
13. THEORY-1483's statement asserts a "stable high-aid, low-capacity
    equilibrium" that the reconstruction could not reproduce; the paper's
    sense of "locally stable" is unread.
14. CASE-163 and CASE-164 go Active once their figures are re-read from
    dmarx/PerspectiveLab (attach that repository).

**Syntheses: a synthesis review is due.** Of 41 accounts here, 32 have
drifted, mostly by growth since mid-November:

15. The line accounts SYNTHESIS-031 (readiness), -038
    (organizational-normativity), -043 (realizability), -049
    (distributed-agency), -095 (dependence-and-domination), -021
    (organizational-affect), -032 (transient-support) and -100 (rightful-power)
    all meet their coverage defeater: Active entries of the line integrated by
    no account (27 newer than its version for distributed-agency, 37 for
    organizational-normativity, 18 for dependence-and-domination).
16. Notes already on the record ask for revisions that have not been made:
    CLAIM-1064 into SYNTHESIS-094 and -038 (2026-12-02); CASE-326,
    CLAIM-891, CLAIM-892, CLAIM-1319, ARG-246 into SYNTHESIS-106, which also
    gives Active CLAIM-760 and CLAIM-761 as Proposed; CLAIM-889 and CLAIM-890
    into SYNTHESIS-036; CLAIM-921 and CLAIM-1288 beside SYNTHESIS-124;
    SYNTHESIS-102's "every component is Proposed"; SYNTHESIS-017's framing of
    feed and record after DISTINCTION-007 v2; SYNTHESIS-125's count of Part
    II's joins (17, not 19) and its two parts predating the rulings of
    2026-11-24; SYNTHESIS-020's "What it does not say" after CASE-330.
17. The promoted syntheses have Proposed entries in reach that a next
    revision should consider: SYNTHESIS-104 (CLAIM-1696), -096 (CLAIM-1100,
    CLAIM-1109), -025 (CASE-394, CASE-403, CASE-409, CLAIM-1059, CLAIM-1092),
    -105 (DISTINCTION-002, CLAIM-1707, CLAIM-1741, CLAIM-1457, CLAIM-1428,
    CLAIM-1372), -022 (CASE-376, CLAIM-1418, QUESTION-559), -077
    (CASE-379), -023 (CLAIM-742; Brown's relational-epistemic dimension, its
    note of 2026-11-12). SYNTHESIS-122 and -087 had none.

**Choices waiting on the owner** (each left here as an alternative)

18. CLAIM-911, CLAIM-912, CLAIM-913: readings (b), (c), (a) of CASE-336's
    variants.
19. CLAIM-876 against CLAIM-877: who bears CLAIM-624's duty.
20. TERM-148 against TERM-149: shared perspective, restorative or evidential.
21. CLAIM-1022 against CLAIM-1052: the Juggernaut testimony (CLAIM-332 waits
    on it).
22. CLAIM-1178 against CLAIM-1113: the board-change result.
23. CLAIM-956 against CLAIM-958: closure or autocatalysis in CASE-365.
24. CLAIM-728's clause 3, alternatives A and B (its note of 2026-11-22);
    CLAIM-711's sense of friction (TERM-125); CLAIM-1120 against CLAIM-997 for
    LEAD-181 (consistent, so CLAIM-1120 is promoted here).

**Tests to move into LEADs** (promoted, or held only on a wait)

25. CLAIM-608: one of A27 §10's three tests. CLAIM-1062: what Google's
    repeated-incident and cross-functional reviews produce. CLAIM-750:
    CASE-293's coded corpus. THEORY-072: read Cusimano and Sterner
    (LIT-3546) and apply LIT-582's definitions to a flame. THEORY-1534: read
    Simondon's own text (LIT-1648). CLAIM-1262: read LIT-3216. CLAIM-162:
    a choice probe within a flow episode. CLAIM-327: the intervention on
    members' access its defeated_if names. CLAIM-415: a reading or test of
    resistance making a judgement consequential. CLAIM-430: a within-study
    comparison of taking part with information of equal content. CLAIM-336:
    the joint-prediction test on an interpreter's observations. CLAIM-465: a
    case with no release condition. CLAIM-493: the fanbase test. CASE-171:
    its three sources (LIT-1565, LIT-1569, LIT-1572), unreached by LEAD-138.
    ARG-121 and CLAIM-755: a version of CASE-116's arm C with a stated cost
    of forming the rule. Each should be checked against the Open leads
    before filing; I did not search the leads for existing ones.

## For the retro

- **Went right: checking premises against the tree, not the script.** The
  script's `premises_proposed` and its `against_*` statuses were stale in
  places (ARG-228, CLAIM-039, CLAIM-271 and CLAIM-1148 had gone Active), and
  one verdict (CLAIM-614 promote, CLAIM-1184 answered) turns on it.
- **Went right: a scripted drift check for syntheses.** Reading 41 accounts
  of up to 76 KB each by eye was not feasible; computing, per account, the
  Active entries filed since its last version that touch its components and
  that no account integrates gave a concrete, citable reason for each leave.
  It is a proxy: it can miss scope drift that runs through no relation, and it
  cannot tell a part's scope from a neighbour's beyond integration anywhere.
- **Went wrong, or uncertain: the synthesis rule may be too strict to be
  useful.** On the brief's test ("leave if components ... added since") almost
  every account in a growing line fails, so 32 of 41 are left. If the owner
  wants Current to mean "maps its scope as of its version", the test needs a
  date; as written it means "maps its scope now", which a synthesis review,
  not a promotion review, restores.
- **Theory held and found wrong: that `role: counter` entries would mostly
  promote.** Most counters here were left, not for their role but because
  their own status_notes record an answer they have not met (CLAIM-431,
  CLAIM-171, CLAIM-468) or because they are one side of an alternative pair.
  The brief's v3 rule held up; the pattern is that an unanswered counter is
  rarer than the script's sort suggests.
- **Uncertain: alternatives.** The brief has no rule for readings filed as
  alternatives for the owner. I left every one; another reader might promote
  the assistant's stated lean. The brief could say which.
- **Uncertain: status_notes that only name an owner's choice about a lead.**
  CLAIM-1120's status_note leaves to the owner which of two consistent
  results answers LEAD-181; I promoted it, reading that choice as not a doubt
  about the claim. The brief's "a status_note giving a reason it stays
  Proposed" could be read either way.
