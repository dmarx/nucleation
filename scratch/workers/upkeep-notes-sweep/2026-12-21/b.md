# Upkeep notes sweep, shard b (2026-12-21)

Brief: upkeep-notes-sweep v1, applying ADR-tmpupk01. List: 130 notes on 103 hosts (sweep-b.txt). Tree: /home/user/nucleation, branch claude/upkeep-study. Nothing was staged or committed there, and no luria commands were run.

## Report

Counts per kind (the kind is the classifier's guess; each note was judged on its own):

- **no-relation, 107 notes:** 81 taken off, 26 left.
  - 69 of the 81 got THEORY bullets (72 bullets: #60 and #90 have two readings each, and #110 needs one for THEORY-2578).
  - For the other 12, the reading entry already names the host with the same judgement, so nothing moves. #98 is the one exception to the rule: there is no reading entry, and CLAIM-1035 holds the mapping.
  - Left in place: 26, each because the body argues a bearing (support, `bears_on`, qualification, correction, limit or rival reading) or raises an open question. The reasons are in the log below.
- **status, 23 notes:** 11 taken off, 12 left.
  - 10 of the 11 had their reason written as a `status_note`: LEAD-100, LEAD-109, LEAD-104, LEAD-095, LEAD-080, LEAD-288, CLAIM-106, CLAIM-347, THEORY-1102, THEORY-1106.
  - 1 was dropped as stale: LEAD-100's "done" note, because the lead was reopened the same day. Its evidence codes are carried in the reopening's status_note.
  - Left in place: 7 lead run reports, plus CASE-326 (a rerun record, not a status change), QUESTION-450 (the answers' argument), CLAIM-462 (corrects an earlier note), THEORY-1100 (title narrowed against the source) and THEORY-184 (argues the entry's kind and leaves QUESTION-058 open).
- **Classifier misses:** about 38 of 130. 26 "no-relation" notes argue a bearing, and 12 "status" notes are run reports, records or arguments rather than status changes. Lead run reports alone account for 7.

Edits per host: notes deleted, each from its heading to the next `## `; codes that were cited only in the deleted notes removed from `pattern-ok-file: retired-citations` directives (19 hosts, lines dropped when emptied); `status_note` inserted after `formerly`. No version or history changes. Codes in status notes are bare; the lead's `link --fix` renders them.

Points for the lead:
- THEORY-2623's Connections line says TERM-072 and CLAIM-430 are "parallels or background, noted on each". Those notes are now gone. The two bullets for THEORY-2623 can replace that line.
- No THEORY entry in this shard has a "## Parallels" section yet. Every bullet needs the section created.
- #94 and #95 (Carnap, LIT-2818) have two readings, THEORY-2004 and THEORY-2017. I assigned CLAIM-476 to THEORY-2004 and THEORY-259 to THEORY-2017 by content; check this.
- Krier (LIT-3580) has three readings. I assigned DISTINCTION-015 to THEORY-2548, and CLAIM-1641 and THEORY-835 to THEORY-2549, by content.

## Copy of sweep-out-b.txt

# Sweep b: THEORY bullets and log (upkeep-notes-sweep v1, ADR-tmpupk01)

## THEORY bullets for the readings' "## Parallels" sections

None of these THEORY entries has a "## Parallels" section yet. The lead adds one. "(no page in the note)" means the deleted note gave no page.

THEORY-2309 | - CLAIM-783: part 6's witness argument has the shape of Kleene's existential clause, since the entry, with trivial realizers of the tests it passes, realizes "some version passes them all". A parallel to a demonstrated result, not support (no page in the note).
THEORY-2310 | - CLAIM-783: a term that has A₁ and A₂ has A₁ ∧ A₂ and synthesizes all three (§4.6), as an entry witnesses its descriptors (part 6). Subtyping read as implication (§4.6) is part 1's shrinking seen from the other side. A parallel, no edge.
THEORY-2262 | - CLAIM-783: liquid-type constraints with a solution have a unique minimum solution (p. 166), because qualifiers true of every value reaching a point can be conjoined. That is part 6 said of types, and adding a qualifier only shrinks what a conjunction admits (p. 160), as in part 1. A parallel, no edge.
THEORY-2259 | - TERM-152: an ML type with its declared refinements is a layered specification in the term's sense. The declarations are stored specification, and their finiteness is what keeps checking decidable (p. 2). A parallel, no edge.
THEORY-2310 | - TERM-152: Polikarpova's strengthening returns {b | ν = x}, a description read off one realization (§6.4). Subsumption tests one specification against another by containment, "A <: B becomes A ⊃ B" (§4.6). Parallels, no edge.
THEORY-2308 | - TERM-152: a problem with many solutions is a partial specification of them, and an "inhaltslos" problem (p. 59) is one that no realization passes. How far a question is such a problem is weighed in ARG-245. A parallel, no edge.
THEORY-2260 | - TERM-134: once refinements are open to any intersection, inference becomes "most likely undecidable" (p. 2) and properties must be stated and checked. Read across: a predicate from a closed vocabulary can be read off an entry, while one from an open vocabulary has to be written. A parallel, no edge.
THEORY-2310 | - TERM-134: a type checker is a test in the term's sense. Coquand's checkExp returns a boolean (§9.1) on an input the judgment does not change (§1), and the checked type, "a requirement" (§4.4), is passed or failed without moving anything (CLAIM-1327). A parallel, no edge.
THEORY-2262 | - TERM-134: the descriptors that can be inferred are conjunctions from a finite qualifier set, closed under conjunction but not disjunction (p. 164). The remedy for a property the set cannot state is "to manually add more qualifiers" (p. 160), as the record adds a missing topic by decision. A parallel, no edge.
THEORY-2172 | - CLAIM-817: the paper's "generally limited role for any mechanism that necessarily produces power-law degree distributions" agrees with the claim's not saying that real heavy tails come from cumulative advantage. Its variations of attachment that produce no power law are the empirical side of the sublinear and superlinear cases. A parallel, no edge (no page in the note).
THEORY-2177 | - CLAIM-817: Yule's genera are killed pure-birth processes with new genera entering, so entry, the claim's second ingredient, is built in, in a non-network setting. Preferential attachment is never mentioned. A parallel, no edge (no page in the note).
THEORY-2313 | - THEORY-2050: deeper trained models behave like ridge or least squares rather than one gradient step, on autoregressive tasks with linear probes, and the Sherman–Morrison construction is realized as an actual layer, the mesa-layer. Neither paper's evidence on trained models is an exact identity. A parallel, consistent (no page in the note).
THEORY-2062 | - THEORY-2050: that account is a from-scratch case at the de novo end of this paper's spectrum: in-context learning of functions not seen in training. A parallel (no page in the note).
THEORY-2062 | - THEORY-2052: a from-scratch case at the de novo end of the spectrum this paper leaves open, where an outer loop provably yields in-context learning of unseen functions. A parallel (no page in the note).
THEORY-2581 | - LIT-571: the paper restates that paper's definition of social interaction, citing it ("see [11], p. 493", p. 443), and adds three explanatory roles for interaction: contextual, enabling and constitutive. Background.
THEORY-2574 | - LIT-571: carries participatory sense-making's programme into a diachronic account of constitution for social cognition, without citing that paper. Background (no page in the note).
THEORY-2185 | - THEORY-083: NC1 and NC2 are reproduced with ResNet-18 on relabelled CIFAR-10, on the coarse labels (§4, Fig. 3). What collapses is the variance ratio, and the residual keeps finer structure. Background, consistent, no relation.
THEORY-2189 | - THEORY-083: a last-hidden-layer intrinsic dimension of about 12 to 25 is compatible with collapse toward class means, but the paper does not measure collapse. A parallel, no relation (no page in the note).
THEORY-2168 | - ARG-148: unaveraged, critically slowed fluctuations push the optimum away from the transition, the opposite of CLAIM-814's readout noise. The study shows no bound on total capacity, so it does not bear on the argument's "redistribute, not raise" reading. Background and a contrast (no page in the note).
THEORY-2204 | - ARG-148: a classic case that tests on nonlinear tasks (delayed parity, random Boolean functions), marking the territory the argument says its case leaves untouched. It reports task-averaged performance only, with no total capacity. Background (no page in the note).
THEORY-2204 | - ARG-128: the companion of the 2004 edge-of-chaos work also cites Langton (1990), and it shows task-averaged readout performance near the order–chaos line, not a total capacity. So it neither strengthens nor weakens the bound the argument reads. Background (no page in the note).
THEORY-2623 | - TERM-072: for an individual, significance (educated intention) conditions what becomes perceptually available with the information held fixed (pp. 7–8), a parallel to sense 1's mutual conditioning. "Perspective" is not a term of the paper (p. 2). A parallel, no relation. [THEORY-2623's Connections already lists TERM-072 and CLAIM-430 as "parallels or background, noted on each", and that pointer now points at nothing. The lead can replace that line with this bullet and the next.]
THEORY-2623 | - CLAIM-430: guided participation is taking on a role before holding its norms (p. 12). Ember's Luo boys, a case known only through Rogoff, show an assigned role changing a disposition (pp. 11–12), but in individuals, not in an interaction between perspectives. A parallel, no relation.
THEORY-2589 | - TERM-072: a cortical area's qualitative expression depends on its place in "higher-order ... relations between mappings" (p. 146), a parallel to sense 1's mutual conditioning, but about which character an experience has, not about a perspective. The paper uses "perspective" only as a visual effect (p. 144). A parallel, no relation.
THEORY-2170 | - CLAIM-832: after one large step the feature covariance's bulk grows "longer tails", which the authors tie to earlier observations that heavier tails emerge after feature learning, shown "in this particular instance" only. Background, no relation (no page in the note).
THEORY-2171 | - CLAIM-832: a route to heavy-tailed weight spectra under SGD, Σ = H⁻¹FH⁻¹ with a power-law Hessian density near zero, which the authors call "purely schematic" and "highly heuristic". Background, no relation (no page in the note).
THEORY-2295 | - CLAIM-481: with Lorentzian frequencies of width Δ, coupling slows the collective mode, whose damping Δ − K/2 goes to zero at Kc = 2Δ (eq. 10). Coupling therefore separates time scales only near threshold, which is CLAIM-478's second half rather than this claim's splitting, and the result is consistent with coupling not separating time scales by itself. A parallel, no edge.
THEORY-2291 | - CLAIM-481: in hierarchically modular networks the gaps between time scales come from the Laplacian spectrum of the modular structure, which is the claim's mechanism for a Laplacian flow, and they explain which states appear in which layer. A parallel, no edge (no page in the note).
THEORY-2071 | - THEORY-967: in this paper, bracket-matching heads arise from natural text. In that account, a bracket corpus seeds heads that are later used for natural text. A parallel (no page in the note).
THEORY-2160 | - THEORY-967: the heads that later form the induction circuit begin to compose in LM2, "the foundations ... laid in advance of any measurable change in model outputs or attention patterns" (§6.2). That is groundwork before a visible change of role, which neither tests nor contradicts repurposing. A parallel, weak support at most.
THEORY-2174 | - SYNTHESIS-120: the measured spectrum (exponent 1.04 over ranks 11 to 500) and the smoothness bound, strict and on the tail only, behind CLAIM-848's table leave the synthesis's use of the participation ratio unaffected. Background (no page in the note).
THEORY-2187 | - TERM-057: SURD's unique and synergistic terms decompose the same kind of conditional predictive information the term measures. The paper benchmarks against conditional transfer entropy, which "may yield negative values" in its multivariate form, and its "leak" measures what the conditioning set misses. Background, no relation (no page in the note).
THEORY-2313 | - THEORY-1871: the mesa-layer, "a locally optimal fast weight programmer", places the delta rule between Hebbian fast weights and exact optimization, and the paper uses that account's DPFP features in its language-model runs. It offers no new test of the capacity clause. A parallel and an extension (no page in the note).
THEORY-2573 | - THEORY-725: Rust turns from List and Pettit's premise-based procedure to their precedent-based one, which sequences propositions "by temporal order" (p. 47), and calls the precedent-based procedure "more evolutionarily rudimentary" (fn 17). Nothing on robustness. Background, no relation.
THEORY-2624 | - CLAIM-491: the paper gives the same contrast as that claim's note of 2026-10-29, from Bacharach, but defines the team reasoner by profile selection and a change of the subject of intention. That reasoner need not "have a conception of the collective in any important sense" (§6, p. 214). Nothing on whose good either one aims at. Background.
THEORY-2148 | - NOTE-660: the source of the spiked covariance model that the analogy analysis borrows. The theorem is for complex Gaussian samples and the largest eigenvalue, while real data and several outliers are Baik and Silverstein's (LIT-2988). Background, no edge (no page in the note).
THEORY-2225 | - LIT-1702: future self-continuity, measured first by six items and then by the overlapping-circles item for one's self 25 years on, correlates with responsibility for future generations at r = .21 across ten studies, and manipulating it does not reliably raise that responsibility. The source of a construct used there, no edge (no page in the note).
THEORY-2222 | - CLAIM-355: Metzinger's "unit of identification" (pp. 56–57) and his proposal to build systems with none, or with only a non-egoic one, treat the self-model as something that can be designed away, as the claim does. He also takes it to matter for whether there is suffering at all, which the claim leaves open. An earlier, design-oriented use, no edge.
THEORY-2181 | - NOTE-678: the Krapivsky side of the master-equation treatment of growing networks that the note cites. Background, no edge (no page in the note).
THEORY-2184 | - NOTE-678: frames geometric and optimisation models as generating linear preferential attachment, a rival framing of the record's hyperbolic route, which is recorded on THEORY-188. Background, no edge (no page in the note).
THEORY-2191 | - CLAIM-774: analytic influence is computed in the same two-layer linear network under gradient flow, through each mode's time-dependent strength. Under the claim's spectral-norm descent the modes' timing would change, and so would the timing of their influence peaks, but the paper considers no other optimizer. Background (no page in the note).
THEORY-2185 | - NOTE-774: under coarse labels the input's fine structure survives collapse in ResNet and DenseNet but not in VGG: the empirical, feature-learning counterpart of the note's question of how the data affects collapse. A parallel, no relation (no page in the note).
THEORY-2189 | - NOTE-789: §4 links the result to Chung, Lee and Sompolinsky's manifold capacity, the apparatus the note applies to language models. Dimension there is measured by TwoNN, not by participation ratio (TERM-136 keeps the two apart). A parallel, no relation.
THEORY-2548 | - DISTINCTION-015: Krier works with two of the four quantities: what an agent can do, and the permissions it holds, which POLA narrows to "the exact set of tasks at hand" (p.18). His "broad ambient authority" (p.23) is a case of reach exceeding what the task needed. He does not separate authorized from legitimate jurisdiction. A parallel, no edge.
THEORY-2549 | - CLAIM-1641: "system safety should not have to depend on the benevolence of individual agents" (p.8) is near the claim's point that a model's disposition does not settle the organization's correctability. Krier locates correction in harness, monitors and institutional checks, without the claim's separate stages. A parallel, no edge.
THEORY-2549 | - THEORY-835: Krier cites Bommasani et al. on monoculture's "correlated blind spots and biases" (p.12). That reading's result, that each party can prefer a shared ranking which leaves all worse off, cuts against his reliance on clients to "multi-home, diversify model providers" (p.13). A parallel, no edge.
THEORY-2685 | - CLAIM-428: Koija's herds depended on Loisaba's grasslands. That dependence was organized first as a partnership, then, as the partnership's income went into cattle, as conflict: "its resolution formed a basis for the development of further conflict" (Results, "Grazing Conflict in Loisaba and Koija"). Payoff coupling did not settle the organization, though the paper neither frames nor measures it so. A parallel case.
THEORY-2193 | - CASE-302: merged prototypes are where the anti-symmetric directions go soft at βc, a merge of mechanisms of a kind. The paper computes no local coefficient, so the case's 3/4 at its merge stratum has no counterpart. Background (no page in the note).
THEORY-2193 | - LIT-2037: the paper cites the review for the Kramers form of escape time and fits that form against a power law in weight decay. The Kramers fit loses (ΔAIC = +19.3), and the escape is read as drift-dominated rather than activated (App. C). Background.
THEORY-2193 | - THEORY-1370: the paper rejects an Eyring–Kramers form for grokking's escape on six points (App. C) and reads the escape as drift-dominated, a tilt added by hand, so it never enters the small-noise regime that reading is about. Background.
THEORY-2219 | - LIT-1465: sorts 136 loot-box features by the problem they cause players, as the literature reports it, where that work sorts addictive design features by the learning mechanism they engage. The review does not cite it. A rival taxonomy, no edge (no page in the note).
THEORY-2562 | - THEORY-1837: of the workplace, niches habituated into identity, so that "self-exploitation might then unfold smoothly and with a smile" (The socially invaded mind I). Slaby locates the mechanism in a domain's designed affective arrangement, where Han locates it in the absence of an external instance. A parallel, no relation.
THEORY-2262 | - TERM-154: with no calls, the neg example gets the strongest description the qualifiers can state, true of no argument ever given, "useless but sound" (p. 167). A description with nothing to witness it can be as strong as the vocabulary allows, which the term's witness rules out. A parallel from the other side, no edge.
THEORY-2307 | - THEORY-1142: draws the line CLAIM-949 draws between model-theoretic and proof-relevant specification, from the other side: "We will avoid keeping form and meaning (content) apart" (p. 3). A contrast, no edge.
THEORY-2672 | - CLAIM-300: Harman's closed inquiry is the claim's sufficiency in a mind: "it is no longer necessary to remember the reasons for the verdict, since the inquiry is now closed" (p. 50). Karen's withdrawn test report (pp. 33–35) is the lapse, whose cost, beliefs surviving their discredited evidence, Harman accepts. A parallel, no edge.
THEORY-2031 | - THEORY-080: Poole and colleagues' covariance maps are, in substance, the layerwise Gaussian-process kernel recursion. The identification is the reader's. A parallel (no page in the note).
THEORY-2009 | - THEORY-981: learned structure is located in the architecture's symmetry plus noise, not in the data's, and "the interplay between symmetries in data and invariant sets" is left open (p. 10). A parallel.
THEORY-2188 | - CLAIM-797: the Gibbs density with a cosine alignment potential is a von Mises–Fisher-like law of concentration of order 1/τ, on S¹ and S² in the experiments. The claim's concentration null is what such a bias has to beat in high dimension, which the paper does not address. Background, no relation (no page in the note).
THEORY-2077 | - THEORY-2015: in both papers, how pretraining leaves the weights, not the pretraining loss, ranks the model after fine-tuning: there through the initialization's scales, here through weight decay. The mechanisms are not shown to be the same. A parallel (no page in the note).
THEORY-2192 | - ARG-153: the entailment loss is purely angular, and a separate Busemann term does the radial work, added because the angular terms leave samples "biased towards internal classes". That is the argument's split between the angular part and the radial structure, made in practice. A parallel, no edge (no page in the note).
THEORY-2190 | - ARG-153: the aperture depends on the apex's radius (Eq. 11), and every cone holds only points farther out than its apex (CLAIM-860), which agrees that the cost of restriction is set by radius as well as by angle. Nothing on dimension (d = 128 throughout). A parallel, no edge.
THEORY-2179 | - THEORY-1348: self-organized criticality is one of that paper's candidate amplifiers of irruptions (§5.2.2), and it amplifies without direction: "A perturbation can lead to anything from a shift of a single pendulum to an avalanche" (p. 382), which fits that account's §5.2.3. Background, no edge.
THEORY-2681 | - CLAIM-621: Luhmann, read through Gonnet, has conflicts serve "la continuación de la comunicación" through "la utilización del no" (Luhmann 1998: 350). Communication reproduced by its contest is the claim's expression kept in circulation by communities using it against one another, generalized to any communication. A parallel.
THEORY-2004 | - CLAIM-476: possible cases are relative to a language system (§18A), and "the same sentence may have different meanings in different systems" (§15A). That is a formal precedent for one material yielding different objects under different apparatus, but not constitutive in Barad's sense, so it does not bear on what makes the claim more than CLAIM-469's operational facts. Background, not corroboration.
THEORY-2017 | - THEORY-259: Carnap states the problem a universal prior answers. What holds for every admissible measure leaves every value open (§59), there is "an overabundance" of functions (§47), and he chooses among them by adequacy and consequences (§110A), not by a universal measure. Background.
THEORY-2176 | - CLAIM-781: superstatistics rests on a separation of time scales, the inverse temperature changing on a scale "much larger than the relaxation time that the single cells need to reach local equilibrium" (p. 2). That is the claim's separation of rates between levels, in physics, with two levels and no tree. A parallel, no edge.
THEORY-2150 | - THEORY-2131: in §7, a lognormal of variance t averaged over an exponential distribution of t gives a power law ∝ x^(−1−√(2λ)). That is the account's structure with the roles moved, where Sozou averages exponentials over an exponential spread of hazards to get a hyperbola. Neither work draws the connection. A parallel, no edge.
THEORY-2267 | - CLAIM-711: the content-neutral regulations are standing rules set in advance, with triggers that delay what they catch and leave the rest alone (pp. 437–42), the shape the claim describes. They are justified by the deliberation they allow, not by interruptibility, and no test is reported. Background, not evidence.
THEORY-2678 | - CLAIM-1412: liveness is relative to declared entries and exits and conservative by construction: "A variable v is live at a node N if v could possibly be referenced in an expression subsequent to node N" (§6, p. 200). The only deletion the paper licenses is of a node that no entry reaches. Background.
THEORY-2318 | - CLAIM-754: an agent learns which targets to predict, 128 cumulants and discounts chosen only for their effect on one fixed main task, never pursued and never used to act. What a learner predicts can be learned, but this is not formulation of questions in the claim's inquiry-frontier sense. A parallel only (no page in the note).
THEORY-2147 | - THEORY-1344: First Contact scores an interface by the information from a command to the state Δ steps later, and names the choice of Δ as its primary limit. Empowerment carries the same choice of horizon, which CLAIM-787 reads as the level at which influence is judged. A parallel, not evidence (no page in the note).
THEORY-2578 | - THEORY-285: shorter search scanpaths in PTSD, which the authors read as a lowered detection threshold, not as withheld evidence. A contrast, not a test of the model (no page in the note).

## Log, line by line (# = line of the list)

Taken off, the reading already naming the host with the same judgement, so nothing moves:
#1 CLAIM-783 Freeman and Pfenning (THEORY-2259 "parallels CLAIM-783's result that descriptors cannot conflict"); #5 CLAIM-783 Martin-Löf (THEORY-2307); #57 THEORY-784 Crutchfield and Feldman (THEORY-2200 Connections); #67 THEORY-1938 (THEORY-2550); #68 THEORY-1978 (THEORY-2548); #69 THEORY-1793 (THEORY-2550); #88 QUESTION-045 (THEORY-2277); #89 QUESTION-562 (THEORY-2635); #110 THEORY-285, for THEORY-2593 and THEORY-2632 (bullet above for THEORY-2578); #111 THEORY-2560 (THEORY-2561); #113 THEORY-493 (THEORY-589 names it; the note was a fragment about SEP Mereology and said nothing of Finn, THEORY-1711); #98 CLAIM-902 (no reading entry: the exchange's mapping is filed in CLAIM-1035, which names CLAIM-902 with the same reading).

Taken off with a bullet above: #2 3 4 7 9 10 11 12 13 14 16 17 18 19 20 23 24 25 26 27 28 33 34 37 38 39 40 47 48 49 51 52 55 58 59 60 61 62 63 64 65 66 70 71 72 73 74 76 77 78 79 81 82 83 84 85 86 87 90 91 93 94 95 99 100 102 103 105 109, plus #110 for THEORY-2578.

No-relation notes left in place:
- #6 CLAIM-783 Davies and Pfenning: marks a limit of part 6 (predicates on future changes are not witnessed).
- #8 TERM-152 Kleene: a word collision that the term needs to disambiguate ("realizer" against "realization").
- #15 CLAIM-817 Merton: qualifies the naming clause, with a correction made in place.
- #21, #22 CASE-323: a measurement warning on the case's design.
- #29, #30 QUESTION-552 Harman, Kildall: bear on the question; the readings carry `bears_on` (Harman answers items 2 and 3).
- #31, #32 QUESTION-604 Browne, Hurley: bear on the question (`bears_on`); Browne states the identification problem.
- #35, #36 CLAIM-1389 Weiser, Pfenning and Platzer: "supports and qualifies", a qualification of the table.
- #50 QUESTION-598: carries a correction to what the record said of LIT-3732.
- #53 NOTE-436: a caution on an equation the note draws.
- #54 LIT-559: a test of one of its constructs (integrated against identified regulation).
- #56 NOTE-1278: a qualification.
- #75 CLAIM-492: supplies the kind of criterion the claim asks for, and concern does not follow it, which is a bearing.
- #80 CLAIM-820: supports clause 3.
- #92 CLAIM-739: argues on the claim's grounds (Darwall has one ground, against the claim's plurality) and updates its "three unread grounds".
- #96 CLAIM-1358: a rival reading, a limit on the claim's class.
- #97 CLAIM-342: a qualification that narrows the sufficiency for reused evidence.
- #101 THEORY-108: supports the reading's preference.
- #104 THEORY-2573: a conflict that is only reconciled by distinguishing the questions.
- #106 LIT-202: supports and situates, with a caution.
- #107 THEORY-163: an open question (SAE width against naming complexity).
- #108 THEORY-2419: an open question for the owner (rivals or not).
- #112 THEORY-1653: evidence against the paper's motivating link.

Status notes taken off, with the reason written as status_note: #42 LEAD-100 (reopened, status Open); #44 LEAD-109; #46 LEAD-104 (keeps "CASE-364 not rerun"); #117 LEAD-095; #119 LEAD-080; #121 LEAD-288; #124 CLAIM-106; #125 CLAIM-347; #128 THEORY-1102; #130 THEORY-1106.
Status note taken off as stale: #41 LEAD-100 "done". The lead was reopened the same day, so the reason was dropped with the note. Its evidence (TERM-150, CLAIM-944, CASE-361) is named in the new status_note. #42 had said "the closing note above stands as the record of the work done"; the lead run report of 2026-11-22 on LEAD-100 stays and holds that work.

Status notes left in place:
- Lead run reports: #43 LEAD-109, #45 LEAD-104, #114 LEAD-067, #115 LEAD-041, #116 LEAD-164, #118 LEAD-140, #120 LEAD-138.
- #122 CASE-326: a rerun record, not a status change ("No status change"). The classifier's guess was wrong.
- #123 QUESTION-450: carries the answers' argument.
- #126 CLAIM-462: a correction of an earlier note. Better fixed by editing that note, which is outside this brief.
- #127 THEORY-1100: carries the title's narrowing against the review (a correction made).
- #129 THEORY-184: argues why the entry stays a THEORY and leaves QUESTION-058 open.

Directive edits (pattern-ok-file: retired-citations), removing codes that were cited only in the deleted notes:
CLAIM-783 (THEORY-2309 and THEORY-2310 lines removed); TERM-152 (THEORY-2310); TERM-134 (THEORY-2310, CLAIM-1327); CLAIM-817 (THEORY-2172); THEORY-083 (THEORY-2189); ARG-148 (ARG-163); CLAIM-481 (THEORY-2291); SYNTHESIS-120 (ARG-169, THEORY-2174); TERM-057 (THEORY-2187); THEORY-784 (THEORY-2200); CLAIM-774 (THEORY-2191); NOTE-789 (THEORY-2189); CASE-302, LIT-2037 and THEORY-1370 (THEORY-2193); CLAIM-300 (THEORY-2672); CLAIM-797 (THEORY-2188); ARG-153 (THEORY-2192, CLAIM-860); THEORY-1348 (THEORY-2179); CLAIM-902 (CLAIM-1035, CASE-344); THEORY-2131 (THEORY-2150). Directives that sat inside deleted notes went with them.

## For the retro

- **Went right:** a small extractor printed each note whole, the reading THEORY behind it (via `source:` and the NOTE's `paper:`), and whether that THEORY already names the host. That let 130 notes be judged in a few passes, and the edits ran as one scripted pass with a dry run first. The citation recount before and after deletion made the directive cleanup mechanical: only codes that became uncited were dropped.
- **Went wrong / friction:** the classifier's "no-relation" label keys on heading phrases ("no edge", "no relation"), and more than a fifth of those notes argue a bearing anyway ("supports and qualifies", "a caution", "a correction"). Its "status" label catches lead run reports ("carried out"), which the brief says to keep. Upstream, a run report heading could be kept from matching the status classifier at all.
- **Theory held that turned out wrong:** I expected the reading THEORYs to have a "## Parallels" section to receive bullets. None in this shard does. Several readings record parallels under "Connections" or "Bearing" instead, and THEORY-2623 defers to the host notes ("noted on each"), so deleting the notes leaves a dangling pointer. I found this by grepping each candidate THEORY for the host code. A sweep that moves judgements onto readings should check for pointers back to the notes it deletes.
- **Unclear in the brief:** the brief says what to do when a reading has no THEORY (use its NOTE), but not when a "reading" is an exchange with no reading entry (#98). I treated the entry the mapping was filed in (CLAIM-1035) as the carrier.

## FILES (edited in the tree)

- record/arguments.d/ARG-128.md
- record/arguments.d/ARG-148.md
- record/arguments.d/ARG-153.md
- record/cases.d/CASE-302.md
- record/claims.d/CLAIM-106.md
- record/claims.d/CLAIM-1412.md
- record/claims.d/CLAIM-1641.md
- record/claims.d/CLAIM-300.md
- record/claims.d/CLAIM-347.md
- record/claims.d/CLAIM-355.md
- record/claims.d/CLAIM-428.md
- record/claims.d/CLAIM-430.md
- record/claims.d/CLAIM-476.md
- record/claims.d/CLAIM-481.md
- record/claims.d/CLAIM-491.md
- record/claims.d/CLAIM-621.md
- record/claims.d/CLAIM-711.md
- record/claims.d/CLAIM-754.md
- record/claims.d/CLAIM-774.md
- record/claims.d/CLAIM-781.md
- record/claims.d/CLAIM-783.md
- record/claims.d/CLAIM-797.md
- record/claims.d/CLAIM-817.md
- record/claims.d/CLAIM-832.md
- record/claims.d/CLAIM-902.md
- record/distinctions.d/DISTINCTION-015.md
- record/leads.d/LEAD-080.md
- record/leads.d/LEAD-095.md
- record/leads.d/LEAD-100.md
- record/leads.d/LEAD-104.md
- record/leads.d/LEAD-109.md
- record/leads.d/LEAD-288.md
- record/literature.d/LIT-1465.md
- record/literature.d/LIT-1702.md
- record/literature.d/LIT-2037.md
- record/literature.d/LIT-571.md
- record/notes.d/NOTE-660.md
- record/notes.d/NOTE-678.md
- record/notes.d/NOTE-774.md
- record/notes.d/NOTE-789.md
- record/questions.d/QUESTION-045.md
- record/questions.d/QUESTION-562.md
- record/syntheses.d/SYNTHESIS-120.md
- record/terms.d/TERM-057.md
- record/terms.d/TERM-072.md
- record/terms.d/TERM-134.md
- record/terms.d/TERM-152.md
- record/terms.d/TERM-154.md
- record/theory.d/THEORY-080.md
- record/theory.d/THEORY-083.md
- record/theory.d/THEORY-1102.md
- record/theory.d/THEORY-1106.md
- record/theory.d/THEORY-1142.md
- record/theory.d/THEORY-1344.md
- record/theory.d/THEORY-1348.md
- record/theory.d/THEORY-1370.md
- record/theory.d/THEORY-1793.md
- record/theory.d/THEORY-1837.md
- record/theory.d/THEORY-1871.md
- record/theory.d/THEORY-1938.md
- record/theory.d/THEORY-1978.md
- record/theory.d/THEORY-2015.md
- record/theory.d/THEORY-2050.md
- record/theory.d/THEORY-2052.md
- record/theory.d/THEORY-2131.md
- record/theory.d/THEORY-2560.md
- record/theory.d/THEORY-259.md
- record/theory.d/THEORY-285.md
- record/theory.d/THEORY-493.md
- record/theory.d/THEORY-725.md
- record/theory.d/THEORY-784.md
- record/theory.d/THEORY-835.md
- record/theory.d/THEORY-967.md
- record/theory.d/THEORY-981.md
