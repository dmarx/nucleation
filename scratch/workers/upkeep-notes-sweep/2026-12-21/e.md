# Upkeep notes sweep, shard e (2026-12-21)

Brief: upkeep-notes-sweep v1, applying ADR-tmpupk01. Tree: /home/user/nucleation
(branch claude/upkeep-study), nothing staged or committed there, no luria
command run. List: 129 notes on 73 hosts that were edited, plus hosts left
untouched.

## Counts

| kind (classifier's guess) | on list | taken off | left |
|---|---|---|---|
| no-relation | 103 | 73 | 30 |
| status | 26 | 12 | 14 |

- Status notes whose reason went to `status_note`: 12 (11 written new, 1
  appended: ARG-022, whose existing note lacked the conclusion).
- No-relation notes taken off: 73, giving 72 THEORY bullets (some notes named
  more than one reading). For 4 the reading already named the host with the
  same judgement, so nothing moves: TERM-088, NOTE-1372, CLAIM-1815, THEORY-458.
- `pattern-ok-file: retired-citations` directives trimmed on 13 hosts (11 lines
  removed whole, 1 code dropped from a two-code line, THEORY-162's line of two
  removed). Directives inside deleted notes (THEORY-1094, CLAIM-675) went with
  them.
- No `version` bump, no `history` item, no status changed.

## Why notes were left

- no-relation (30): the body argues a bearing despite the heading
  ("qualifies", "supports", "a caution", "a weaker bearing", "confirms the
  premise", "the conjecture proved", "a line borne out"), or raises an
  objection ("a rival ground", "contradicts the frame"), or gives a LEAD's
  design something to use (LEAD-448's three notes), or checks the host's own
  citation or term (THEORY-359, CLAIM-804's Bak note). One left on a
  conflict: QUESTION-550's note says "background only", but THEORY-2575 holds
  `bears_on: QUESTION-550`. The lead should decide which is right.
- status (14): 7 are lead run reports ("carried out"). 3 carry evidence or a
  correction the prose needs (CLAIM-405, THEORY-333, CLAIM-115). 1 was
  misclassified, a rerun check and no status change (CASE-401). In 1 the
  host's prose points at the note (CLAIM-216, "the note below"). 1 is blocked
  by its directive: LEAD-199's note carries a `pattern-ok-block` for ADR-195
  (Proposed), and a front-matter `status_note` cannot carry that, so moving
  the reason would leave a citation unacknowledged.

## Things the lead should check

- The status_notes use bare codes. Existing ones in the tree carry link
  targets, so `link --fix` will rewrite these.
- LEAD-066's new status_note cites ADR-195 (Proposed) with no
  acknowledgement. The deleted note cited it the same way, so the lint
  state should not change, but I have not run lint to confirm.
- In CLAIM-850, the Bak note referred to the Dambre note as "the note
  above". Both are off, so nothing dangles.

## Files edited (73)

record/arguments.d/ARG-022.md
record/cases.d/CASE-098.md
record/cases.d/CASE-428.md
record/claims.d/CLAIM-030.md
record/claims.d/CLAIM-1368.md
record/claims.d/CLAIM-1420.md
record/claims.d/CLAIM-1815.md
record/claims.d/CLAIM-195.md
record/claims.d/CLAIM-284.md
record/claims.d/CLAIM-323.md
record/claims.d/CLAIM-402.md
record/claims.d/CLAIM-405.md
record/claims.d/CLAIM-408.md
record/claims.d/CLAIM-602.md
record/claims.d/CLAIM-603.md
record/claims.d/CLAIM-675.md
record/claims.d/CLAIM-702.md
record/claims.d/CLAIM-775.md
record/claims.d/CLAIM-804.md
record/claims.d/CLAIM-806.md
record/claims.d/CLAIM-809.md
record/claims.d/CLAIM-850.md
record/leads.d/LEAD-018.md
record/leads.d/LEAD-049.md
record/leads.d/LEAD-061.md
record/leads.d/LEAD-066.md
record/leads.d/LEAD-075.md
record/leads.d/LEAD-156.md
record/leads.d/LEAD-168.md
record/leads.d/LEAD-196.md
record/leads.d/LEAD-289.md
record/literature.d/LIT-1721.md
record/literature.d/LIT-2421.md
record/literature.d/LIT-864.md
record/notes.d/NOTE-1372.md
record/notes.d/NOTE-1515.md
record/notes.d/NOTE-566.md
record/questions.d/QUESTION-118.md
record/questions.d/QUESTION-164.md
record/questions.d/QUESTION-236.md
record/questions.d/QUESTION-512.md
record/questions.d/QUESTION-605.md
record/questions.d/QUESTION-607.md
record/syntheses.d/SYNTHESIS-073.md
record/terms.d/TERM-066.md
record/terms.d/TERM-088.md
record/theory.d/THEORY-087.md
record/theory.d/THEORY-1082.md
record/theory.d/THEORY-1094.md
record/theory.d/THEORY-1107.md
record/theory.d/THEORY-1139.md
record/theory.d/THEORY-1287.md
record/theory.d/THEORY-1353.md
record/theory.d/THEORY-137.md
record/theory.d/THEORY-161.md
record/theory.d/THEORY-162.md
record/theory.d/THEORY-186.md
record/theory.d/THEORY-209.md
record/theory.d/THEORY-2397.md
record/theory.d/THEORY-2404.md
record/theory.d/THEORY-2488.md
record/theory.d/THEORY-277.md
record/theory.d/THEORY-407.md
record/theory.d/THEORY-448.md
record/theory.d/THEORY-458.md
record/theory.d/THEORY-600.md
record/theory.d/THEORY-614.md
record/theory.d/THEORY-688.md
record/theory.d/THEORY-738.md
record/theory.d/THEORY-754.md
record/theory.d/THEORY-773.md
record/theory.d/THEORY-841.md
record/theory.d/THEORY-854.md

## Copy of {OUT} (/tmp/claude-0/s/891547216263/scratchpad/upkeep/sweep-out-e.txt)

# Sweep e: THEORY bullets and log (upkeep-notes-sweep v1, ADR-tmpupk01)

## THEORY bullets (for each reading's "## Parallels" section)

THEORY-2624 | - CLAIM-030: background. Petersson works within mental individualism and sets group agents aside (fn. 3, p. 201); the nearest contact is that a member's intention resting on expectations of the others' parts can miss the profile a team reasoner selects (§3, p. 205).
THEORY-2576 | - CLAIM-030: not an objection, though the exchange "Susan Hurley Themes" (A3) offered it as one. Browne's "team" is each member's reasoning from the team's payoffs (pp. 188-189), and the paper says nothing of organized wholes or of what fixes a whole's operative intention; ARG-308 files the route as Rejected and CLAIM-1965 holds A's objection.
THEORY-1838 | - CLAIM-030: a point of contact, not evidence. The technium's tendencies "outside of our wants", from self-reinforcing feedback, apply the claim's thesis to technology by analogy and assertion.
THEORY-1858 | - CLAIM-030: Lanier's treatment of that attribution to technology as dogma is an objection to the application to technology, not to the claim.
THEORY-1864 | - CLAIM-030: consistent, asserted. Ellul's autonomy of the technical system, in which "particular choices no longer have much significance", agrees with the claim without arguing it.
THEORY-2584 | - CLAIM-030: a parallel. Lower-level rationality "may coexist with, or even explain, higher-level irrationality (or rationality)" (p. 164): the gap between levels, not a whole's operative intention. Colman's reply (Response R8, LIT-3859) runs parallel to the claim's grounds THEORY-127 and THEORY-725 for preferences: by Arrow's theorem "there can be no rational collective agency implementing the preferences of a group".
THEORY-2584 | - QUESTION-605: background. Collective action "would require mindreading, not just smart behavior-reading" (p. 165); the paper asks what mind-reading is needed for, not where it comes from.
THEORY-2573 | - QUESTION-607: a parallel. The norms a system is sensitive to "are a function of what it has done in the past under similar circumstances" (p. 42), and for a group an earlier accepted attitude settles a present conflict (p. 48): history working as precedent, asserted, with no observation that would tell constitution from production.
THEORY-2573 | - THEORY-2488: a parallel. Rust also keeps a system's own maintenance (operational closure) apart from its being a source of activity (interactional asymmetry), notes that autocatalytic sets meet both and are not agents (pp. 33-35), and grounds agents' norms in the closed organization.
THEORY-2589 | - QUESTION-607: a parallel on the production horn, for qualities. The rerouting that changes an experience's character "may well also induce changes in neural properties at a given locus" (p. 161), so present traces carry the history; the goggle wearer with no aftereffect (n. 22, p. 163) holds two learned patterns at once.
THEORY-2626 | - QUESTION-607: poses the question without answering it. Footnote 14 (p. 71): external mechanisms of integration might support unified consciousness for an acallosal dependent on them since infancy but not for a recent commissurotomy patient; whether the history constitutes the unity is left open.
THEORY-2571 | - QUESTION-605: background, reported second-hand. Level-2 perspective-taking arising spontaneously with a co-present partner though "the actions of the other agent were always irrelevant" (p. 13, Elekes et al. 2016), and alignment by forward models (p. 18); neither addresses development.
THEORY-2179 | - CLAIM-850: background. The critical state of "minimally stable" clusters that have stopped percolating (p. 382) is spatially extended and critical, not the marginal stability of one fixed point; the conjecture that SOC underlies turbulence (p. 381) runs criticality and cascade together without argument.
THEORY-2179 | - CLAIM-809: background, by contrast of senses. The pile stops when "the network of minimally stable states has been broken down" (p. 382): a spatial percolation threshold of many marginally stable sites, not the scalar map's marginal stability at a → 1 in the bullet "Marginal stability is not criticality".
THEORY-2158 | - CLAIM-850: a contrast. The reservoirs' "edge of stability", the loss of linear stability of a fixed point (spectral radius 1), is marginal stability, neither chaos nor criticality in the claim's senses; the reading's bearing on computation is filed on CLAIM-809.
THEORY-2178 | - CLAIM-402: a parallel. The Matthew effect as "a special application of the self-fulfilling prophecy" (p. 61), standing drawing the credit that confirms it, "a self-confirming process" (p. 62): a category whose use produces its confirming regularities, in recognition.
THEORY-2178 | - CLAIM-702: a parallel. Credit allocated by standing rather than contribution (p. 58), most of all in collaborations, is the misallocation the claim gives in organizational form; Merton's evidence is laureates' testimony.
THEORY-2070 | - CLAIM-402: a parallel. A link to a subreddit that does not yet exist is a name whose use can bring about its referent, and links to existing subreddits are as often reactive as proactive, so a measure built from links is endogenous in the claim's way.
THEORY-2070 | - THEORY-854: a parallel. Self-fulfilling reference on Reddit: naming a community that does not exist is sometimes followed by its creation.
THEORY-2549 | - THEORY-137: an analogy. "Ontological metaphors … end up significantly shaping our perceptions, and as a result, our actions" (p. 2), so creature and singleton frames push policy toward centralization (p. 3); both make a description's effect on what is built part of its assessment.
THEORY-2549 | - CLAIM-1420: a parallel in another domain. A "monoculture … of base models will share correlated blind spots" (p. 12), and several lineages can "cross-examine outputs" (p. 13); the claim's mechanism supports the argument, which gives no evidence on rankings.
THEORY-2549 | - THEORY-2404: a parallel. Endorses the control agenda by name, agents separated from "monitoring or adversarial auditor agents" (p. 22), on a CAIS ground, "an inability to read minds" (p. 8), not a subverting model; cites that "monitoring can degrade sharply when a monitor recognizes its own model's outputs" (p. 22).
THEORY-2549 | - THEORY-2397: a parallel. Works in the many-to-many case without naming it: "system safety should not have to depend on the benevolence of individual agents" (p. 8); no account of delegation's comprehension, instruction and control, and the remedy is protocol and attestation (p. 24).
THEORY-2549 | - THEORY-841: background Krier leans on. "Hayekian local knowledge" among the limits on centralizing information (p. 12), agoric systems "partly inspired by Hayek" (p. 3); he cites Hayek 1944 and 1948, not the 1945 essay, and his use agrees with it.
THEORY-2550 | - CASE-428: a contrast. Krier's reassurance that fitness criteria are "mediated by many layers of human approval, consumer demand, and legal liability" (p. 17) meets a case, as A reports it and unverified, of demand engineered (CLAIM-1430's third rung): a question for the premise, not a finding against it.
THEORY-2216 | - THEORY-137: a parallel. Recognizing a corporate group as a moral agent decided by what the recognition does (pp. 906-907), and a new group that "must first demonstrate that it will be morally reliable" (p. 910): a normative version of regulative attribution, offered as proposal, not description.
THEORY-2044 | - CLAIM-408: a parallel. The sign of the coupling selects synchrony or anti-synchrony, and oscillator death as a transition state "does not exist except when γ = 0" (§3.3): differentiation by sign, not by a bifurcation of basins.
THEORY-2044 | - THEORY-773: background. The partial contraction this account finds insufficient is Wang and Slotine's construction, and they grant "the overall system itself in general is not contracting" (p. 7); nothing bears on the O(ε) bounds.
THEORY-2193 | - CLAIM-408: a parallel in another domain. The probe obeys the same pitchfork normal form, ε̇ = (β − βc)ε − αε³ plus noise, the symmetric state losing stability as β crosses βc.
THEORY-2193 | - LIT-864: background. Yang cites the work's saddle-to-saddle plateaus as "reminiscent" of the lag between the probe's crossing and the visible split; no link is derived.
THEORY-2572 | - LIT-1721: a parallel. Both use the socially extended mind against an internalist account, León through second-wave integrationist criteria, Petracca and Gallagher through the third wave (Sutton quoted, p. 5); neither cites the other.
THEORY-2565 | - LIT-1721: a parallel. Both set interpersonal, non-substitutable relations against an impersonal model, León's mutual individualization against Gallagher and Petracca's relational trust (Nelson quoted, p. 14); neither cites the other.
THEORY-2565 | - TERM-066: background. The rating agencies' high ratings came from "organizational imbalances" and "an inadequate evaluation model" (p. 18): misplaced reliance on an evaluator, not evaluation driven by the party evaluated; no sense of capture is said to apply.
THEORY-2009 | - THEORY-209: a parallel. Stochastic collapse is defined as the divergence of the partition function of this account's modified loss (fn. 11).
THEORY-2009 | - QUESTION-164: a parallel. Noise-driven attraction toward symmetry-induced sets is shown for permutation and sign symmetries; the rescaling case the question asks about is not theirs.
THEORY-2009 | - THEORY-186: background. Extends deep linear analysis to stochastic gradient flow, where collapse keeps weak noisy singular modes from being learned (§6).
THEORY-2161 | - THEORY-209: a parallel. SGD noise kicks iterates up a steep valley's walls, aligning the gradient with the Hessian's top subspace while the loss falls along the floor, gone under full-batch descent: noise shaping motion across curvature, before convergence and with no claim about diffusion.
THEORY-2186 | - CLAIM-804: a parallel. A cascade of detectability thresholds run in depth rather than rank (the outlier-giving spikes shrink layer by layer, Iℓ ⊆ Iℓ−1); no power law in rank, so nothing on the claim's count.
THEORY-2665 | - CLAIM-1368: a parallel to the loop. "The information retrieved becomes more retrievable in the future, and other information can become less retrievable" (p. 37); called adaptive on the assumption that disuse tracks replacement, with no guard for disuse the loop itself causes.
THEORY-2276 | - CLAIM-405: an illustration. Whether a population settles onto a low-dimensional state depends on the metric (yes in the frequency-weighted metric, no for the distribution itself); once the metric is fixed the verdict is settled and could have been false, as the claim says of a fixed criterion.
THEORY-2187 | - SYNTHESIS-073: background, consistent. SURD is a predictive quantity relative to an information set, its leak an explicit measure of what the set lacks; the leak gives no interventional reading.
THEORY-2187 | - THEORY-754: background. Its variables, volume-averaged interscale fluxes of filtered fields, are the kind this account bounds; it measures prediction among the fluxes, not the flux.
THEORY-2564 | - THEORY-1287: a parallel. Boundaries assumed to "include all its components" ("Original formulation of mutual manipulability"), parthood a separate condition (fn. 1): the recast experiments show causal relevance and leave parthood given, the same gap; its report of LIT-1931 is secondhand.
THEORY-2668 | - LEAD-289: background. Collecting while the graph changes does not arise for a prototype that traces a fixed tree; it would once a worklist is acted on while filing continues (LEAD-315).
THEORY-2214 | - NOTE-1515: a parallel. Beneficence frustration correlates .81 with competence frustration, "noteworthy given that the items … don't have much content overlap" (p. 124): need measures that do not separate.
THEORY-2215 | - NOTE-566: a parallel. Asks how much fan commitment survives a club decision fans oppose, Hirschman's loyalty question uncited, and measures no voice, so cannot say whether opposing fans would stay and object.
THEORY-2185 | - QUESTION-512: background, through CLAIM-800. No cones; its coarse-label experiments show a collapse measure saturating while finer distinctions stay decodable, which is why a cone measure needs an independent decodability check.
THEORY-2685 | - CASE-098: a parallel. Claims grounded in the Anglo-Maasai treaties of 1904 and 1911 carried into the 2015-2017 invasions ("the Anglo-Maasai treaties had expired"; Results, "Conflicts that 'Resonate'"): an antagonism outliving its founding parties; the carrying is not traced.
THEORY-2219 | - LIT-2421: a parallel taxonomy. Its categories overlap the work's monetary and temporal dark patterns (fear of missing out, in-game currency, time-limited offers) but are restricted to loot boxes and drawn from the literature, not from games.
THEORY-2562 | - CLAIM-602: background, at most a contrast. The harm runs through habituated affect, not capacity lost to substituted work; access that "quickly exceeds what an individual employee can reliably process" (The socially invaded mind II) is overload, not erosion.
THEORY-2310 | - THEORY-162: a parallel. The checking judgment is a test in Veltman's sense, passing or failing against the term it meets and changing nothing (§1, §9.1); for CLAIM-949's joining of performative update to typing the nearest counterpart is the programmer's annotation (§3.2).
THEORY-2262 | - THEORY-1094: a later use proposed. Cites this procedure as the route to better errors: "devise a notion of type counterexample" and, if infeasible, "lazily extract new qualifiers from the counterexample" (p. 169); proposed, not done.
THEORY-2031 | - THEORY-407: a parallel. The log of χ1 is related to the Lyapunov exponent of a mean-field average over products of random Jacobians at initialization, the i.i.d. random-product setting this account fits.
THEORY-2062 | - THEORY-614: a parallel. This account is a theory of the recognition end of the few-shot spectrum, with GPT-3's few-shot behaviour the phenomenon explained.
THEORY-2585 | - QUESTION-118: background. Patterns of practice "form out of the interactions of individuals over time" (p. 7), with no criterion of a practice's or collective's persistence.
THEORY-2077 | - QUESTION-236: background. The lazy, pretraining-dependent regime is fixed-feature transfer, optimal only when the fine-tuning task's features coincide with the pretrained ones; it does not settle the question.
THEORY-2072 | - QUESTION-236: background. Corollary 1 gives a mechanism of the question's shape, a label-collapsed structure capping transfer, without ResNet evidence.
THEORY-2072 | - THEORY-688: a parallel. A pre-training graph that fits the later task helps and one that does not hurts, relative to language-model pre-training; it compares organizations by performance, not cost.
THEORY-2172 | - CLAIM-806: background. The stretched exponential is favoured over the power law for 47% of network data sets (Table 1), not tied to sublinear attachment.
THEORY-2170 | - CLAIM-775: background. At the maximal-update step size, η = Θ(d), the bulk is reshaped, against finitely many spikes at Moniri and colleagues' smaller steps (LIT-3032): a parametrization allocating rates also sets the learned spectrum.
THEORY-2004 | - CLAIM-323: a parallel, not evidence. Comparative confirmation is defined, like Blackwell's order, by agreement across every admissible measure, with incomparability where they disagree (§§81-82).
THEORY-2004 | - THEORY-277: background. The choice of measure this account fixes by complexity is the one Carnap leaves to adequacy and consequences, after showing the common axioms leave every value open (§§47, 59, 110A).
THEORY-2004 | - THEORY-161: background. The logical probability m in the semantic entropy this account leaves outside its frameworks is the regular measure over state-descriptions (§55); its content is the class of excluded state-descriptions (§73, credited to Popper).
THEORY-2017 | - THEORY-600: background. Defining health is explication in Carnap's sense, and his requirements (clarity of the explicandum, similarity, exactness, fruitfulness, simplicity) are a ready set of criteria for this account's comparison; Carnap does not discuss health.
THEORY-2305 | - CLAIM-675: a parallel in learning theory, not evidence. A pretrained network and a function-preserving rescaling of it have the same capabilities now and different later learning under fine-tuning (CLAIM-1043); it concerns a learner's own training, not support given to a party.
THEORY-2686 | - CLAIM-195: a parallel. "Our identity judgements ultimately depend on our conceptualization of the world" (§2.2), and the method makes such choices "explicit" and checks their "logical consequences" without claiming them non-arbitrary, as the claim says of a claim's sameness.
THEORY-2618 | - CLAIM-603: a parallel, not evidence (the connection is the reader's). The material's energy and filaments are a one-way supply set at assembly, and when spent the activity ends with no turn to another source: the one-way supply the claim contrasts with reciprocity.
THEORY-2167 | - THEORY-087: a parallel. BIC and AIC are derived "in the limit of abundant, informative data" (§1), and the §5 case against the Jeffreys prior in sloppy models ("Scaling the metric g → M g has no effect at all") is that limit failing; no mention of singular learning theory.
THEORY-1713 | - THEORY-448: no bearing; ex vivo embryos are outside gestation.
THEORY-2162 | - THEORY-738: a parallel. Xu's suggested training origin for the unembedding's bottom band (after LIT-3011 and LIT-3013) is an implicit-geometry result of this account's family, odds among plausible next tokens staying finite while their separation grows in norm; untested by Xu.
THEORY-2066 | - THEORY-1353: a parallel. Both locate a loss of malleability late in Pythia-family training; Liu and colleagues' is behavioural, inferred from when specialized data is introduced, and confounded with the learning-rate schedule.
THEORY-2247 | - THEORY-1082: a parallel. The account's compatibility condition, phase around every cycle 0 mod 2π, is the linear, frustrated form of the nonlinear voltage law derived for the Kuramoto model on cell complexes, cycle sums of inverse sines equal to 2πz.

Nothing moves (the reading already names the host with the same judgement): TERM-088 (THEORY-2573 names it, the dynamical sense that cannot tell a closed group from one supplied from outside); NOTE-1372 (THEORY-2200: "Parallel to NOTE-1372"); CLAIM-1815 (THEORY-2550: "a parallel locating improvement outside the weights"); THEORY-458 (THEORY-2598: "consistent; layer 2 is the comparator of Frith's account").

## Log (list line | kind | verdict | reason)

1 CLAIM-030 Petersson | no-relation | off | background, no bearing
2 CLAIM-030 Browne | no-relation | off | argues no bearing; ARG-308 and CLAIM-1965 hold the objection
3 CLAIM-030 readings for the exchange | no-relation | off | three readings, contact/objection to application/consistent; directive THEORY-1838, THEORY-1858, THEORY-1864 removed
4 CLAIM-030 García-Godínez | no-relation | LEFT | a qualification: names where the claim's drift must be shown against a role-based rival
5 CLAIM-030 Hurley 2003 | no-relation | off | parallel
6 QUESTION-607 Rust | no-relation | off | parallel
7 QUESTION-607 Hurley and Noë | no-relation | off | parallel
8 QUESTION-607 Schönherr and Westra | no-relation | LEFT | argues bearing: supplies the shape of the observation the question asks for ("no edge" only means no field)
9 QUESTION-607 Hurley 1994 | no-relation | off | poses, does not answer
10 LEAD-448 Rust | no-relation | LEFT | gives the lead's design a case where it would bite
11 LEAD-448 Petersson | no-relation | LEFT | a ready-made matched-payoff contrast for the design
12 LEAD-448 Hurley 2003 | no-relation | LEFT | offers the design a candidate explanandum
13 CLAIM-850 Natschläger et al. | no-relation | LEFT | "Qualifies": a further mechanism
14 CLAIM-850 Bak, Tang, Wiesenfeld | no-relation | off | background; directive THEORY-2179 removed
15 CLAIM-850 Dambre et al. | no-relation | off | contrast, no bearing (14 referred to it as "the note above"; both off)
16 CLAIM-656 Radsch | no-relation | LEFT | qualifies / supports the premise
17 CLAIM-656 Gao, Lee, Murphy | no-relation | LEFT | supports step 2, bears on the defeater
18 CLAIM-656 Gauthier et al. | no-relation | LEFT | "consistent with the claims' selection picture": a bearing
19 QUESTION-605 Hurley 2003 | no-relation | off | background
20 QUESTION-605 Schönherr and Westra | no-relation | off | background
21 CLAIM-402 Merton | no-relation | off | parallel
22 CLAIM-402 Krohn and Weninger | no-relation | off | parallel
23 THEORY-137 Krier | no-relation | off | analogy
24 THEORY-137 Mulgan | no-relation | off | parallel
25 CLAIM-408 Wang and Slotine | no-relation | off | parallel
26 CLAIM-408 Yang | no-relation | off | parallel; directive THEORY-2193 removed
27 LIT-1721 Petracca and Gallagher | no-relation | off | parallel
28 LIT-1721 Gallagher and Petracca | no-relation | off | parallel
29 THEORY-209 Chen et al. | no-relation | off | parallel
30 THEORY-209 Song, Ahn, Yun | no-relation | off | parallel
31 CLAIM-804 Bak, Tang, Wiesenfeld | no-relation | LEFT | fixes what the claim's own contrast term means; "the contrast stands"
32 CLAIM-804 Wang, Wu, Fan | no-relation | off | parallel
33 CLAIM-1368 Bjork and Bjork | no-relation | off | parallel
34 CLAIM-1368 Yalnizyan-Carson and Richards | no-relation | LEFT | "Qualifies, by analogy"
35 CLAIM-803 readings filed in parallel | no-relation | LEFT | supports and contrasts: bearings
36 CLAIM-803 KPZ, Takeuchi and Sano | no-relation | LEFT | supports the claim (THEORY-2202 corroborates)
37 CLAIM-405 Ott and Antonsen | no-relation | off | illustration
38 CLAIM-405 promoted | status | LEFT | evidence weighed (questions pressed beside it, instances, CLAIM-387's case)
39 LEAD-061 carried out | status | LEFT | lead's run report
40 LEAD-061 done | status | off | status_note written
41 LEAD-066 carried out | status | LEFT | lead's run report
42 LEAD-066 done | status | off | status_note written
43 LEAD-049 carried out | status | LEFT | lead's run report
44 LEAD-049 done | status | off | status_note written
45 LEAD-075 carried out | status | LEFT | lead's run report
46 LEAD-075 done | status | off | status_note written
47 SYNTHESIS-073 Martínez-Sánchez | no-relation | off | background; directive THEORY-2187 removed
48 THEORY-754 Martínez-Sánchez | no-relation | off | background; directive THEORY-2187 removed
49 THEORY-1287 Gillett et al. | no-relation | off | parallel
50 TERM-088 Rust | no-relation | off | parallel; THEORY-2573 already names it, nothing moves
51 THEORY-2488 Rust | no-relation | off | parallel
52 LEAD-289 Dijkstra et al. | no-relation | off | background
53 NOTE-431 Howard, Gagné, Bureau | no-relation | LEFT | "A caution" on the note's correspondence
54 NOTE-1515 Martela and Ryan | no-relation | off | parallel
55 NOTE-566 Čater et al. | no-relation | off | parallel
56 NOTE-1372 Crutchfield and Feldman | no-relation | off | parallel; THEORY-2200 already names it; directive THEORY-2200 removed
57 NOTE-1259 Syropoulos et al. | no-relation | LEFT | "Bears on the offspring guess above"
58 NOTE-148 Mossio and Moreno, Bich et al. | no-relation | LEFT | partial answer; objection met only by assertion
59 THEORY-699 Metzinger | no-relation | LEFT | a rival ground (objection)
60 CLAIM-702 Merton | no-relation | off | parallel
61 NOTE-2237 Krapivsky et al. | no-relation | LEFT | "a line borne out": a bearing
62 QUESTION-512 Yang, Steinhardt, Hu | no-relation | off | background
63 CASE-428 Krier | no-relation | off | contrast; the question it raises is about the reading's premise, not the host
64 CLAIM-1420 Krier | no-relation | off | parallel
65 CLAIM-1815 Krier | no-relation | off | parallel; THEORY-2550 already names it, nothing moves
66 THEORY-2404 Krier | no-relation | off | parallel
67 THEORY-2397 Krier | no-relation | off | parallel
68 THEORY-841 Krier | no-relation | off | background
69 CASE-098 Pellis et al. | no-relation | off | parallel
70 THEORY-773 Wang and Slotine | no-relation | off | background
71 CLAIM-807 Yang | no-relation | LEFT | argues the claim's caveat holds there, and why it does not ground (ARG-190)
72 LIT-864 Yang | no-relation | off | background; directive THEORY-2193 removed
73 LIT-2421 Ivern and Carbonell | no-relation | off | parallel taxonomy
74 CASE-453 Jayshree et al. | no-relation | LEFT | draws lessons onto the case (how A's proposal failed; the paper's limit applies)
75 CLAIM-602 Slaby | no-relation | off | background
76 THEORY-162 Dunfield and Krishnaswami | no-relation | off | parallel; directive THEORY-2310, CLAIM-949 removed
77 THEORY-359 Anderson and Schooler | no-relation | LEFT | checks the host's citation and adds a condition it omits (ARG-330)
78 THEORY-1094 Rondon et al. | no-relation | off | later use proposed; its in-note directive went with it
79 TERM-066 Gallagher and Petracca | no-relation | off | background
80 QUESTION-550 Malmqvist | no-relation | LEFT | conflict: THEORY-2575 holds bears_on QUESTION-550 while the note says "background only"; the lead's call
81 THEORY-407 Poole et al. | no-relation | off | parallel
82 THEORY-614 Brown et al. | no-relation | off | parallel
83 QUESTION-164 Chen et al. | no-relation | off | parallel
84 THEORY-186 Chen et al. | no-relation | off | background
85 QUESTION-118 Kirchhoff and Kiverstein | no-relation | off | background
86 QUESTION-236 the pretraining works | no-relation | off | background, two readings
87 THEORY-458 Hurley 2008 | no-relation | off | consistent background; THEORY-2598 already names it, nothing moves
88 CLAIM-806 Broido and Clauset | no-relation | off | background; THEORY-2172 removed from a two-code directive
89 QUESTION-049 Mulgan | no-relation | LEFT | "A weaker bearing"
90 CLAIM-809 Bak, Tang, Wiesenfeld | no-relation | off | background by contrast of senses; directive THEORY-2179 removed
91 CLAIM-775 Dandi et al. | no-relation | off | background
92 THEORY-854 Krohn and Weninger | no-relation | off | parallel
93 CLAIM-323 Carnap | no-relation | off | parallel
94 THEORY-277 Carnap | no-relation | off | background
95 THEORY-161 Carnap | no-relation | off | background
96 CLAIM-675 Lippl and Lindsey | no-relation | off | parallel; in-note directive went with it
97 CLAIM-195 OntoClean | no-relation | off | parallel
98 CLAIM-1471 Keltner and Haidt | no-relation | LEFT | its warning applies to any function the claim attributes at an organization's level
99 CLAIM-442 Scarantino, Van Kleef | no-relation | LEFT | argues which reading of the claim the literature supports (CLAIM-1437 needs it)
100 CLAIM-603 Silverman et al. | no-relation | off | parallel; directive THEORY-2618 removed
101 THEORY-2427 Krier | no-relation | LEFT | "Contradicts the frame": objection
102 THEORY-087 Quinn et al. | no-relation | off | parallel; directive THEORY-2167 removed
103 CLAIM-604 Angeli et al. | no-relation | LEFT | argues a formal correspondence (the outage as a siphon's emptying)
104 CLAIM-522 Bourrat, scaffolding group | no-relation | LEFT | "Consistent with the claim", matching its wording, read for LEAD-176
105 LIT-1885 Gingrich et al. | no-relation | LEFT | proves the host's conjecture: a bearing
106 THEORY-448 Greely | no-relation | off | no bearing
107 THEORY-600 Carnap | no-relation | off | background
108 THEORY-688 McDermott et al. | no-relation | off | parallel
109 THEORY-1497 Harvey | no-relation | LEFT | "Confirms the premise"
110 THEORY-738 Xu | no-relation | off | parallel
111 THEORY-1353 Liu, Neubig, Xiong | no-relation | off | parallel
112 THEORY-1082 Bačić et al. | no-relation | off | parallel
113 LEAD-056 carried out | status | LEFT | lead's run report
114 LEAD-018 done | status | off | status_note written
115 LEAD-076 carried out | status | LEFT | lead's run report
116 LEAD-183 carried out | status | LEFT | lead's run report
117 LEAD-168 done | status | off | status_note written
118 LEAD-199 done | status | LEFT | its pattern-ok-block for ADR-195 (Proposed) cannot move to a front-matter status_note; moving the reason would leave the citation unacknowledged
119 LEAD-045 carried out | status | LEFT | lead's run report
120 LEAD-156 done | status | off | status_note written
121 LEAD-196 done | status | off | status_note written
122 CASE-401 rerun | status | LEFT | not a status change: a rerun check, evidence for the status review (misclassified)
123 ARG-022 rejected | status | off | the existing status_note lacked the conclusion; appended
124 CLAIM-284 promoted | status | off | status_note written
125 CLAIM-115 superseded | status | LEFT | reconciles the host's prose ("and is not superseded") with its status: a correction
126 CLAIM-216 promoted | status | LEFT | the host's "Where it stands" points to it ("the note below")
127 THEORY-1107 promoted | status | off | status_note written
128 THEORY-1139 promoted | status | off | status_note written
129 THEORY-333 promoted | status | LEFT | evidence weighed (each clause's numbers checked; promote_when moved to QUESTION-238)

## For the retro

- **Went right: reading every note before judging it.** I dumped all 129
  bodies to one file and read each one whole. The classifier's "no-relation"
  guess was wrong for 30 of 103, about the one in four the brief predicted.
  Most of the misses had a heading or tag saying "no edge" over a body that
  argued "qualifies" or "supports". A heading-only pass would have deleted
  argument.
- **Went right: deleting by script, with a before/after citation diff.** The
  script deleted the notes and took off a directive code only when the
  deletion itself left the code uncited. That kept stale codes that predate
  this run out of the edit, and it caught 13 directive changes I would have
  missed by eye.
- **Went wrong, and a workflow finding: a status_note cannot carry an
  acknowledgement.** LEAD-199's "done" note had its own `pattern-ok-block`
  for a Proposed code. Front matter cannot hold a block directive, so the
  move the brief asks for would have created a lint finding. The brief
  should say where the acknowledgement goes when the reason moves, or the
  config should let a status_note's citations lean on Proposed entries.
- **Theory that turned out wrong.** I assumed the readings' THEORY entries
  already had "## Parallels" sections to receive the bullets. None of the 62
  targets has one (I grepped), so the lead creates every section.
- **Judgement calls the lead may want to weigh.** Krier's three
  host-on-reading notes (CASE-428, CLAIM-1420, CLAIM-1815) say the host
  questions, supports or qualifies the reading. I took them off, because the
  judgement belongs on the reading. Bak, Tang and Wiesenfeld have three
  similar notes, and I split them: off on CLAIM-850 and CLAIM-809, left on
  CLAIM-804, where the note fixes the meaning of the claim's own contrast
  term.
