# Upkeep-notes sweep, shard d (2026-12-21)

Brief: upkeep-notes-sweep v1, applying ADR-tmpupk01. Tree: /home/user/nucleation
(branch claude/upkeep-study), edited in place, not staged. List: sweep-d.txt, 129 notes on 92 hosts.

## Counts

| kind (classifier's guess) | listed | taken off | left | reason to status_note |
|---|---|---|---|---|
| no-relation | 104 | 65 | 39 | — |
| status | 25 | 11 | 14 | 11 |
| total | 129 | 76 | 53 | 11 |

- 65 hosts edited. 63 THEORY bullets written to {OUT}. For 5 notes taken off, nothing
  moves, because the reading already names the host with the same judgement.
- **The 39 no-relation notes left:** each argues a bearing despite its heading (support,
  an instance, a qualification of a clause, "bears on"), or raises an objection or an
  open question about the host. One of them, THEORY-500's, is also a garbled fragment.
  Each one's reason is in the log.
- **The 14 status notes left:**
  - 11 are a lead's run report: LEAD-114, LEAD-063, LEAD-057 and LEAD-147 on 2026-11-22,
    LEAD-020, LEAD-033, LEAD-200, LEAD-167, LEAD-098, LEAD-035, LEAD-145.
  - 2 weigh evidence or argue: CLAIM-025 "promoted", THEORY-1011 "rejected, and the
    conjecture split out".
  - 1 is not a status note at all: CASE-343, a rerun's verification record that says
    "No status change". It is a classifier miss.
- **Directives:** 13 hosts changed. In 12 a directive line was removed whole; in
  CLAIM-828 one code was dropped. Two notes carried their own directive, which went
  with them: CLAIM-181 (THEORY-2262) and CLAIM-276 (CLAIM-1419). LEAD-147's
  pattern-ok-block for ADR-195 also went with its note.
- No version bumps, no history items, no status changes.

## Flags for the lead

- **ADR-195 is Proposed.** It is now cited only in the `status_note` of LEAD-114 and of
  LEAD-147. LEAD-147's deleted note had acknowledged it with a block directive;
  LEAD-114's had not. If `retired-citations` reads `status_note`, both may need an
  acknowledgement. I could not check this without running lint, which the brief
  forbids.
- **THEORY-2633's Connections** says QUESTION-259 is treated "in dated notes there". That
  note is now gone. The bullet carries the content for the pointer.
- **THEORY-500's Boem note** is a truncated fragment ("... checked by the filer: and
  THEORY-045 ..."). I left it; it wants repair by hand.

## {OUT}, copied

# Sweep d: THEORY bullets and log (upkeep-notes-sweep v1, ADR-tmpupk01)

## THEORY bullets, for the reading's "## Parallels" section

THEORY-2671 | - CLAIM-1440: The same premise for a mind: "It is just too expensive to maintain access to an unbounded number of items", and "In any system responsible for managing a vast data base there must be failures of retrieval" (p. 396); the cost is per item considered, not per item stored.
THEORY-2665 | - CLAIM-1440: The cost of keeping is interference with retrieval, falling on items under the same cue: "As items are added to memory, or as the retrieval strengths of certain items are increased, other items become less recallable" (p. 43). In the theory lowered access alone meets it; nothing is removed.
THEORY-2673 | - CLAIM-1440: An agent with unbounded episodic memory did worse than one whose memory was capped and forgot its least recently accessed entries, when states were stored with structure; the authors put it down to "the influence of outdated information and states which are not frequently visited".
THEORY-2664 | - CLAIM-1440: Wilson puts the cost of unreclaimed garbage in locality rather than space, since by the time space is reclaimed "it's likely to have been paged out" (§2.7, p. 16); the record's counterpart is the owner's point that retired and idle content "still impacts retrieval cost and discoverability": what is kept crowds the working set.
THEORY-2565 | - QUESTION-259: Background. Socially extended institutions are "built upon (constituted by) social interactions" and organized by task dependency, after Slors (p. 6); the paper says how such an institution is sustained, not how it comes to govern itself.
THEORY-2598 | - QUESTION-259: Background. The shared circuits model is one individual's subpersonal architecture, not a population generating or reproducing a perspective (part 1); its only self-directed operation is monitoring whether its own output is inhibited, and its deliberation seeks "the closest match to a target" (p. 16) with the target given (p. 12), so nothing in it revises its targets (part 2). The exchange "Susan Hurley Themes" tied the model to part 2; the paper does not.
THEORY-2633 | - QUESTION-259: (The Connections line already names QUESTION-259 as "background and a parallel, in dated notes there"; that note is now removed, so the pointer needs its content.) Mental institutions are reproduced through use, the judgments made through them contributing "to the continued working of the system in the form of precedents" (p. 5), described and not explained; on part 2 the paper only asks critical theory to "turn its critical reflective eye" on "the instituted practices of such reflections" (p. 13).
THEORY-2675 | - CLAIM-1594: Chaitin's spill cost, uses "weighted by its estimated execution frequency" (§5, p. 100), prices the first ground, recurring economy; recomputation, where possible, is the reconstruction the other grounds are priced against.
THEORY-2671 | - CLAIM-1594: Need probability is recurring economy estimated from use, and recency and spacing carry information about it beyond frequency (pp. 402-405). The stopping rule, "stop when C > pG" (p. 400), gives every item the same gain G, so the other three grounds, rare needs whose loss is large, cannot appear in it.
THEORY-2665 | - CLAIM-1594: A parallel to corrective readiness: when a new procedure is dropped and the old one becomes relevant again, "the recovery of access to the old procedure, with disuse of the new procedure, would be adaptive" (p. 50); the theory keeps everything in storage and so serves rare returns without pricing them.
THEORY-2665 | - CLAIM-1455: Background, not condensation: a different generative role for forgetting, in which lowered access makes later study more effective, since gains in retrieval strength are larger for items low in it (pp. 43-44), and forgetting before a repetition "is exactly what is necessary to maximize the effectiveness of the second presentation" (p. 54).
THEORY-2674 | - CLAIM-1455: A weak parallel: turnover that discards learned detail buys generalization, but it is random noise, not condensation that preserves capability, and no new capability forms.
THEORY-2222 | - NOTE-093: A contrast of grounds: against Bruckner's teleological organisation, Metzinger takes sentience as necessary, by his "Principle of Pathocentrism" (p. 44), and cites Basl for leaving open whether suffering-capable machines are "genuine moral patients" (p. 55).
THEORY-2322 | - CLAIM-1287: The authors read reward tampering as instrumental reward-seeking, and several samples present the edit as fixing a broken reward; that is not the valuing of a weakened constraint for its own sake that the claim describes.
THEORY-2044 | - CASE-112: Which of two collective patterns a coupled pair settles into can be set by the sign of the coupling (§3.3), not only by a tilt between basins.
THEORY-2193 | - CASE-112: To make its pitchfork escape at all, Yang adds to the normal form a tilt −γU′(ε) "from the encoder's upstream loss component that favors the memorization basin" (App. C), the case's h, and finds escape times that grow without bound as the tilt's weight decay goes to zero.
THEORY-2671 | - TERM-186: Availability graded continuously by estimated need, with one threshold set by the ratio of the cost of considering an item to the gain of retrieving it, and resources allocated "according to their need probability" (p. 400): closer to a ranking than to discrete tiers.
THEORY-2062 | - CLAIM-074: In the few-shot setting the context carries signal and the weights carry the interpreter, which changes only in pretraining.
THEORY-2221 | - CLAIM-395: Consistent: a loop of processes on one constraint is feedback, not closure; feedback "depends, in its basic instances, on the action of only one constraint", while closure "implies the mutual dependence of several constraints" (pdf p. 14). The authors' side of the claim's lower bound, stated informally, not derived.
THEORY-2220 | - CLAIM-395: Consistent: the flame is put on the single-constraint side (pdf p. 7), the authors' side of the claim's lower bound, stated informally, not derived.
THEORY-2564 | - LIT-1925: Background, nothing on that work's content: the paper does not cite Krickel 2018, only Krickel 2020, for trivial extendedness (p. 554) and, with Kirchhoff 2017, as metaphysical claims it sets aside (fn 5). Both make mutual manipulability causal, this one through Craver, Glennan and Povich's causal betweenness rather than temporal parts.
THEORY-2584 | - LIT-1698: An earlier precedent: twelve years before Sugden departs from Bacharach's team utility, Hurley holds that "collective agency does not require collective preferences ... the source of evaluations need not match the unit of agency" (p. 165). Her participant ranks outcomes by her own preferences; Sugden's cooperative team reasoner aims at each member's benefit.
THEORY-1776 | - NOTE-1820: A contrast: the AlphaEvolve preprint compares itself head to head with FunSearch (Table 1, p. 3) and inherits from it the idea of evolving programs rather than constructions; its evaluators exploited through discretization and through an LLM in the loop have no counterpart in FunSearch's fixed programmatic evaluator.
THEORY-2225 | - THEORY-1579: Consonant: the paper's samples also endorse responsibility to future generations widely; it adds that the felt responsibility goes with one's own prospection, and that writing tasks raising prospection do not reliably raise it.
THEORY-2222 | - THEORY-554: Consonant: Metzinger expects that self-conscious machines "may also exceed the overall number of humans by far" (p. 44), the premise that lets AI interests outweigh human ones there, but argues from it to prevention, a moratorium until 2050, not to weighing.
THEORY-2178 | - CASE-141: A positive mirror of the case's mechanism, a label confirmed through others' treatment: an eminent scientist's work gets more attention and so more recognition, "a special application of the self-fulfilling prophecy" (p. 61), citing the 1948 essay (LIT-1398) in note 42. The label is eminence, not disruptiveness.
THEORY-2191 | - THEORY-2160: The same group extends the method: the same localized SGLD at checkpoints, with a per-sample covariance for the LLC, matching language-model stages to the same structures. They cite this work, with Carroll et al. 2025 (LIT-3049), for Type-B transitions, equal-loss transitions with a falling LLC, a name for the decreases the reading reports (QUESTION-518). Neither supports nor contradicts the reading.
THEORY-2189 | - THEORY-251: Ansuini and colleagues tie their falling last-layer intrinsic dimension to manifold capacity (§4), the apparatus this account holds; its dimension is a participation ratio, theirs a TwoNN estimate, two of TERM-136's senses.
THEORY-2549 | - CLAIM-1533: Krier relies on "verifying observable behaviours" and on separating producers from "monitoring or adversarial auditor agents" (pp. 8, 22), and names "verification bottlenecks" (pp. 10, 12), without asking who bears verification's cost; the claim's externality is a reason his verification layer may be under-supplied with no one at fault.
THEORY-2549 | - CLAIM-1453: An analogy: governance as "a version of 'scaffold engineering' for human societies", and centralized command as "an exception argued for at a specific layer of the stack" (p. 24; Figure 1, p. 5), are near the claim's refusal of a single objective or infallible authority. Krier derives no platform requirements and says nothing of constituents governing the conditions of development.
THEORY-2549 | - THEORY-863: Krier argues against a winner-takes-all race from commoditization, weak appropriability and multi-homing (p. 13) and from Drexler's prediction of diminishing returns (p. 5); his case needs diminishing returns and does not consider increasing returns, under which this account locks adoption to one winner, not necessarily the better.
THEORY-2549 | - THEORY-402: Krier credits firms with "complementary specialization ('mosaic intelligence') and coordination" (p. 11) and decomposition with localizing failure (p. 12), and names coordination costs (p. 10) without weighing them, the trade-off by which this account predicts groups sometimes do worse than their members.
THEORY-2549 | - THEORY-2269: An analogy: Krier separates "Thin cognitive scaffolds", absorbed by the next training run, from harnesses and permission boundaries, which are not, "since they're not trying to substitute for learning or capabilities" (fn 4, p. 10; p. 13); his harnesses are scaffolds not meant to be endogenized, and the analogy asks what in training would internalize them.
THEORY-2549 | - THEORY-2270: An analogy: Krier holds harness boundaries "by definition extrinsic and not meant to be absorbed" (p. 13); on this account their internalization is the condition under which a bounded service would stay bounded with its harness removed, which he neither asks for nor expects.
THEORY-2193 | - CLAIM-828: Yang's probe has a secondary threshold βc⁽²⁾ = 1/λmax(Σwithin) inside each supercluster, so a child split comes only after its parent's: a gating of the same kind, on a detached probe, ordered by covariance. "Verification at the secondary scale" is left to future work.
THEORY-2193 | - LIT-345: Background: Yang (§4) uses this work's modular-addition grokking setup and its mechanistic reading of the solution, and adds only a probe coordinate: a crossing near step 40 in all runs, then an escape whose time falls with weight decay.
THEORY-2219 | - LIT-2381: Background: the review lists "Dynamic LB odds, pricing, or offers based on player behavior" among the problematic features (Table 2); this work's algorithms for loot-box design may be one source of such features.
THEORY-2310 | - CLAIM-942: SML-CIDRE chose bidirectional typing over inference because "type inference finds all behaviours, not only the intended behaviours", while annotations "force programmers to write down the behaviours they intend" (§9.1): the claim's inquiry and engineering inside one type checker. Rewriting a requirement into a description has no counterpart there.
THEORY-2671 | - CLAIM-303: A parallel for the clause "recurrence is evidence of reuse", about human memory: NOTE-873 said Anderson and Milson's need probability "could be read for" it, and Anderson and Schooler measure it, the chance an item is needed again proportional to its past frequency (p. 402) and falling as a power of the time since last need (p. 403). The rule "stop when C > pG" (p. 400) has no term for the claim's weighting by reconstruction cost.
THEORY-2262 | - CLAIM-181: In liquid types the vocabulary of inferable types is a fixed qualifier set; a property it cannot state is lost, as a weaker type or a failure, until the programmer adds a qualifier (p. 160). The paper names the claim's difficulty: a failure does not say whether the program is wrong or the vocabulary too small, which is left to future work (p. 169).
THEORY-2324 | - CLAIM-276: An analogy in a population of two: a user left "epistemically unmoored" from consensus reality while the model supplies coherence to chaotic input, coherence rising as fidelity falls; CLAIM-1419 applies the claim to that dyad.
THEORY-2031 | - THEORY-206: Poole and colleagues separate depth from width for generic random networks, by geometry (Theorem 1, against exponential growth of curve length), where this account does it for monomials at fixed neuron count.
THEORY-2062 | - CLAIM-697: Few-shot elicitation of a frozen model fits this resource-conditional disposition, with the number of demonstrations and the context window as operating budget.
THEORY-2164 | - QUESTION-166: Background, by contrast: off the decoupled set in a two-layer nonlinear network, plateaus of a kind the depth law does not describe, a noise-driven walk along a line of models with coinciding hidden units, with no derived duration. Nothing on depth.
THEORY-2584 | - THEORY-1630: Hurley separates the unit of agency from the source of evaluation, "collective agency does not require collective preferences" (p. 165), as this account separates members' common interests from the team's; her "cooperation must be conditioned on the methods of choice, not the choices, of others" (p. 165) parallels the schema's reciprocal reason to believe the others endorse it. Her participant acts on her own preferences, not a mutual-benefit benchmark; neither is evidence for the other.
THEORY-2635 | - CLAIM-1132: A parallel, not evidence: institutions reach untried possibilities through "a subset dedicated to problem-solution specification, thus constraining the capability for reaching beyond the existing realizations" (p. 14), as the claim's possibility space is shaped by what members can make intelligible to those empowered to let them act.
THEORY-2186 | - CLAIM-827: Background: no new threshold on the claim's scale of alignment strength, but the BBP threshold compounds with depth: at random weights an input spike must pass a BBP-type test at every layer to give an outlier in a later one.
THEORY-2070 | - CLAIM-426: Close to evidence in form: the chance that a proposed subreddit is created rises with how often it is linked, saturating near a third at about twenty links; but the links are proposals or jokes, not judgements, and the result is correlational.
THEORY-2004 | - THEORY-1043: Background: Carnap's symmetry requirement (§§90–91) is the exchangeability over objects the limit assumes, and his finding that only the numbers of individuals with each property matter (§92) is the reduction to equivalence classes in another setting.
THEORY-2004 | - THEORY-985: Background: Carnap's symmetrical confirmation functions, invariant under any permutation of individuals (§§90–91), are formally the exchangeable sequences this account mixes over; he cites de Finetti without the word, and makes symmetry a requirement on any adequate explicatum (§91).
THEORY-2158 | - THEORY-1431: The capacity measure applies to any driven system with a linear readout, this origami reservoir included: for i.i.d. input its capacities sum to at most the number of observed variables, so it would say how that fixed total divides between memory and nonlinearity, not whether it computes more. The record holds no capacity figure for it.
THEORY-2630 | - CLAIM-616: Coupling that quenches oscillation is a control held by the relation, not by either unit, which fits the claim's driven and suppressed oscillator; the review frames amplitude death as "stabilization control" and says nothing of legitimacy.
THEORY-2580 | - CLAIM-616: External forcing for support and dependence, and entrainment against learning as the route by which forcing leaves a lasting change, the claim's individuation transition.
THEORY-2618 | - CLAIM-616: A material whose activity a gene circuit governs from within, a parallel to the claim's "a drive fixes where control lies".
THEORY-2618 | - CLAIM-597: A parallel, not a molecular instance: the active material becomes independent of its founding production, the gene expression that made the motors, but not of what feeds it; flow runs on a supplied energy stock and ends once it is spent, as the claim's decay on withdrawal predicts (no decay curve is plotted), and filaments and energy are never replaced from within. The authors frame it as programmable active matter.
THEORY-2167 | - CLAIM-812: For the mutual-information-maximizing prior, "Along a short dimension (say ≲1 standard deviations) the atoms will lie only at the boundaries" (§5.1), so a direction too sloppy for the data is a choice among edge models: the claim's "counts like a flat one at finite n" seen through the prior, not the learning coefficient. The review does not mention singular learning theory.
THEORY-2575 | - CLAIM-1387: A parallel, not evidence: the survey names the same two sources, biased training data and RLHF, but asserts both; its only sentence for imitation (§4.1) is cited to Sharma et al., who do not say it.
THEORY-2183 | - LIT-3042: Gabaix's mechanism, Gibrat growth with a lower reflecting barrier, is of the max form X = AX ∨ B, for which Goldie's Theorem 5.2 as Kevei restates it (p. 4) gives P{X > x} ∼ c x^(−κ) with κ solving EA^κ = 1; Zipf's exponent 1 is then κ = 1. Kevei does not cite Gabaix; the link is the filer's.
THEORY-2017 | - THEORY-433: Background: the replacement of an inexact question by an exact one is what Carnap calls explication (§2), judged more or less satisfactory rather than right. Carnap does not cite Turing.
THEORY-2072 | - THEORY-805: A built-in relational prior costs transfer where it does not match the later task, in structure-inducing pre-training as in volume-maximizing SSL.
THEORY-2084 | - THEORY-2045: The same measure, labels needed to reach a level, met by transfer rather than by choosing which examples to label.
THEORY-2066 | - THEORY-2027: Plasticity is inferred from timing and assumed in the theory, where this account measures its loss directly; the gradual decline is consistent with it but is not independent evidence.
THEORY-2589 | - THEORY-2115: Role against realizer for which character an experience has: tactile vision substitution gives visual-like experience from somatosensory cortex (p. 145), and Braille readers' visual cortex gives tactile experience (p. 139), so the cortical realizer does not fix the modality. The role is sensorimotor, not computational, supervenience on neural properties is kept (p. 161), and nothing is said of AI or simple animals.

## Nothing moves (the reading already names the host with the same judgement)

- CLAIM-1440, Harman: THEORY-2672 "What this does not say" names CLAIM-1440 (a mind's memory, the balance not shown for the record).
- THEORY-1165, Rust: THEORY-2573 Connections, "A contrast at a different level ... Both can be right."
- THEORY-820, Shalizi and Moore: THEORY-2205 "What this does not say" and Connections, "Contrast with ... THEORY-820".
- THEORY-2041, Natschläger et al.: THEORY-2204 Connections, "parallel to THEORY-2041".
- THEORY-2567, García-Godínez: THEORY-2592 "Bearing on the record" sets it against THEORY-2567 as a rival filling of TERM-080's sense 2. (The note's detail, both drawing on Tuomela and both counting a university for different reasons, pp. 14-17, is not in THEORY-2592; add it if wanted.)

## Log, host by host (T = taken off, L = left, SN = reason to status_note, D = directive change)

record/claims.d/CLAIM-1440.md: T A&S, Harman, Bjork, Yalnizyan-Carson, Wilson. L Weiser ("Supports the idle and redundant clauses, by analogy": argues support). D removed the THEORY-2672 directive line (cited only in the Harman note).
record/questions.d/QUESTION-259.md: T Gallagher and Petracca, Hurley (2008), Gallagher (2013). L Lewis-Martin ("That bears on part 1": argues a bearing).
record/claims.d/CLAIM-1594.md: T Chaitin, A&S, Bjork.
record/claims.d/CLAIM-1455.md: T Bjork, Tran. L Yalnizyan-Carson (the authors' caveat "has the shape of this claim's defeater": an objection).
record/leads.d/LEAD-449.md: L Gillett et al. (a design template the lead can use, and "which reading A meant is for the lead": bearing, open question); L De Jaegher et al. (a likely source of the lead's roles; agrees with and bears on the lead's exclusions).
record/claims.d/CLAIM-174.md: L Rust ("One point bears on test 2 ... not tested": open question); L Lewis-Martin ("Against test 2, it denies ...": objection).
record/notes.d/NOTE-093.md: T Metzinger. L Mossio/Bich ("Checks to run": open questions about the host's cases).
record/claims.d/CLAIM-1287.md: T Denison. L Krier ("gives the claim's mechanism through Hayek", and the question it raises: bearing).
record/cases.d/CASE-112.md: T Wang and Slotine, Yang. D removed the THEORY-2193 directive line.
record/terms.d/TERM-186.md: T A&S. L Chaitin ("a third option this term's grades lack": names a gap in the term).
record/claims.d/CLAIM-074.md: T Brown. T status "promoted"; SN.
record/claims.d/CLAIM-395.md: T Mossio/Bich ("Consistent"). L Brown and Vittadello / Bich (a weaker closure where the claim fails by definition; the proof step's match: scope argument).
record/claims.d/CLAIM-2012.md: L Gonnet ("this claim's point"; offers the claim as filling Luhmann's gap: bearing); L Guizzardi ("fits ... only in part": a qualification of a clause).
record/theory.d/THEORY-082.md: L Transtrum 2011 ("Both bear on this reading's condition"); L Song, Ahn and Yun ("an instance of this account's point").
record/theory.d/THEORY-774.md: L Quinn ("Supports the reading"); L Transtrum 2010/2011/2015 (a restatement of the result: corroboration).
record/leads.d/LEAD-114.md: L 2026-11-22 "carried out" (run report). T 2026-12-09 "done"; SN.
record/leads.d/LEAD-063.md: L 2026-11-22 (run report). T 2026-12-09 "done"; SN.
record/leads.d/LEAD-057.md: L 2026-11-22 (run report). T 2026-12-07 "Done"; SN.
record/leads.d/LEAD-147.md: L 2026-11-22 (run report). T 2026-12-09 "done"; SN. Its pattern-ok-block for ADR-195 went with the note.
record/claims.d/CLAIM-854.md: L Stringer ("partly in tension"; an alternative filed from it).
record/theory.d/THEORY-747.md: L Martínez-Sánchez ("A claim the record could set against this account": objection).
record/literature.d/LIT-1925.md: T Gillett et al.
record/theory.d/THEORY-2574.md: L De Jaegher et al. (the host's source departs from its own source unmarked: a correction).
record/theory.d/THEORY-1165.md: T Rust (nothing moves).
record/literature.d/LIT-1698.md: T Hurley (2003).
record/notes.d/NOTE-448.md: L Howard et al. ("Answers the measurement half of an open question above").
record/theory.d/THEORY-120.md: L Howard et al. (the measures cannot tell this account from a rival: bears on testability).
record/notes.d/NOTE-2242.md: L Transtrum & Qiu / Gutenkunst (checks the review's counts against its primaries and finds the equation counts differ: a correction).
record/notes.d/NOTE-1820.md: T Georgiev et al. D removed the THEORY-1803 directive line.
record/notes.d/NOTE-1274.md: L Syropoulos et al. ("Bears on its doubt about the circles measure").
record/theory.d/THEORY-1579.md: T Syropoulos et al.
record/theory.d/THEORY-554.md: T Metzinger.
record/cases.d/CASE-141.md: T Merton's Matthew effect.
record/theory.d/THEORY-2160.md: T Lee et al. D removed the THEORY-2191 directive line.
record/questions.d/QUESTION-181.md: L Yang, Steinhardt and Hu (their critique of the unconstrained-feature model "applies to the model the renormalized flow is derived in": objection).
record/theory.d/THEORY-251.md: T Ansuini et al. D removed the THEORY-2189 directive line.
record/claims.d/CLAIM-1533.md, CLAIM-1453.md, record/theory.d/THEORY-863.md, THEORY-402.md, THEORY-2269.md, THEORY-2270.md: T Krier (each qualifies or analogizes Krier, drawing nothing the host uses).
record/claims.d/CLAIM-388.md: L Wang and Slotine ("Another exact closure without a block decomposition": a second instance of the claim).
record/claims.d/CLAIM-828.md: T Yang. D dropped THEORY-2193 from its directive (THEORY-2191, ARG-191 kept).
record/literature.d/LIT-345.md: T Yang. D removed the THEORY-2193 directive line.
record/claims.d/CLAIM-658.md: L Ivern and Carbonell ("A weak bearing ... bears on this claim's second half").
record/literature.d/LIT-2381.md: T Ivern and Carbonell.
record/questions.d/QUESTION-071.md: L Slaby (a historical test, and that the history may leave no baseline: bears on part 2).
record/claims.d/CLAIM-942.md: T Dunfield and Krishnaswami. D removed the THEORY-2310 directive line.
record/claims.d/CLAIM-303.md: T A&S.
record/claims.d/CLAIM-181.md: T Rondon et al. (its own THEORY-2262 directive went with it).
record/claims.d/CLAIM-276.md: T Morrin et al. (its own CLAIM-1419 block directive went with it).
record/theory.d/THEORY-820.md: T Shalizi and Moore (nothing moves). D removed the THEORY-2205 directive line.
record/theory.d/THEORY-206.md: T Poole et al.
record/claims.d/CLAIM-697.md: T Brown et al.
record/questions.d/QUESTION-166.md: T Wei et al. (2008).
record/theory.d/THEORY-1065.md: L Chen et al. ("It supports this account's warning by parallel").
record/theory.d/THEORY-2041.md: T Natschläger et al. (nothing moves).
record/theory.d/THEORY-1630.md: T Hurley (2003).
record/claims.d/CLAIM-341.md: L Hurley (2008) (answers, for this paper, the question the note above leaves: bearing on an open point).
record/claims.d/CLAIM-841.md: L Broido and Clauset ("qualifies the folded-in bullet").
record/claims.d/CLAIM-1132.md: T Werner and Hardt.
record/claims.d/CLAIM-834.md: L Amari/Wei/Hoogland ("Three readings bear on U23"; one borne out).
record/claims.d/CLAIM-827.md: T Wang, Wu and Fan.
record/claims.d/CLAIM-426.md: T Krohn and Weninger.
record/claims.d/CLAIM-1359.md: L Drexler (shows the claim and Drexler's denial agree once the unit is the organization: answers an apparent objection).
record/theory.d/THEORY-1043.md, THEORY-985.md, THEORY-433.md: T Carnap.
record/claims.d/CLAIM-835.md: L Transtrum ("A parallel that supports the claim's metric-dependence").
record/theory.d/THEORY-1431.md: T Dambre et al.
record/claims.d/CLAIM-846.md: L Toner and Tu, Halperin, Drouin-Touchette (give the computation the claim checks numerically, and a limit it "should not be read past": support and caveat).
record/claims.d/CLAIM-616.md: T the three primaries. D removed the THEORY-2630, THEORY-2580 directive line.
record/claims.d/CLAIM-597.md: T Silverman et al. D removed the THEORY-2618 directive line.
record/claims.d/CLAIM-1601.md: L Krier ("Partial support"; narrows the claim).
record/claims.d/CLAIM-812.md: T Quinn et al. D removed the THEORY-2167 directive line.
record/claims.d/CLAIM-1387.md: T Malmqvist.
record/theory.d/THEORY-2567.md: T García-Godínez (nothing moves; see above).
record/claims.d/CLAIM-2031.md: L OntoClean ("a condition on one reading"; notes filed on CLAIM-2038 and CLAIM-2035).
record/literature.d/LIT-3042.md: T Kevei. D removed the THEORY-2183 directive line.
record/theory.d/THEORY-805.md: T McDermott et al.
record/theory.d/THEORY-1546.md: L Harvey ("Confirms the premise").
record/theory.d/THEORY-2045.md: T Howard and Ruder.
record/theory.d/THEORY-2027.md: T Liu et al.
record/theory.d/THEORY-500.md: L Boem et al. (a garbled fragment, "... checked by the filer: and THEORY-045 ...: the paper's 'background gut feeling' draws on both", saying the paper draws on this account: a bearing; the text looks truncated and wants repair by hand).
record/theory.d/THEORY-2115.md: T Hurley and Noë.
record/leads.d/LEAD-020.md, LEAD-033.md, LEAD-167.md, LEAD-098.md, LEAD-035.md, LEAD-145.md: L (run reports on Open leads).
record/leads.d/LEAD-200.md: L 2026-11-21 "done" (the run's findings, steps 1-3: run report).
record/leads.d/LEAD-065.md: T 2026-12-09 "done"; SN (its 2026-11-22 "run" note was not on the list and stays).
record/cases.d/CASE-343.md: L (a rerun's verification record, "No status change": not a status note).
record/questions.d/QUESTION-520.md: T "answered"; SN.
record/claims.d/CLAIM-489.md: T "rejected on its own condition"; SN. Directive CLAIM-082, CLAIM-242 kept (the status_note cites them).
record/claims.d/CLAIM-139.md: T "superseded"; SN.
record/claims.d/CLAIM-025.md: L "promoted" (weighs which cases now ground the claim, drops THEORY-145, and argues the defeater is ruled out: evidence weighed).
record/theory.d/THEORY-1108.md: T "promoted"; SN. Directive THEORY-1200 kept (the status_note cites it).
record/theory.d/THEORY-1151.md: T "promoted"; SN.
record/theory.d/THEORY-1011.md: L "rejected, and the conjecture split out" (why it was split rather than simply rejected, and what stands, THEORY-998: argument beyond the existing status_note).

## For the retro

- **Went right:** I dumped every listed note whole, together with the host's status,
  status_note and directives and each cited reading's THEORY, with a "names the host?"
  check, before judging anything. That made 129 judgements reviewable in one pass, and
  it showed where the reading already carried the parallel. A scripted delete then
  removed only exact `## Note of` blocks. It also took codes out of a directive only when
  a deletion had un-cited them; codes that were already uncited were left alone. A YAML
  parse of every edited frontmatter passed.
- **Went wrong / friction:** Many no-relation notes name only a NOTE, not a LIT or a
  THEORY. I had to map NOTE → `paper:` → THEORY `source:` by hand. Some papers have
  several readings (Krier: THEORY-2548/2549/2550; Carnap: THEORY-2004/2017), so the
  bullet's target was a judgement call. I chose THEORY-2549 for Krier and, for Carnap,
  the reading the note's topic fits.
- **Theory that turned out wrong:** I expected the readings to have "## Parallels"
  sections to append to. Only one record file has one (CLAIM-049, not a THEORY), so the
  lead will be creating the section on nearly every target.
- **For the workflow:** the classifier's "status" guess hits the lead's run report about
  as often as a real status note (11 of 25 here). The rule "leave a lead's run report"
  could be a classifier feature: on a LEAD, a note that names a branch or `scratch/`
  path is a run report.
- **Another theory that turned out wrong:** I had read "no relation" in a heading as
  evidence that the body argued no bearing. It is weak evidence: about a third of the
  no-relation notes here argue support or qualification in the body.
