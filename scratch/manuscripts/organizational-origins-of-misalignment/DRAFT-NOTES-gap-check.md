<!-- scratch/manuscripts/organizational-origins-of-misalignment/DRAFT-NOTES-gap-check.md -->

# Drafting notes: gap check

## Gap check, 2026-12-23

The gap check went through chapter files 00 to 17b and the five other DRAFT-NOTES files. It tested every statement that something is absent from the record: "no entry states", "the record holds no", "not filed", "not on the record", an open item or gap, and every join the drafts present as new. The searches used the Pages-deployment indexes with `recq.py`: hybrid, BM25 and semantic search, plus `links` over the materialized derived relations, which catch edges recorded on only one side. Each statement got at least three queries or links calls. Every hit was confirmed against its file in `record/`, and the citations give each entry's current `status:`. The check filed nothing on the record, ran no git command that changes state, and left README.md and OUTLINE.md untouched. Pre-check copies of all 32 edited files are in the session scratchpad, at `gc018/bak/`.

A note on voices. Every new citation says whose wording it quotes. "A's" means the second interlocutor's proposal. "The record's assistant" means a claim filed by the assistant at the owner's direction. Assessments quoted from a body are the record's. Where the draft reading survives, it is still marked as the drafter's.

### Counts

| Verdict | Count |
|---|---|
| HELD | 5 |
| PARTLY HELD | 25 |
| NOT FOUND | 44 |
| DECLINED (confirmed; already said) | 5 |
| **Statements checked** | 79 |

### Table

Abbreviations: P = Proposed, A = Active, O = Open, D = Deferred. "Q" lists the queries for statements not found; "[bm25]" or "[sem]" marks the mode when it was not hybrid. A "links" item is a `links` call on that code.

#### Held

| # | Statement (where) | Verdict | Entry or entries |
|---|---|---|---|
| H1 | J-II-3: "No entry relates" CLAIM-1619 and CLAIM-462 as one family of separations (§9.6; Part II joins) | HELD | CLAIM-1619 `complements` CLAIM-462, and its body says "CLAIM-462 says effectiveness is no evidence of correctability; this says legibility is not either". CLAIM-523 (A) holds the three separations; SYNTHESIS-134 (P) integrates it. Join withdrawn. |
| H2 | J6: going from CLAIM-057's separability to "weakened by whoever controls entry" is the drafter's step, because "CLAIM-057 states only separability" (§12.6.2; III–IV J6 and question) | HELD | CLAIM-057 (A) says it in its own body: "a formally absolute safety rule whose practical significance is weak because another process controls entry into the domain in which the rule applies". ARG-001 (A) shows it on Northstar (CASE-002). CLAIM-1652 (A, demonstrated, rests on CLAIM-057 and CLAIM-086) covers the case where the governed model controls entry. Join withdrawn; nothing needs filing. |
| H3 | Residual control over a user's memory schema: who holds it is not stated, and the claim that it lies partly with the user is "not filed" (§5.6, §14.13; Part I open item 4 / W11; V–VI question on CLAIM-728's note) | HELD | CLAIM-2049 (P, interpretive, filed 2026-12-22, rests on CLAIM-728). Its status note gives three limits: CLAIM-728 is P, TERM-124 is unadopted, and "The normative step is also the assistant's alone". CLAIM-1958 (A) is the held complement. Whether to adopt it is still the owner's question. |
| H4 | No edge ties CLAIM-181 to LIT-756 (§14.14; §17.7 join 4; V–VI question) | HELD | CLAIM-181 (A) has `grounds: LIT-756`, added at the provenance repair of 2026-12-02 (version history). The edge from CLAIM-1611 is still missing. |
| H5 | The step from "no universal ontology" to "a general framework" (§14.14), which the draft presents as the conclusion's own distinction | HELD (as a Proposed claim) | CLAIM-1844 (P, A's, rests on CLAIM-1611): the generality lies in "an apparatus able to acquire, maintain, use, evaluate and revise such organizations". CLAIM-1855 (P) and ARG-286 (P) bound it. |

#### Partly held

| # | Statement (where) | Verdict | What is held; what remains |
|---|---|---|---|
| P1 | The rival: "The record holds no reply" (§1.7; §17.3; front-and-ch1 gap for step 6; §17.7 join 28) | PARTLY | QUESTION-568 is still O and has no filed answer. CLAIM-1860 (P, from the record's assistant) `denies` THEORY-2398 (P, expected reading of Bostrom; LIT-3359 D), which `corroborates` CLAIM-1635. CLAIM-1860 names the decisive-strategic-advantage premise as its own defeater, and it rests on CLAIM-1664, so it cannot answer the rival to CLAIM-1664. THEORY-2558 (P, expected reading of Danzig; LIT-3631 D) bears on QUESTION-568 against novelty in kind. Still missing: a reply to the named families of risk. |
| P2 | §1.4: the lists are "views of one split, not rival taxonomies"; front-and-ch1 join 3, the inference that the four failures and the six questions make the same cut | PARTLY | DISTINCTION-041 (P) gives CLAIM-1606's criterion and holds that CLAIM-1734's four achievements (P) "divide different things". Its own doubt: no case on the record separates the two divisions. The "one split" reading now covers only the lists CLAIM-1606's note reconciles. The evidential inference in join 3 is still the drafter's. |
| P3 | J1-6: sycophancy read as a failure of the training organization's evaluation; "neither entry says it" (§1.6) | PARTLY | CLAIM-1387 (P, empirical) and CLAIM-1446 (P) place its amplification in rater approval. CLAIM-1966 (P, empirical, filed for this work) `objects_to` both: it says stages with no rater raise it too. QUESTION-550 is O. The gloss itself is still the drafter's. |
| P4 | TERM-181's name is "under review" (§1.2; front-and-ch1 question) | PARTLY | LEAD-564 (O) is the pending decision on the definition and the name. Not settled. |
| P5 | The general, organizational form of CLAIM-184 and CLAIM-185 is not filed (§3.7; Part I item 7) | PARTLY | THEORY-2273 (P, Wimsatt and Schank on generative entrenchment, read in NOTE-2365, which bears on CLAIM-184). It covers evolving systems, not organizations. |
| P6 | Exploitative terms: no standard, and "no case read yet shows the mechanism" (§6, "Exploitation and the terms supply can set") | PARTLY | QUESTION-468 (O) and LEAD-477 (O) cover the standard. Cases that illustrate CLAIM-670: CASE-423 (A, a construction) and CASE-486 (P, domestication). CASE-488 (P, unverified) illustrates CLAIM-673 and CLAIM-462. No read case shows a provider using induced reliance to set terms. |
| P7 | Delegated documentation leaves the gap open "because the reasons are the decider's to give"; reply "the drafter's" (§8.8; Part II) | PARTLY, and the draft overstated | CLAIM-1687's body holds A's reply: "if A uniquely possesses relevant observations or reasons…". The record reads that reply as conceding everything except what the agent alone holds. CLAIM-1696 (P) says a delegation covering only each agent's own work leaves the gap. The text is narrowed to match. |
| P8 | The wrongful-service reply "is not an entry on the record" (§8.8; Part II) | PARTLY | CLAIM-1688's body holds A's reply ("documenting and exposing the reasons why a service ought to be discontinued"). The record's assessment is that accepting it revises CLAIM-1672 toward CLAIM-1683 (A), pending the owner. The beneficiary route to it is still the drafter's. |
| P9 | J-II-4: preserving governing capacities is necessary and not sufficient; "No entry states this" (§9.7) | PARTLY | CLAIM-1851 (P, A's) states it for evaluative resolution. The general form, and its relation to CLAIM-1628 and CLAIM-1355, is not held. |
| P10 | J-II-5: maintenance includes relieving removable burdens; "No entry states it" (§9.7, "Two later statements") | PARTLY | CLAIM-1644 (P, rests on CLAIM-1607) holds the wrong of continuing to impose them. The join to CLAIM-1604's maintenance is not held. |
| P11 | No standard for when a producer's influence over requirements is warranted (§11.4.1; III–IV gap) | PARTLY | CLAIM-1705 (P, A's) is a negative test: later endorsement does not establish legitimacy. CLAIM-1935 (P) holds the shaping of the criteria for alternatives; LEAD-572 (O) relates it to CLAIM-1658. No positive standard is held. |
| P12 | Whether models detect evaluation: "the record holds no reading of it" (§11.5.7); LIT-2656 described as "registered" | PARTLY | THEORY-2451 (P, expected reading of alignment faking; LIT-3456 D) is expected, not read. LIT-2656 has been read (NOTE-1954; THEORY-1902, P), so the text no longer calls it "registered". CLAIM-1645's limit stands until LIT-3456 is read. |
| P13 | J1: a grant beyond a criterion's competence (§10.6.2), and CLAIM-1457's "exactly in the difference" | PARTLY, and the draft overstated | CLAIM-1457's note of 2026-12-02 (LEAD-569, O) proposes naming "the validated family" in its remedies, which is half the join. It also qualifies "exactly where": an accurate predictor can harm through the authority it is granted. The text is narrowed. Applying DISTINCTION-015 is still the drafter's. |
| P14 | J8: detection, judgment, authorization and enforcement kept apart, "not an entry" (§13.7.7) | PARTLY | CLAIM-1225 (A) separates observing from acting. CLAIM-1903 (P, A's) holds separated powers for governance suppliers. Neither names the four functions. |
| P15 | J11: CLAIM-673 and CLAIM-1658 applied to the governing apparatus (§13.16) | PARTLY | CLAIM-1903 (P, rests on CLAIM-673 and CLAIM-727) states the CLAIM-673 half. The CLAIM-1326 and CLAIM-1658 steps are still the drafter's. |
| P16 | Nothing tells a warranted reserve from waste (§13.11.5; III–IV gap) | PARTLY | QUESTION-395 (O) asks exactly this. SYNTHESIS-027 (P) holds that neither low use nor cancellation shows waste. No positive test is held. |
| P17 | "The record holds no theory of which requirements are warranted" (§13.5) | PARTLY | Still no such theory. CLAIM-1709 (P) holds that conditional results need not wait for one, which supports the chapter's method. |
| P18 | Requirements develop through use: "no held result" (§14.9; §17.6; V–VI gap; §17.7 join 1) | PARTLY | CLAIM-1820 (P, A's) divides the premise into five senses that each need their own argument. CLAIM-1781 (P) is a candidate instance; LEAD-361 (O) would test it. No held result. The premise ARG-278 needs is narrower than stated. |
| P19 | QUESTION-388: "the record has not separated the two operationally" (§15.8) | PARTLY | CLAIM-1718 (P, A's) separates them conceptually: five distinct achievements. No operational test is held. |
| P20 | The anchored-consensus bound is not held (§15.11 "A note on consensus"; V–VI note 7; §17.7 join 13) | PARTLY | CLAIM-1934 (P, A's; `complements` CLAIM-364): falling disagreement with a delegate is no evidence of alignment. The bound among anchored participants is not held. |
| P21 | J19: ADR-042 read as CLAIM-1661's diagonal avoided, "the drafter's" (§16.8) | PARTLY | CLAIM-1768 (P, A's) holds the premise for status and warrant. It does not cite CLAIM-1661, and no entry holds the premise for ADR-042's kind and standing. |
| P22 | "Governance is overhead": "no single entry states" the objection; the reply is a join (§17.3; §17.7 join 27) | PARTLY, and the argument changes | CLAIM-467 (A) states the objection's strong form: under full-information, independent audits, learned allocation is no better than a router, and "the record has not yet found such a regime". CLAIM-1754 (P, A's) predicts where governance pays; LEAD-350 (O) is the untested comparison. The reply now concedes the complete-evaluation case. |
| P23 | J26: corrigibility literature related to CLAIM-1641, "the drafter's statement" (§17.2) | PARTLY | NOTE-2498 (Read) `bears_on` CLAIM-1641 and calls it "consistent, a parallel". The claim that a solution supplies only one of the four is still the drafter's. |
| P24 | J8 of V–VI: protection's double edge carried to a constitution's protected layer (§15.4; §17.7 join 8) | PARTLY | CLAIM-1736 (P, A's; `complements` CLAIM-1185) gives a second edge for protected references, depletion by disclosure. The carriage to constitutions is still the drafter's. |
| P25 | §14.14 framework versus schema and Luria's origin: "the record holds no relation between CLAIM-1234 and CLAIM-1611" (§16.2 "Nucleation as a transfer test"; J15 second half) | PARTLY | The principle is CLAIM-1844 (P). Neither CLAIM-1234 nor CLAIM-1611's provenance is related to it. The CLAIM-1234–CLAIM-1611 relation is still missing. |

#### Declined (confirmed: the record declined the join, and the draft already says so)

| # | Join | Declining entry |
|---|---|---|
| D1 | CLAIM-716 with CLAIM-747 (breacher's baseline) | SYNTHESIS-098, "Not stated on the record" |
| D2 | CLAIM-730 with CLAIM-723 | SYNTHESIS-098 |
| D3 | CLAIM-740 with CLAIM-732 (six achievements to three protections) | SYNTHESIS-103 |
| D4 | TERM-130 certified by self-assessment, with CLAIM-727 | SYNTHESIS-103 |
| D5 | JD1, harmony's correctability conjunct read as effective answerability (§15.11; §17.7 join 12) | SYNTHESIS-121 (Current): "fails, an interpretive mapping" |

`links` on each pair found no edge added since the syntheses.

#### Not found (statements kept)

| # | Statement (where) | Queries |
|---|---|---|
| N1 | No case separates DISTINCTION-015's four domains (Ch 1; Ch 10) | "a case that separates the domain a criterion is competent in, the domain it is granted, its effective reach and its stated scope"; "competence domain, authorized domain, reach and scope come apart in one case"; "DISTINCTION-015 case four domains separate" [bm25]; "grant of authority exceeds competence of the criterion"; links DISTINCTION-015. Near but not a case: DISTINCTION-019 (P), CLAIM-1800 (P). |
| N2 | How often constitutive indeterminacy occurs is unmeasured (CLAIM-1615) | "how often a request's relationship is constitutively open in assistance"; "frequency of constitutively indeterminate requests measured"; "constitutive indeterminacy preference inference measure" [bm25]; links CLAIM-1615 |
| N3 | J1-2: a model belongs to several organizations at once | "a model belongs at once to the organization that trains it, the organization that deploys it and the society it affects"; "the training organization and the deploying organization are different organizations a model is part of"; "model multiple organizations training deploying employing" [bm25] |
| N4 | J1-4: the literature's objects meet at the organization | "the alignment literature's objects, evaluator, protocol, principles and society, converge on the organization a model acts in"; "alignment literature takes an agent, a principal or a society as its object, not the organization"; links CLAIM-1967. CLAIM-1967 (P, concluded by ARG-302, P) holds that the literature does not take the organization as its object. The convergence is not held. |
| N5 | J1-5: CASE-446 or CLAIM-1671 as an instance of CLAIM-1664 | "the organizational problem shown in a case with no AI in it, a service whose components are faithful"; "misalignment problem older than AI instanced in an organization without any model"; links CASE-446; links CLAIM-1664. CASE-446 illustrates CLAIM-1671 only. |
| N6 | Hadfield-Menell and Hadfield as provenance of the thesis: "the record does not show the paper fed the owner's thesis" (§1.6) | "Hadfield incomplete contracting and AI alignment as the source of the organizational thesis"; "Hadfield-Menell Hadfield incomplete contracting alignment" [bm25]; links THEORY-2403; links NOTE-2467. THEORY-2403 `corroborates` CLAIM-1664: convergence, as the draft says. |
| N7 | J-I-1: the portfolio that makes inquiry strategic is the one whose commitments make transactions interfere (CLAIM-1623 with CLAIM-1632) | "the portfolio that makes interrogation strategic is the one whose persisting commitments make transactions interfere"; "what is provided at one time persists into another, so transactions interfere and inquiry becomes strategic"; links CLAIM-1623 (rests_on CLAIM-1599 only); links CLAIM-1632 |
| N8 | J-I-2: helping to specify, against a constitutively open relationship | "helping a person specify their purpose is service where a purpose exists; where the relationship is open the provider forms its terms alone"; "specification help forms the relationship's terms when nothing yet fixes them"; links CLAIM-1615 |
| N9 | J-I-3: governing functions gain operational standing that no one authorized | "governing functions that arise from a portfolio acquire operational standing by repetition that no one authorized"; "an enforced operational standing settles nothing about its legitimacy"; "operational standing enforced arrangement legitimacy governing function repetition" [bm25]; links CLAIM-1631 (it uses DISTINCTION-012 and has no edge to the functions) |
| N10 | No account maps the Part I components, and the CLAIM-1612 mapping is not derived | "derivation of which kind of obstruction gives rise to which kind of governing function"; "recurrent obstruction individuates governing functions mapping derived" [bm25]; links CLAIM-1612; LEAD-342 (O) still proposes it |
| N11 | J-II-1: CLAIM-1656 with CASE-423 | "a record of ordinary operation, satisfied use and retained customers, cannot distinguish a service to a free party from one that holds a captive"; "behaviour under constraint is not evidence of unconstrained endorsement; retention does not show consent"; "domination shows only in responses to exercises the record lacks…"; links CASE-423 (grounds CLAIM-1613, not CLAIM-1656) |
| N12 | J-II-2: CLAIM-761 with CLAIM-1699 | "the reasons for a constraint are part of the stored work it carries…"; "an inherited arrangement carries justificatory debt when its reasons are lost"; "lost grounds stored work retrieval verification revision cost" [bm25]; links CLAIM-1699. CLAIM-1826 (P) complements CLAIM-1699 and is close, but has no relation to CLAIM-761. |
| N13 | The co-provider premise of CLAIM-1665 | "someone who shares a scheme of provision with another and by an avoidable omission imposes on the other the cost…"; "a duty to the beneficiary discharged through a co-provider becomes a duty owed to the co-provider"; "co-provider owed duty omission scheme of provision" [bm25]; links CLAIM-1665; links CLAIM-1681 |
| N14 | No reductive derivation of authority from dependence (Ch 6 opener) | "derivation of moral authority or obligation from viability, integration or dependence"; "dependence grounds obligation reductive derivation" [bm25]; "dependence does not by itself ground authority" [sem]. Nearest: THEORY-2582 (P), an outside reading (Goodin via Adobor, NOTE-2506) on which vulnerability grounds a duty to protect. It is non-reductive, it concerns obligation and not authority, and it is not the record's derivation. CLAIM-671 (A) is already cited. |
| N15 | No constitutional game-form construction (§9.3) | "compatibility of the governing powers… represented as a constitutional game form"; "constitutional game form construction rights" [bm25]; "game form effectivity rights constitution" [sem] |
| N16 | J2: the paperclip maximizer as the limiting case of unbounded reach | "the paperclip maximizer is the limiting case of effective reach extending without bound…"; "effective reach bounds an optimizer's possible consequences"; "the record's own apparatus has a paperclip problem…"; links CLAIM-1398; links ARG-264 |
| N17 | J3: the six forms of improvement; Props 7.1 and 7.3 not on the record | "the same improvement in a recorded score can come from productive improvement, displacement, extraction…"; "a measured improvement may be displacement of work or consequences beyond the measured boundary"; "regulatory arbitrage extractive improvement constitutional capture score" [bm25]; "an organization maintains a requirement on productive output and one on preserving a shared environmental resource…" |
| N18 | J4 and J7: jurisdiction over demand, and CLAIM-1443's second stage, read as reach | "an optimizer extends its influence over demand, reach over the consumer's requirements"; "an intention legitimate within a jurisdiction does not warrant expanding it"; "the second stage of pathological optimization extends the criterion's influence beyond its domain…"; "optimization turns pathological by eroding evaluators, jurisdictional expansion stage"; links CLAIM-1443 |
| N19 | J5: misalignment as an obstruction individuated by differences in rate | "misalignment is an obstruction individuated by differences in the rates at which an organization's functions develop"; "uneven development rates individuate a recurring obstruction"; links CLAIM-1355 |
| N20 | J9: a standing grant or seed evidence as a bounded pathway | "a bounded pathway for a promising question that lacks preliminary evidence, such as a standing grant or seed budget"; "inquiry standing seed evidence standing grant exploration budget" [bm25]; links CLAIM-1550 |
| N21 | J10: CLAIM-1370 as non-composition in reverse | "capacities none of which helps alone can compose well…"; "jointly acquired capacities consequential only together…"; links CLAIM-1370; links CLAIM-1357 |
| N22 | J12: CLAIM-1690 as a limit on CLAIM-1694 | "automation transferring execution without judgment limits a provider's duty to reduce its own indispensability"; links CLAIM-1690; links CLAIM-1694 |
| N23 | No study compares memories that keep failures with those that keep only solutions (CLAIM-1602) | "a study comparing memories that keep failures and unresolved obstructions with memories that keep only solutions"; "keeping failed attempts in agent memory improves later performance"; links CLAIM-1602 |
| N24 | The Ch 10 derivation joined to CLAIM-1357 (the draft already cites CLAIM-1696 `complements` CLAIM-1357) | links CLAIM-1357; links CLAIM-1696; "a more faithful component can make the whole worse, derived from the collective duty" |
| N25 | No entry orders the constitutional layers (§15.3) | "which constitutional layer may amend which, and which prevails in conflict"; "ordering of constitutional layers amendment precedence" [bm25]; links QUESTION-566. QUESTION-566 (O) stands. LEAD-376 (O) is now cited. |
| N26 | No record carries a permission's dependency on its evaluation (CLAIM-1390; §15.5) | "a record carrying a permission's dependency on the evaluation that supports it…"; "dependency-aware authorization: permissions withdrawn when the evidence for them lapses"; links CLAIM-1390 |
| N27 | No version-pinned citations (LEAD-340 O; CLAIM-1290) | "citing an entry at a pinned version so the standing cited can be checked later"; "version pinned citation standing at the time cited" [bm25]; links LEAD-340 |
| N28 | CLAIM-1652's proposed architecture is untested | links CLAIM-1652; "independent enforcement, scoped permissions, reviewable classifications and protected authorization pathways tested" ; "classification by the governed model, construction or test of separating it" [bm25] |
| N29 | The CLAIM-1596 trade-off is unmeasured | "measuring the cost of operationalizing a distinction in a schema against keeping it in text"; "a schema can omit a distinction, keep it in text, or operationalize it in grammar"; links CLAIM-1596 |
| N30 | The §15.7 separation does not entail harmony's answerability (§15.11) | covered by D5's queries and links SYNTHESIS-121; "constitution separating execution inquiry authority makes correctability answerable"; links CLAIM-1610. Nearest uncited hit: CLAIM-1906 (P), on institutions that realize correctability, which has no relation to harmony. |
| N31 | J15 first half: the owner's memory thesis as Luria's design intent | "Luria's design intent: the structure fit for persisting a collaboration's work follows the user's demands"; "keep the persistent infrastructure general and let each record's grammar grow in its configuration"; links CLAIM-1611; links CLAIM-1234 |
| N32 | J16: CLAIM-1429 with CLAIM-1661 | links CLAIM-1429; links CLAIM-1661; "Luria keeps apart what misaligned institutions couple, a floor met by design" |
| N33 | J9 of V–VI and J18: THEORY-2577 against CLAIM-1610; the review decisions as CLAIM-1610's separation | "AI agents take part in a normative order through classification institutions while authority to amend norms stays elsewhere"; "the owner decides where review happens; execution, inquiry and authority held by different parties…"; links THEORY-2577; links CLAIM-1610 |
| N34 | J7 of V–VI: CLAIM-1603 with CLAIM-535 (correction of fidelity) | "showing that a constitution's terms merge what its principles separate is a correction of representation, not of the principles"; "revising how a principle is represented is not revising the principle"; "a correction of fidelity to principles rather than of commitment to them"; links CLAIM-1603 |
| N35 | J13: CASE-089 with CASE-390 as one reason | "agreement among participants who share an anchor cannot certify that anchor"; "consistency among anchored participants is no evidence for the anchor" [bm25]; links CASE-089; links CASE-390 (CLAIM-1185 grounds CASE-390; no edge to CASE-089) |
| N36 | J11 of V–VI: LIT-3355's control evaluations meet CLAIM-1241's condition | "control evaluations with a red team playing the untrusted model meet the independence condition for checks"; "independent checks can fail in common mode through a shared observation map"; links CLAIM-1241; LEAD-531 (O) still asks for it |
| N37 | J17: the onboarding rules discharge CLAIM-1681's duty to the perpetual newcomer | "a record's rules for newcomers, devlog notes and skills discharge the duty owed to a perpetual newcomer"; links CLAIM-1681 (rests_on CLAIM-1677); links CLAIM-1679 (A) |
| N38 | J20: CLAIM-1451's rule that never fired, as a measurement failure | "a governing rule's value can be invisible to a count of its findings"; "a guard that never fires may be working; zero findings does not show it is useless"; links CLAIM-1451 |
| N39 | J21 to J23: E1 as claims office or lessons-learned instance; developmental cycle equals the eight stages; CLAIM-1429's paperclip list extended | "a lessons-learned system records lessons that nobody consults, the claims office pattern"; "a cycle of development: obstruction, inquiry, nucleation, consolidation, entrenchment and revision"; "the record's development runs through an eight-stage cycle"; "the record's own apparatus has a paperclip problem…" |
| N40 | J10 and J5 of V–VI: TERM-211's cycle as constitutional learning; the memory sortings as views of CLAIM-1596 | "constitutional learning: an organization revises the grammar through which it governs itself from its own misfits"; "memory sorted by function into episodic, semantic, procedural or working kinds…"; links TERM-211 |
| N41 | J29 and J30: the ablation of CLAIM-1664's premises; the companion manuscript's limits | "which premises of the thesis carry its conclusion, an ablation of what rests on what"; links CLAIM-1664; "limits of a governance manuscript applied to prescriptions" [sem] |
| N42 | CLAIM-1201: who sets the demand specification, and what makes that legitimate (§17.5) | "who sets the demand specification and what makes it legitimate"; links CLAIM-1201; QUESTION-485 (O) still stands |
| N43 | The census is not refreshed, and the pending notes (CLAIM-387 and CLAIM-392 into ARG-278; CLAIM-1661 into CLAIM-1605) are not acted on (§16.7; §17.7 joins 2 and 3) | links LEAD-206 (O); links ARG-278; links CLAIM-1605. No edges were added. |
| N44 | The unread works: "nothing is said of their content" | Status of each work confirmed against `record/literature.d/`. LIT-3370 and LIT-3327 are D; LIT-2742 is Unfetched; LIT-1222 is Unavailable; LIT-3385, 3431, 3394 and 3432 are D; LIT-2531 is Unavailable; LIT-3376, 3380, 3359, 3289, 3291, 3362, 3377, 3365 and 3379 are D; LIT-3371 is Unfetched; LIT-3277 is D. No NOTE reads any of them. Their THEORYs, including THEORY-2407, are P. |

### Text changes

Each change replaces or extends a single paragraph. Codes appear bare, with no backticks around them and no links.

**00-front-matter.md**: no change. "Which the record has not answered (QUESTION-568)" is still true.

**01a-an-organizational-problem.md**
1. §1.2, on TERM-181: added a sentence citing LEAD-564 (Open) as the pending decision on the name.
2. §1.4, after "views of one split, not as rival taxonomies": added a paragraph that limits the claim to the lists CLAIM-1606's note reconciles. It cites DISTINCTION-041 (Proposed) on CLAIM-1734's four achievements, with its stated doubt.

**01b-the-change-of-unit.md**
3. §1.6, after the evaluator/record/test gloss: added CLAIM-1387, CLAIM-1446 and CLAIM-1966 (all Proposed). The gloss stays marked as the drafter's.
4. §1.7, after the CLAIM-1635 note paragraph: added a paragraph on CLAIM-1860 (Proposed), which `denies` THEORY-2398 (an expected reading), with its own named defeater and the circularity limit. It also covers THEORY-2558 (Proposed, an expected reading; LIT-3631 Deferred) and says neither changes QUESTION-568's standing.

**03-development-as-accumulation-of-constraints.md**
5. §3.7: added THEORY-2273 (Proposed; NOTE-2365) as the nearest general form from outside the record, with its promotion condition.

**05-organizational-contracts-and-operational-standing.md**
6. §5.6: "a claim that it belongs in part with the user would be a new entry, not yet filed" is replaced by CLAIM-2049 (Proposed, filed 2026-12-22), quoted with its status note.

**06-standing-dependence-domination-obligation.md**
7. "Exploitation and the terms supply can set": "no case read yet shows the mechanism" is replaced. The new text cites QUESTION-468 and LEAD-477 (Open) for the standard. It cites CASE-423 (Active, a construction) and CASE-486 (Proposed) as cases illustrating CLAIM-670, and CASE-488 (Proposed, unverified) as illustrating a neighbouring claim. It notes that CLAIM-670's own sentence is now out of date.

**08-justificatory-stewardship.md**
8. §8.8, the delegated-documentation reply: "because the reasons are the decider's to give" is narrowed to "where only the decider holds the reasons". The paragraph now cites A's reply and the record's assessment in CLAIM-1687's body, and CLAIM-1696.
9. §8.8, the wrongful-service reply: "it is not an entry on the record" is replaced. The new text cites A's reply and the record's assessment in CLAIM-1688's body, including the pending revision toward CLAIM-1683.

**09-justice-and-the-positive-conception.md**
10. §9.6: the heading "A join this draft makes" becomes "A relation the record already holds". The paragraph now cites CLAIM-1619 `complements` CLAIM-462, CLAIM-523 (Active) and SYNTHESIS-134 (Proposed), and records that the join was withdrawn.
11. §9.7, J-II-4: added CLAIM-1851 (Proposed, A's) as the instance for evaluation.
12. §9.7, J-II-5: added CLAIM-1644 (Proposed) as its second half. The text says which half is still the join.

**10-composition-jurisdiction-reach.md**
13. §10.6 at the first CLAIM-1457 quotation: added a pointer saying that "exactly where" is qualified by the record's note (LEAD-569).
14. §10.6.2: "its harm falls exactly in the difference" becomes "the harm that comes from the correlate falls in the difference". Added the note of 2026-12-02 on CLAIM-1457, its two proposals and LEAD-569 (Open), and narrowed the join to applying DISTINCTION-015.

**11-measurement-evaluation.md**
15. §11.4.1: added CLAIM-1705 and CLAIM-1935 (Proposed) and LEAD-572 (Open) as parts of the missing standard.
16. §11.5.7: added THEORY-2451 (Proposed, an expected reading; LIT-3456 Deferred).
17. §11.5.7: LIT-2656 is no longer called "registered". It is read (NOTE-1954; THEORY-1902, Proposed), and its limit (backdoored models) is now stated.

**12-erosion-capture.md**
18. §12.6.2: the paragraph that marked the control-of-entry step as the drafter's is rewritten. It now quotes CLAIM-057's own body and summary, ARG-001 (Active; CASE-002) and CLAIM-1652 (Active, demonstrated), and keeps CLAIM-057's limit.

**13a-prescriptions-standing-authority-assurance.md**
19. §13.5: added CLAIM-1709 (Proposed).
20. §13.7.7, J8: added CLAIM-1225 (Active) and CLAIM-1903 (Proposed).

**13b-prescriptions-inquiry-reserves-reflexivity.md**
21. §13.11.5: added QUESTION-395 (Open) and SYNTHESIS-027 (Proposed).
22. §13.16, J11: "the drafter's join" becomes "the drafter's join, in part", citing CLAIM-1903 (Proposed) for the CLAIM-673 half.

**14b-the-schema-its-user-and-its-governance.md**
23. §14.9: added a paragraph on CLAIM-1820 (Proposed, A's) and CLAIM-1781 (Proposed), with LEAD-361 (Open), saying the premise needed is narrower than stated.
24. §14.13: "That is not filed" is replaced by CLAIM-2049 (Proposed), quoted, with its three limits from the status note and CLAIM-1958 (Active).
25. §14.14: the framework step now cites CLAIM-1844, CLAIM-1855 and ARG-286 (all Proposed).
26. §14.14: "no relation yet tying either CLAIM-181 or the owner's thesis to that work" is corrected. CLAIM-181 `grounds` LIT-756 (since 2026-12-02); CLAIM-1611 and CLAIM-1844 still have no edge.

**15a-constitutional-steering-specification-and-jurisdiction.md**
27. §15.3: added LEAD-376 (Open).
28. §15.4: added CLAIM-1736 (Proposed) as a second edge of protection, kept apart from the drafter's carriage of the double edge to constitutions.

**15b-constitutional-authority-learning-and-harmony.md**
29. §15.8: added CLAIM-1718 (Proposed, A's) as the conceptual separation bearing on QUESTION-388.
30. §15.11, "A note on consensus": added CLAIM-1934 (Proposed, A's) as the nearest held relative of the bound.

**16a-luria-and-nucleation-theory-origin-apparatus.md**
31. "Nucleation as a transfer test": added CLAIM-1844 (Proposed). Neither CLAIM-1234 nor CLAIM-1611 is related to it.

**16c-method-census-cases-and-obstruction.md**
32. "Refinement: a kind beside a standing (ADR-042)": added CLAIM-1768 (Proposed, A's) as the held premise for status and warrant (ADR-043), and noted that none exists for kind and standing.

**17a-conclusion-synthesis-and-objections.md**
33. §17.2: the corrigibility relation is split. The part from NOTE-2498 is the record's; the rest stays the drafter's.
34. §17.3, "Governance is overhead": "which no single entry states" is replaced, and a new paragraph before the join sentence cites CLAIM-467 (Active), CLAIM-1754 (Proposed) and LEAD-350 (Open). The reply now concedes the case of complete, independent evaluation and says the demonstration of a regime where governance pays is missing.
35. §17.3, the rival: "holds no reply" becomes "holds no reply filed as an answer", with a parenthesis pointing to CLAIM-1860 and THEORY-2558 and to Chapter 1.

**17b-conclusion-defeat-future-and-joins.md**
36. §17.6: the requirements premise sentence now cites CLAIM-1820 (Proposed).
37. §17.7 join 4: corrected. CLAIM-181 grounds LIT-756. CLAIM-1611 and CLAIM-1844 have no edge to it.
38. §17.7 joins 8, 13, 19, 26, 27 and 28: each gets a one-sentence note on what is held (CLAIM-1736; CLAIM-1934; CLAIM-1768; NOTE-2498; CLAIM-467 and CLAIM-1754; CLAIM-1860).

**DRAFT-NOTES files**: entries are annotated in place with "*Gap check 2026-12-23:*", and none was deleted. J-II-3 and III–IV J6 are marked withdrawn.
- front-and-ch1: join 3, join 6, the gap for step 6, the TERM-181 question.
- part-I: items 4 and 7.
- part-II: J-II-3, J-II-4, J-II-5, and the two §8.8 drafter's-reply items.
- parts-III-IV: J1, J6, J8, J11, the spec-capture and reserve gaps, the J6 question.
- parts-V-VI-ch17: the requirements gap, the CLAIM-728 question, the CLAIM-1611/LIT-756 question.

### Arguments that change

- **"Governance is overhead" (§17.3).** The objection is not unstated: a held result states its strong form (CLAIM-467). The reply now concedes that under complete, independent evaluation governance adds nothing over routing. Its remaining claim is that the work is about the other regimes, where evaluation is incomplete, endogenous or contested (CLAIM-1754, Proposed, untested: LEAD-350).
- **CLAIM-1457 (§10.6).** The draft followed the claim's "exactly where". The record's own note says that overreaches, and the text now limits it to the harm from the correlate.
- **Justificatory stewardship's replies (§8.8).** Both replies were presented as the drafter's. Both are already on the record as A's, with the record's assessment. The first is narrower than the draft said. The second carries a revision of CLAIM-1672 that is still pending.
- **Requirements develop (§14.9).** The unheld premise is now divided into five senses (CLAIM-1820). The architectural step needs only some of them, and which ones is not stated. *Superseded by the incremental-formalization rework below:* the weaker premise CLAIM-tmp0s0qo (Proposed) covers senses 1 and 5, and §14.9 now says which uses of step 2 survive on it.
- **The rival (§1.7).** The record has gone further than "no reply". It denies the rival's strongest supporting reading (CLAIM-1860), though not as an answer and not without circularity.

### Things on the record that look wrong

1. **CLAIM-670**, "What it does not say": the line saying no case shows the mechanism is out of date. CASE-423 and CASE-486 both illustrate the claim. Whether either shows the mechanism, as opposed to the possibility, should be stated.
2. **CLAIM-1681**: its title says "duty to a co-provider", but its statement makes the party owed (the beneficiary) different from the recipient. Title and statement disagree.
3. **QUESTION-568**: its note of 2026-12-08 says "No reply is filed" without mentioning CLAIM-1860 (2026-12-05), which `denies` the rival's corroborating reading. The note may be right that CLAIM-1860 is not a reply, but it should say so.
4. **CLAIM-1457**: its statement still says "exactly where", and its own note of 2026-12-02 says that overreaches. This waits on LEAD-569.
5. **CLAIM-1611** has no relation to LIT-756, although CLAIM-181 grounds that work and the owner's thesis prescribes what LIT-756 describes. The same goes for CLAIM-1844. This is a candidate edge, not a certain error.

## Incremental-formalization rework, 2026-12-23

The owner asked that the "requirements develop through use" gap be reframed through incremental formalization. A Proposed claim now carries the reframing (CLAIM-tmp0s0qo; its temporary code is kept as filed, and CI renumbers it). A note on ARG-278, of 2026-12-23, proposes resting step 2 on it. The rework edited the drafts only. It filed nothing, ran no git command that changes state, and left README.md, OUTLINE.md and motivating/ untouched. Pre-rework copies are in the session scratchpad at `ifr-bak/018/`. CLAIM-tmp0s0qo is cited by its temporary code, as filed. The parts V–VI notes' code check (every code resolved, no `tmp` code) predates this rework, and the code should be rewritten to its permanent one once CI renumbers it.

Throughout, the drafts now say five things. The weaker premise, that requirements are formalized incrementally in use, is CLAIM-tmp0s0qo (Proposed), grounded on Shipman and Marshall (LIT-756, Active, read as NOTE-1446, Read) and CASE-300 (Active). It answers ARG-278's critical question 2. It covers CLAIM-1820's senses 1 and 5 and not 3 and 4. Resting ARG-278 (Proposed) on it waits on the owner. Where a draft states the reframing, it also states the limits: the evidence is experience reports (NOTE-1446 rates C5 weak to moderate), CASE-300 is the record studying itself, the claim does not show that needs change or grow, CLAIM-1611's "evolves with that person's needs" holds only on the "needs become stated" reading, and CLAIM-1820's warning about provider-induced formation still applies.

**14a-memory-before-ai-and-the-theory-of-distinctions.md**
1. §14.0, second bullet: requirements "develop through the cooperation …, or, in a weaker form, are formalized in it a step at a time".
2. §14.0, the paragraph on the shared premise: adds the weaker premise, the note on ARG-278 and the owner's ruling it waits on. The order paragraph now reads "how requirements develop or come to be formalized (§14.9)".

**14b-the-schema-its-user-and-its-governance.md**
3. §14.9 heading: "… or are formalized in it".
4. §14.9, CLAIM-1820 paragraph: "and which senses it needs is not stated" removed, since the section now states it.
5. §14.9, new subsection "A weaker premise: requirements are formalized in use": quotes CLAIM-tmp0s0qo's statement, its two grounds (NOTE-1446's §§3.2, 3.3 and 4.3 quotations; CASE-300's statement), critical question 2 and how the premise answers it, senses 1 and 5 against 3 and 4, and the note's own "this note changes nothing in it". It then gives the five limits as a list.
6. §14.9, new subsection "What survives on the weaker premise", all of it marked as the drafter's. The schema's need to develop survives. CLAIM-1611's second defeater stops being decisive, and its text is unchanged. Step 1 is untouched. CASE-438's one user at two times reads the stronger premise. On the weaker one, narrowing stated sets can still force regrouping, shown by hand on CASE-441's three histories and not on the record, but CASE-438's own profile, migration result and 32-in-81 count do not carry over. ARG-280 step 4 is not addressed by the note: its wording fits sense 1, its ground does not. Whatever needs senses 3 or 4 has no argument, and the subsection names CLAIM-1611 part 4 and CLAIM-2049's "changes with the user's needs" on the strong reading.
7. §14.9, closing paragraph: the step now "stands in two forms", the stronger one unheld and the weaker one a Proposed claim. The conclusion survives on the weaker as far as the schema's need to develop.
8. §14.14, first paragraph: the conditional names both premises. It adds that on the weaker one the conclusion holds in CLAIM-tmp0s0qo's form ("a premature commitment, not a neutral starting point") and not in the form that needs needs to change.
9. §14.14, second paragraph: the Shipman and Marshall quotations are replaced. The old ones ("Users' unwillingness or inability … is the cause of unexpected difficulty with formal representations", "users are often right to resist", "should formalize only what the task needs, infer structure from informal material, and formalize incrementally") are LIT-756's summary, which is the journal abstract's wording and the record's paraphrase, not text NOTE-1446 quotes. They are now "users' unwillingness to make structure, content, or procedures explicit" and "expect, allow, and support reconceptualization and incremental formalization in longer tasks" (§4.3), both verbatim in NOTE-1446. The journal's "or inability" is reported as the registered abstract's wording. The paragraph adds that CLAIM-tmp0s0qo grounds LIT-756 and complements CLAIM-181, and that CLAIM-1611 still has no edge of its own.
10. §14.15: a sentence on the note of 2026-12-23. If it is adopted, the reverse order would inherit the weaker premise. That is the drafter's reading.

**15b-constitutional-authority-learning-and-harmony.md**
11. §15.12, first bullet: the stronger form rests on no held result. The weaker form rests on CLAIM-tmp0s0qo (Proposed, weak to moderate evidence), which waits on the owner and carries the conclusion only as far as the schema's need to develop.

**16b-loops-operationalization-and-related-work.md**
12. "Formality and its costs": the same quotation fix as item 9, plus a sentence that the record has carried the direction to Chapter 14's premise (CLAIM-tmp0s0qo).

**01b-the-change-of-unit.md, 17a-conclusion-synthesis-and-objections.md**
13. The plan of the architectural step (01b) and its synthesis (§17.1, 17a): each adds the weaker premise, its standing and what it does not show.

**17b-conclusion-defeat-future-and-joins.md**
14. §17.6: "has begun to divide" becomes "has divided". It adds CLAIM-tmp0s0qo with senses 1 and 5 against 3 and 4, the owner's pending ruling, the evidence's rating, and what survives.
15. §17.7 join 1: the weaker premise is noted as the record's, not a join. Join 4: CLAIM-tmp0s0qo grounds LIT-756, so for the premise the provenance is now on the record, and for the prescription it is still the drafter's. New join 31, under its own heading so that no join is renumbered: the drafter's readings in §14.9's "What survives".

**DRAFT-NOTES-parts-V-VI-ch17.md**
16. The requirements gap, the pending-notes question and the CLAIM-1611/LIT-756 question are annotated in place with "*Incremental-formalization rework 2026-12-23:*".

**This file**
17. "Arguments that change", the requirements bullet: marked as superseded by this section.

### Where the reframing does not reach

- **That needs change or grow.** Senses 3 and 4 of CLAIM-1820 have no argument. Whatever reads CLAIM-1611 part 4, or CLAIM-2049, as needs that grow carries the gap unchanged.
- **CASE-438's profile.** Its swap of acceptable actions is a change in what is accepted, so its migration and slack results and its count of failing profiles illustrate only the stronger premise.
- **ARG-280.** The note is about ARG-278 only. The second route's ground (CASE-438) reads the stronger premise, and its gap stays as ARG-280 states it.
- **Provider-induced formation.** The weaker premise does not answer it. A provider can formalize a user's requirements in its own categories.
