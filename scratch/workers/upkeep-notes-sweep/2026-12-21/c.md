# Sweep c: upkeep notes taken off their entries (brief upkeep-notes-sweep v1)

Run 2026-12-21, shard c, for ADR-tmpupk01. Tree: /home/user/nucleation
(branch claude/upkeep-study), nothing staged or committed there. List:
129 notes on 102 host files (103 guessed `no-relation`, 26 guessed
`status`). Each note was read whole before it was judged.

## Counts

- **no-relation, 103 listed.** 77 taken off: 67 with a bullet for the
  reading (70 bullets; QUESTION-511 and CLAIM-690 each name two readings,
  QUESTION-300's Law note two works), and 10 where the reading's THEORY
  already names the host with the same judgement, so nothing moves.
  26 left: argues a bearing (10), raises an objection, a disagreement,
  a limit or an open question (9), a correction (3), weighs the reading
  against the host's promote_when (2), carries a method for the lead's
  work (2).
- **status, 26 listed.** 17 taken off, each reason written as the host's
  `status_note` (no host had one; every host still had the status its
  note reported, so no reason was stale). 9 left: 5 lead run reports
  (four "carried out" notes and LEAD-501's only report), LEAD-163 (a run
  report misclassed as status; the host is still Open), CASE-315
  (misclassed: a rerun, the evidence a later promotion rests on, no status
  change), QUESTION-015 and CLAIM-118 (carry argument: what the answer is
  held on and what remains unchecked; the ruling on discarded test-time
  training).
- **Classifier misses I counted:** 6 of 26 status guesses (the four
  "carried out" run reports, LEAD-163, CASE-315) are not status notes
  under the brief; 26 of 103 no-relation guesses argue something the host
  uses. About one in four, as the brief warned.
- **Directives:** 19 retired-citations codes removed from the file
  directives of 16 hosts once the host no longer cited them; 15 of those
  lines lost every code and were removed whole, QUESTION-505's was
  shortened. 5 directives written inside notes went with their notes
  (TERM-153 ×2, CLAIM-758, LEAD-158, TERM-027). No `version` bump, no
  `history` item.
- **Files:** 76 host files edited; 26 listed hosts untouched (every note
  on them left).

## For the lead

1. **status_note citations with no acknowledgement.** The 17 new
   `status_note`s cite codes bare in front matter, among them Proposed
   entries (CLAIM-970, CLAIM-964, CLAIM-893, CLAIM-894, ARG-217,
   CLAIM-987, CLAIM-988, CLAIM-989, CLAIM-1992, CLAIM-1993, CLAIM-959,
   CLAIM-2001, ADR-195, THEORY-1229, THEORY-1223, THEORY-1215) and one
   Unfetched (LIT-1228). `retired-citations` is a report, not a failing
   lint (luria.yaml), but LEAD-158 lost the block directive that had
   acknowledged ARG-217 and CLAIM-987/988/989 with its note. The three
   THEORY hosts keep their file directives because the status_note now
   names the wider thesis. `link --fix` will render the bare codes.
2. **Choice of THEORY where one work has several.** LIT-4346 → THEORY-2687
   (identity, for THEORY-575); LIT-2818 → THEORY-2004 (logical
   probability, for CLAIM-593, CLAIM-128, THEORY-999); LIT-3580 →
   THEORY-2549 (the ecosystem account, for CLAIM-1443, THEORY-1782,
   THEORY-1747, THEORY-1350). Move a bullet if the other THEORY fits
   better.
3. **"No page in the note."** 21 bullets carry that tag: the dated note
   gave no locator and I did not read the reading's NOTE for one.
4. **Readings that are also hosts.** THEORY-2305 and THEORY-2148 lost a
   note in this sweep and also receive a bullet; the lead's edit to their
   Parallels sections is a second touch of the same file.
5. **LEAD-362's status_note** drops the note's "promotions and
   QUESTION-196's status are the owner's" (ADR-188: awaiting the owner is
   not a reason). LEAD-497's keeps "the choice between the two claims
   remains open", which is the lead's own remaining item.

## Toward classifying upkeep

What the 129 notes were, by what generated them:

- **A reader's check of each entry it was set beside** (most of the
  no-relation notes): a reading worker writes "dated notes on each"
  (NOTE-2315's own words) on every entry it checked, including those it
  found unrelated. The judgement is about the reading, so it belongs in
  the reading's Connections or Parallels. Upstream fix: the reading brief
  writes no-bearing and parallel verdicts in the reading, and a dated note
  on the host only when the host's argument changes.
- **Batch closings that write twice.** Every "done" note of 2026-12-09
  restates the reason its own history item of the same day gives. The
  closing pass wrote a history item and a dated note and no status_note.
  Upstream fix: the closing writes the status_note and nothing else
  (ADR-191).
- **Status-review promotions** (CLAIM-125, CLAIM-126, CLAIM-279, the three
  THEORYs): the review's reason written as a note. Same fix.
- **Not upkeep, though headed like it:** lead run reports ("carried out",
  "done in two readings"), reruns filed as evidence, and "no relation"
  notes whose bodies argue a bearing. A heading classifier cannot tell
  these apart; "no relation written" usually means only that no field was
  set.

## Copy of {OUT}

The THEORY bullets and the per-note log follow, as written to
/tmp/claude-0/s/891547216263/scratchpad/upkeep/sweep-out-c.txt.

### THEORY bullets for "## Parallels"

THEORY-2669 | - CLAIM-1403: Bacon, Cheng and Rajan price a collector by collection cost κ, frequency φ, mutation overhead µ and metadata space σ, τ = φκ + µ (§7, eq. 6); the claim prices a tier per entry, they price the policy that maintains tiers, which the claim's transition term only touches.
THEORY-2664 | - CLAIM-1403: every collection strategy trades space for detection work, "garbage collections are postponed so that garbage detection work is done less often" (§2.7, p. 16); deferring review trades detection work against carrying cost, which for the claim is attention in contexts that do not need the entry.
THEORY-2678 | - CLAIM-1403: Kildall displaces "the register containing the live expression with the largest distance to its occurrence" (§6, p. 201), a rule by when an item is next needed with every reload costing the same: the claim's case with constant recovery cost.
THEORY-2676 | - CLAIM-1403: Weiser weighs reusing earlier slicing work "at the expense of remembering the value of R for all slices" (p. 355): retention against reconstruction, named but not priced.
THEORY-2665 | - CLAIM-1403: retrieval noise is interference within the set of items a cue designates (p. 43), so an item's noise depends on its competitors, the non-independence the claim's caveat names; recovery is cheap for what is high in storage strength, "relearnable at an accelerated rate" (p. 49).
THEORY-2675 | - CLAIM-1427: coalescing merges a copy's source and target "only if these nodes do not interfere with each other" (§2, p. 99), a merge safe because no use tells the two apart.
THEORY-2676 | - CLAIM-1427: a slice is a condensation exact for one declared family of observations and no other, "there is no way to guarantee that a slice will fail to halt whenever the original program fails to halt" (footnote 1, p. 353), safety relative to a declared family as in the claim; the merging of slices within 30 statements (p. 356) is a lossy condensation with no such condition.
THEORY-2678 | - CLAIM-1427: common-subexpression pools are partitions into classes "known to have equivalent values" (§4, p. 198), and the meet keeps two expressions merged only if they agree on every path; no minimality result is stated.
THEORY-2260 | - TERM-153: types "may, but need not be carried at runtime" (p. 2) and ascriptions are erased (p. 7): the checking derivation is found and then discarded, a witness kept without its certificate.
THEORY-2308 | - TERM-153: logical and mathematical problems have "die spezielle Eigenschaft der Allgemeingültigkeit ihrer Lösungen" (p. 61), which is what a certificate is for; but Kolmogorov makes it a property of the domain, not a record kept with the solution.
THEORY-2665 | - CLAIM-758: background: "high retrieval strength is assumed to retard the accumulation of additional storage strength" (p. 43), and entrenched habits return under stress (p. 39), cases of strong prior learning raising the cost of updating; not the claim's signature, which needs the cost of a declared later acquisition to rise with continued stabilization.
THEORY-2305 | - CLAIM-758: pretraining always runs to convergence, so nothing on time course; but the scale of the weights after pretraining, which the pretraining objective does not see, decides whether fine-tuning can still pick out a sparse set of new or reused features (no page in the note; NOTE-2415).
THEORY-2674 | - CLAIM-758: a contrast: unit turnover protects a network against overfitting inside its training distribution, with an optimum, "low levels of neurogenesis may promote overfitting (i.e., memorization or no forgetting), high levels of neurogenesis may promote underfitting (i.e., forgetting)" (Discussion); the regularization picture the claim is kept apart from, not overconsolidation.
THEORY-2177 | - CLAIM-815: a contrast: a supercritical Galton–Watson process killed at a geometric generation gives P(X̄ = m) ∼ R(m)m^(−1−κ), κ = ln[(1 − p)^(−1)]/ln μ, with log-periodic R(m) (pp. 3–4); the exponent is a ratio of log-rates, unrelated to the critical 3/2 or the hitting-time identity the claim holds.
THEORY-2581 | - THEORY-582: background, a case of the inference the account says needs a further premise: from coupling in perceptual crossing they conclude the interaction "plays a constitutive role" (p. 445), constitution being "part of the processes that produce X" (p. 443), without saying what makes it part of a cognitive process rather than its cause, or mentioning the objection.
THEORY-2571 | - THEORY-582: a parallel by citation: the paper reports the charge that interactionism "amounts to a confusion of constitution and causation" (p. 6), the social-cognition counterpart of the coupling-constitution fallacy, without arguing it or citing Adams and Aizawa.
THEORY-2225 | - QUESTION-300: no direct bearing: identification with future generations is one route to concern, but the paper cannot say whether that concern is self-interested; efficacy toward future generations, a route with no self in it, predicts responsibility as strongly (r = .58) as identification (.54) (Table 5).
THEORY-2637 | - QUESTION-300: no direct bearing: concern for future people is moved by an argument with no self in it, but no measure of the self's extent was taken, so the paper cannot say the concern moved without one (no page in the note; NOTE-2485).
THEORY-2636 | - QUESTION-300: no direct bearing: continuity with one's own future self does not lead concern for future people over a year of panel waves, which says nothing on whether the concern is aimed at a self (no page in the note; NOTE-2494).
THEORY-2574 | - CLAIM-172: conceding that coupled dancers stay "ontologically distinct", the paper says only that the agents' activity co-constitutes "the ongoing and temporally extended act of dancing" (ms. p. 9): the claim's route, individuating a new system by a collective variable without parthood in the members, approached and not taken; no collective variable is named.
THEORY-2300 | - CLAIM-172: identical oscillators in an adaptive network, with no imposed groups, split by themselves into a mutually entrained cluster and a desynchronized group, the cluster carrying a collective frequency no member has alone; it does not test the claim's sufficiency (no page in the note).
THEORY-2168 | - CLAIM-626: in a branching network read out over a finite window, critical slowing is the loss term: slowed fluctuations outlast the window and blur the discrimination of inputs, so the optimum sits below the transition; slowing that neither helps nor breaks a reduction but costs a finite-time observer confidence (no page in the note; NOTE-2259).
THEORY-2172 | - THEORY-188: background: the CAIDA autonomous-system graphs are among the few networks with strong evidence of a power-law degree distribution (half Strong, half Weakest), so the Internet degree law this account's source fits is one of the better-supported cases; the verdict on networks in general is disputed (LIT-3041) (no page in the note).
THEORY-2190 | - THEORY-188: no bearing beyond the shared geometry: the Lorentz model for embeddings whose radius is read as certainty, where the account uses the hyperbolic disk to generate degree distributions and clustering (no page in the note).
THEORY-2569 | - THEORY-575: background: Pham restricts her account to organized groups and sets aside larger and unorganized collectives (fn 2, p. 93; fn 3), so she neither uses nor tests the feature-group half.
THEORY-2687 | - THEORY-575: Social Being, whose identity survives a change of members, set against a Group of members with extensional identity (p. 108), is a version of the account's organized social group; the «collective», whose members "play the same role type" (p. 183), is nearer a group of members, an organized group with distinct nodes being a functional complex (p. 183).
THEORY-2004 | - CLAIM-593: background: isomorphic state-descriptions share every structural feature yet differ in which individuals have which properties (§§26–27, 34), and a law's content is separated from its formulation (§38); isomorphism there relates descriptions, not the persistence of anything, consistent with the claim.
THEORY-2287 | - CLAIM-279: "Differences in performance under specific conditions lead to tolerance of average performance differences" (p. 48), A46's point about complementary operators said of species; it concerns the coexistence of differentiated components, not whether a role is a regime or a kind, which is the claim's thesis.
THEORY-2187 | - LIT-1172: background: the paper cites this work as its main rival decomposition, whose number of terms "grows as the Dedekind numbers", and builds one with 2^N terms instead (SI §S1.2).
THEORY-2581 | - CLAIM-1971: a contrast in definition, from the programme the claim's authors build on: the role scheme puts historical necessity under enabling, "necessary (either contemporaneously or historically) for X to occur", while a constitutive element "must be present in the same time frame as the phenomenon" (p. 443); it does not argue against diachronic constitution, which postdates it, and leaves "the same time frame" unspecified, so it is not an objection.
THEORY-2584 | - QUESTION-093: background: units of agency form at several levels, "persons-at-times" within a person and "collective agents as composed of persons" (p. 164), with slime mold, whose cells "coalesce into a single larger organism" by "simple local rules" (p. 165), as a unit formed without central coordination; no criterion for when a coalition is a higher-level agent.
THEORY-2148 | - NOTE-805: the spiked-matrix transition the "BBP-type weak-recovery transitions" are named after: a threshold in an estimator's top eigenvalue, with the eigenvector overlap vanishing below it (Paul, LIT-3006) (no page in the note).
THEORY-2215 | - QUESTION-119: an instance, indirect: the two surveys of football fans were recruited through 395 fan clubs and club representatives (p. 7), which reaches the more organised fans, the biased sample of a diffuse population the question worries about; the paper does not discuss it and credits no stance to a fanbase, so it is not evidence on when the credit is due.
THEORY-2225 | - LIT-1713: not this work: the responsibility-for-future-generations scale the paper uses is Syropoulos et al. 2020, the gratitude and stewardship paper in the Journal of Environmental Psychology, which the record does not hold; it is neither LIT-1713 nor LIT-1741 (no page in the note).
THEORY-2222 | - THEORY-1299: a precursor: the 2021 paper gives the same placeholder account of consciousness in brief (pp. 48–49) and builds on it a design, systems identifying only with minimal phenomenal experience being conscious and unable to suffer (p. 57); it offers no more evidence for the account than the book does.
THEORY-2178 | - NOTE-1409: Merton applies the essay's mechanism to science's reward system: work by an eminent scientist "may have greater stimulus value", "a special application of the self-fulfilling prophecy (42)" (p. 61), note 42 citing the essay; the self-confirming belief is the audience's, about the author's standing, and confirmation runs through others' attention, as in the essay's strikebreaker case and CASE-141.
THEORY-2191 | - LIT-862: background, extended: the toy model (§3, C.1, C.6) is this work's hierarchical dataset and dynamics, and adds the influence of one item on another, which flips sign and peaks as each level is learned ("the time point of the branching node matches the peaks in influence").
THEORY-2549 | - CLAIM-1443: Krier prescribes independent evaluators, "monitoring or adversarial auditor agents" and "independent auditing bodies" (pp. 11, 22), without considering that the optimizing process might erode them, the claim's third stage; his HuggingFace incident includes "monitors not running during the incident" (p. 23), read as a prescription not followed, and he relies on "commercial and normative incentives" (p. 23). No evidence on the claim either way.
THEORY-2549 | - THEORY-1782: Krier takes division of labour among agents to be "important features of intelligence, not bugs" (p. 11); the account's finding that multi-agent success depends mainly on the model, and falls as agents are added beyond a few, qualifies his descriptive claim that systems gain capability from multiplicity, though not his case for decomposition, which is about safety and control.
THEORY-2549 | - THEORY-1747: Krier prescribes differentiated agents with isolated contexts and separation of duties (pp. 4, 22); the account's finding that LLM groups fail to surface unshared facts is a cost of that partition he does not weigh: isolating contexts limits collusion and also pooling.
THEORY-2549 | - THEORY-1350: consistent: Krier grants that treating a model instance as a persona "can be very useful for predicting how it will respond" but calls a persona "a convenient surface label covering very different underlying mechanisms" (p. 7), which fits the account's disowning of a single coherent persona; his "framing-sensitive persona completion" (p. 16) is what its runtime conditioning of the persona posterior would explain.
THEORY-2044 | - QUESTION-218: in Wang and Slotine's networks the synchronized mode is a closed collective mode with its own dynamics, reached from any initial condition above a threshold; whether such a mode acts as a unit is not their question (no page in the note; NOTE-2096).
THEORY-2193 | - QUESTION-511: a contrast: the direction that becomes unstable is the largest covariance direction, at β = 1/λmax(Cov z), not a weak one becoming informative (no page in the note).
THEORY-2191 | - QUESTION-511: the between-phase part of the influence, πUπV(µi,U − µi,V)(µj,U − µj,V), picks out the samples on which two phases disagree, which may be samples a weak direction carries; the paper does not connect it to small eigenvalues (no page in the note).
THEORY-2193 | - LIT-618: background: this work's NC1 is the order parameter in which the bifurcation arcs and grokking plateaus are read, against the probe's coordinate log(β/βc) (no page in the note).
THEORY-2219 | - LIT-2418: background: CASE-248 pairs this work's spending concentration with Ivern and Carbonell's feature checklist; the review reports no spending data, and lists features, such as personalized offers and bulk-purchase odds, that would target high spenders (no page in the note).
THEORY-2562 | - CASE-288: a parallel to the conscience arm: Gregg's presence bleed, "the sense of responsibility workers feel in making themselves ready and willing to work beyond paid hours", carried by networked devices rather than an appeal to professional duty (The socially invaded mind II).
THEORY-2562 | - THEORY-1948: a parallel on satisfaction masking exploitation: "a pleasurable, joyful, or otherwise affectively rewarding experience is generated as part of routines that also work in draining, exploitative, anxiety-evoking ways" (The socially invaded mind II), of white-collar work, not care.
THEORY-2315 | - TERM-099: a parallel, with a caution: participants describe testing preferences and overcoming limits, which look like self-formation, but frame the path as discovery ("we are what we are", p. 130); the paper cannot tell formation from a disposition held all along, the term's exclusion of mere installation.
THEORY-2324 | - TERM-027: a cultural-attractor account without the term: the history of technology in delusional content, content that follows each era's technology (pp. 6–8); CLAIM-1383 reads it so.
THEORY-2205 | - CLAIM-348: descriptive, not normative: coexisting levels of description "are intended to answer different questions" and no coarse-graining is preferred by nature (§VI), adequacy fixed by the target, for prediction; the claim's target is evaluative, which the reading does not reach.
THEORY-2031 | - QUESTION-125: background: in the mean-field maps χ1 = 1 is a bifurcation of the layer map, where the fixed point at correlation 1 loses stability and one below 1 appears (§3); there is no block or gap in the setting, so it supplies only the bifurcation half.
THEORY-2062 | - QUESTION-493: closed-book answers are read as knowledge absorbed in the parameters and few-shot gains on those tasks as adapting to format, so zero-shot performance understates what the system has: possession apart from accessibility, an analogy for the question's distinction, not evidence (no page in the note; NOTE-2160).
THEORY-2009 | - THEORY-211: the same mechanism class, position-dependent gradient noise pulling dynamics toward low-noise sets, for permutation and sign symmetries rather than rescaling (no page in the note; NOTE-2127).
THEORY-2188 | - THEORY-305: both rewrite InfoNCE's log-normalizer as a functional of the representation's law, here a cross-entropy against a kernel-smoothed density in the large-batch limit, there a finite-n log-sum (no page in the note).
THEORY-2635 | - CLAIM-1814: a parallel, not evidence: "institutionalizing the pursuit of problem-solution/opportunity specification within collective realizations allows for a more organized form of chance" (p. 15), and without it recognition could not become "organized collective efforts" (p. 14), a stated hypothesis, as the claim holds that a protected allocation of exploration maintains an organization's intelligence.
THEORY-2192 | - LIT-874: background, applied: class prototypes are placed by this work's distortion-minimizing objective, fitting hyperbolic to tree distances, and the work is cited, with Ganea et al., for hyperbolic geometry beating Euclidean in hierarchical tasks (A.4).
THEORY-2186 | - CLAIM-837: Proposition 35 and Theorem 5 give the same order for a gradient-trained two-layer network: a rank-one weight update for any step size, an outlier in the weights' singular values only if θ1 > γ0^(1/4), and one in the test-data conjugate kernel only if also z′(−1/λ1) > 0, the claim's switch-on before detection with the two detections in series; another model, so a parallel, while CLAIM-799 takes it as evidence (ARG-188).
THEORY-2070 | - CLAIM-617: participants' acts of reference may produce the community referred to, as judgements of legitimacy are said in the claim to produce succession (no page in the note; NOTE-2140).
THEORY-2004 | - CLAIM-128: comparative confirmation leaves most pairs incomparable because admissible measures disagree (§82), and Carnap resolves it not from the order but by choosing one measure, provisionally and by its consequences (§110A): the move the claim leaves to a task's priorities.
THEORY-2004 | - THEORY-999: background: the account's finite model is exchangeable over objects, which Carnap requires of any adequate confirmation function as symmetry (§§90–91).
THEORY-2627 | - CLAIM-690: a parallel, not evidence for the claim's sorting: the expected party's "role responsibility, competence, or discretion" over the matter is half of what makes an expectation legitimate, the relier then having "no real option but to rely" (AM p. 21); but the party's responsibility for creating the expectation is needed too, so control without inducement grounds nothing. The obligation runs through control of the terms, as in the claim's last clause, not through vulnerability; CLAIM-1963 files the conjunction as one route.
THEORY-2620 | - CLAIM-690: a parallel, not evidence for the claim's sorting: laws imposed on those who cannot choose strengthen their expectation, since the authorities "not only propose a legal framework, they also impose it. At the same time, they are able to modify it" (p. 12), and the authority "should then bear an important part of the risks" of changing it (p. 14): obligation through control of the terms, as in the claim's last clause, not through vulnerability.
THEORY-2080 | - CLAIM-613: the "better" and schism pairs are fork-like ("Politic was created because some users" disliked the rules of politics), yet users who try a "true" community become more active in the original, so such a fork is not exit there; nothing on efficacy (no page in the note; NOTE-2164).
THEORY-2585 | - THEORY-1288: background, outside the account's scope: the paper rejects for processes non-causal synchronic constitution, quoting Bennett (2011) and Shapiro (2011) as the standard view (pp. 7–8), and puts constitution among causes (p. 8); it does not discuss mutual manipulability, and the account is limited to simultaneous whole–part dependence.
THEORY-2318 | - THEORY-2305: empirical evidence that the choice of auxiliary target decides whether useful shared features form at all, in the multi-task setting the account treats; no account of which features are reused (no page in the note; NOTE-2427).
THEORY-2190 | - LIT-850: background: the work is cited in the related work (§6) among efforts to align representations across models, beside backward-compatible training, the paper's own setting.
THEORY-2201 | - THEORY-2148: background: the GUE Tracy–Widom law the theorem gives at the edge of a sample covariance spectrum turns up in a growing interface, the local radius of a curved turbulent front distributed as GUE TW (skewness about 0.2241, kurtosis about 0.09345), with GOE for flat fronts (p. 3); the same distribution from a different object, nothing on the threshold or the outlier.
THEORY-2084 | - THEORY-2006: full fine-tuning at an aggressive rate loses the pretrained benefit and a gentler schedule keeps it; pretraining length is not varied (no page in the note; NOTE-2141).
THEORY-2154 | - THEORY-742: background: the review names "parameter space compression" under coarse-graining as the reason continuum and renormalizable theories succeed (§V), which the account makes exact for Boltzmann families as a conditional covariance; the review gives no computation and does not treat the information a coarse-graining loses.

### Log

Format: host | note heading | kind as judged | action | reason.

CLAIM-1403 | Bacon, Cheng and Rajan (2004) | no-relation | off | bullet THEORY-2669
CLAIM-1403 | Wilson (1992) | no-relation | off | bullet THEORY-2664
CLAIM-1403 | Kildall (1973) | no-relation | off | bullet THEORY-2678
CLAIM-1403 | Weiser (1984) | no-relation | off | bullet THEORY-2676
CLAIM-1403 | Bjork and Bjork (1992) | no-relation | off | bullet THEORY-2665
CLAIM-1403 | Anderson and Schooler (1991) | no-relation in heading | LEFT | argues a contrast: the paper's use-based rule is the choice the claim denies when G varies by entry
CLAIM-1427 | Chaitin (1982) | no-relation | off | bullet THEORY-2675
CLAIM-1427 | Harman (1986) | no-relation | off | nothing moves: THEORY-2672 Connections already names CLAIM-1427 with the same judgement; directive code THEORY-2672 removed (directive line removed)
CLAIM-1427 | Weiser (1984) | no-relation | off | bullet THEORY-2676
CLAIM-1427 | Kildall (1973) | no-relation | off | bullet THEORY-2678
TERM-153 | Kolmogorov | no-relation | off | bullet THEORY-2308 (its in-note block directive went with it)
TERM-153 | Davies and Pfenning | no-relation | off | bullet THEORY-2260 (its in-note directive went with it)
TERM-153 | Rondon, Kawaguchi and Jhala | no-relation in heading | LEFT | argues a bearing: an inferred liquid-type assignment has the term's shape (cheap to recheck, costly to rebuild)
CLAIM-758 | Bjork and Bjork (1992) | no-relation | off | bullet THEORY-2665
CLAIM-758 | Lippl and Lindsey | no-relation | off | bullet THEORY-2305 (its in-note directive went with it)
CLAIM-758 | Tran et al. (2022) | no-relation | off | bullet THEORY-2674
CLAIM-815 | Newman | no-relation | off | nothing moves: THEORY-2169 already `corroborates` CLAIM-815 and says it is not on the identity
CLAIM-815 | Reed and Hughes | no-relation | off | bullet THEORY-2177; directive code THEORY-2177 removed
THEORY-582 | De Jaegher, Di Paolo and Gallagher (2010) | no-relation | off | bullet THEORY-2581
THEORY-582 | Schönherr and Westra (2017) | no-relation | off | bullet THEORY-2571
QUESTION-300 | Syropoulos, Law, Coleman and Young | no-relation | off | bullet THEORY-2225
QUESTION-300 | Law and colleagues 2025 and 2026 | no-relation | off | bullets THEORY-2637, THEORY-2636
CLAIM-172 | Jurgens and Kirchhoff (2019) | no-relation | off | bullet THEORY-2574
CLAIM-172 | Augustsson and colleagues | no-relation | off | bullet THEORY-2300; directive code THEORY-2300 removed
CLAIM-626 | Azizpour, Priesemann, Zierenberg and Levina | no-relation | off | bullet THEORY-2168
CLAIM-626 | Ott and Antonsen | no-relation in heading | LEFT | argues a bearing: an exact instance of the claim's first case in the claim's own domain
CLAIM-417 | Kirchhoff and Kiverstein (2020) | no-relation in heading | LEFT | raises an objection: cuts against the reading sense 2 adopts (habitus deposited inside persons)
CLAIM-417 | Segundo-Ortin (2022) | no-relation in heading | LEFT | argues a bearing: an instance of the rival the claim's live defeater names
CLAIM-118 | Brown and colleagues | no-relation in heading | LEFT | argues a bearing: "close to evidence", the signal side of the claim's distinction
CLAIM-118 | promoted (2026-10-29) | status | LEFT | carries argument: the ruling on discarded test-time training, the manuscript §5 reading and why THEORY-169 does not tell against the claim
THEORY-188 | Broido and Clauset | no-relation | off | bullet THEORY-2172; directive code THEORY-2172 removed
THEORY-188 | Bui and colleagues | no-relation | off | bullet THEORY-2190
THEORY-575 | Guizzardi (2005) | no-relation | off | bullet THEORY-2687 (of the two THEORYs from LIT-4346, the identity one)
THEORY-575 | Pham (2025) | no-relation | off | bullet THEORY-2569
CLAIM-593 | Carnap | no-relation | off | bullet THEORY-2004 (of the two THEORYs from LIT-2818, the logical-probability one, where state-descriptions live)
CLAIM-593 | Pham (2025) | no-relation | off | nothing moves: THEORY-2569 Connections already names CLAIM-593 as a parallel, no edge
CLAIM-279 | Chesson (2011) | no-relation | off | bullet THEORY-2287
CLAIM-279 | promoted (2026-10-29) | status | off | reason to status_note (host still Active)
LEAD-137 | carried out (2026-11-22) | status | LEFT | the lead's run report
LEAD-137 | done (2026-12-09) | status | off | reason to status_note
LEAD-103 | carried out (2026-11-22) | status | LEFT | the lead's run report
LEAD-103 | done (2026-12-09) | status | off | reason to status_note
LEAD-173 | carried out for VAR(1) and VAR(2) | status | LEFT | the lead's run report
LEAD-173 | done (2026-12-09) | status | off | reason to status_note
LEAD-175 | carried out (2026-11-22) | status | LEFT | the lead's run report
LEAD-175 | done (2026-12-09) | status | off | reason to status_note
LEAD-158 | done (2026-12-09) | status | off | reason to status_note (its in-note block directive went with it)
LEAD-497 | done (2026-12-09) | status | off | reason to status_note
LEAD-501 | done (2026-12-13) | status | LEFT | the lead's only run report: what was read, what stayed Unfetched, where the closing note is
LEAD-110 | closed (2026-11-25) | status | off | reason to status_note
LEAD-118 | done (2026-12-09) | status | off | reason to status_note
LEAD-015 | done (2026-12-09) | status | off | reason to status_note
LEAD-362 | done (2026-12-09) | status | off | reason to status_note (the "promotions are the owner's" sentence dropped, ADR-188)
LEAD-163 | done in two readings | status (misclassed: run report) | LEFT | the lead's run report; the host is still Open, no status change to report
CASE-315 | rerun, for the promotion review | status (misclassed) | LEFT | not a status change: the rerun is evidence the later promotion rests on
QUESTION-015 | answered (2026-10-28) | status | LEFT | carries argument: the answer is held on argument, not the intervention; where a failed test would show first
CLAIM-1219 | superseded (2026-11-24) | status | off | reason to status_note
CLAIM-126 | promoted (2026-10-29) | status | off | reason to status_note
CLAIM-125 | promoted (2026-10-29) | status | off | reason to status_note
THEORY-906 | promoted, and the wider thesis filed beside it | status | off | reason to status_note, naming THEORY-1229 so the directive still covers a citation
THEORY-1098 | promoted, and the wider thesis filed beside it | status | off | reason to status_note, naming THEORY-1223
THEORY-1105 | promoted, and the wider thesis filed beside it | status | off | reason to status_note, naming THEORY-1215
LEAD-210 | Stringer and colleagues | no-relation in heading | LEFT | carries a method the lead's work would use (cross-validated PCA; fit range)
LIT-1172 | Martínez-Sánchez and colleagues | no-relation | off | bullet THEORY-2187; directive code THEORY-2187 removed
LEAD-211 | Newman; Clauset, Shalizi and Newman | no-relation in heading | LEFT | carries a method for the lead's open step (a one-sample cutoff test)
CLAIM-1971 | De Jaegher, Di Paolo and Gallagher (2010) | no-relation | off | bullet THEORY-2581
THEORY-139 | Rust (2025) | no-relation | off | nothing moves: THEORY-2573 "What this does not say" already sets it apart from THEORY-139
QUESTION-093 | Hurley (2003) | no-relation | off | bullet THEORY-2584
NOTE-441 | Howard, Gagné and Bureau | no-relation in heading | LEFT | raises a limit on the host: integration is not yet measured apart from identification
THEORY-075 | Howard, Gagné and Bureau | no-relation in heading | LEFT | raises a limit on the host's comparison (r = .913, not separable in self-report)
NOTE-805 | Baik, Ben Arous and Péché | no-relation | off | bullet THEORY-2148
QUESTION-119 | Čater, Čater and Ivašković | no-relation | off | bullet THEORY-2215
THEORY-2151 | Crutchfield and Feldman | no-relation | off | nothing moves: THEORY-2200 Connections already calls THEORY-2151 a parallel (same quantity); directive code THEORY-2200 removed
LIT-1713 | Syropoulos, Law, Coleman and Young | no-relation | off | bullet THEORY-2225
THEORY-1299 | Metzinger | no-relation | off | bullet THEORY-2222
NOTE-1409 | Merton's Matthew effect | no-relation | off | bullet THEORY-2178
LIT-862 | Lee, Smith, Adam and Hoogland | no-relation | off | bullet THEORY-2191; directive code THEORY-2191 removed
QUESTION-217 | Yang, Steinhardt and Hu | no-relation in heading | LEFT | argues a bearing: "one data point", a refinement order running ahead of the supervised one
CLAIM-848 | Ansuini and colleagues | no-relation in heading | LEFT | argues a bearing: "supports the claim's last clause"
CLAIM-1443 | Krier (2026) | no-relation | off | bullet THEORY-2549
CLAIM-1398 | Krier (2026) | no-relation in heading | LEFT | raises a disagreement: Krier finds the systems the claim calls afflicted already steerable
THEORY-1782 | Krier (2026) | no-relation | off | bullet THEORY-2549
THEORY-1747 | Krier (2026) | no-relation | off | bullet THEORY-2549
THEORY-1789 | Krier (2026) | no-relation | off | nothing moves: THEORY-2550 Connections already names THEORY-1789 as consistent with Krier's scepticism
THEORY-1350 | Krier (2026) | no-relation | off | bullet THEORY-2549
QUESTION-218 | Wang and Slotine | no-relation | off | bullet THEORY-2044
QUESTION-511 | Yang, and Lee, Smith, Adam and Hoogland | no-relation | off | bullets THEORY-2193, THEORY-2191; directive codes THEORY-2193, THEORY-2191 removed
LIT-618 | Yang | no-relation | off | bullet THEORY-2193; directive code THEORY-2193 removed
CASE-250 | Ivern and Carbonell | no-relation in heading | LEFT | argues a bearing: supplies the designs the case would test
LIT-2418 | Ivern and Carbonell | no-relation | off | bullet THEORY-2219
CASE-288 | Slaby (2016) | no-relation | off | bullet THEORY-2562
THEORY-1948 | Slaby (2016) | no-relation | off | bullet THEORY-2562
TERM-099 | Niebudek and Iniewicz (2023) | no-relation | off | bullet THEORY-2315
CLAIM-965 | Rondon, Kawaguchi and Jhala | no-relation in heading | LEFT | argues a bearing: names CLAIM-975, which widens this claim to that system
TERM-027 | Morrin et al. 2025 | no-relation | off | bullet THEORY-2324 (its in-note block directive went with it)
CLAIM-348 | Shalizi and Moore | no-relation | off | bullet THEORY-2205; directive code THEORY-2205 removed
QUESTION-125 | Poole and colleagues | no-relation | off | bullet THEORY-2031
QUESTION-493 | Brown and colleagues | no-relation | off | bullet THEORY-2062
QUESTION-510 | Baik, Ben Arous and Péché | no-relation in heading | LEFT | argues the scope condition (finite rank, which CLAIM-804 row 5 shows can fail); the readings already `bear_on` it
THEORY-211 | Chen, Kunin, Yamamura and Ganguli | no-relation | off | bullet THEORY-2009
CLAIM-814 | Natschläger, Bertschinger and Legenstein | no-relation | off | nothing moves: THEORY-2204 Connections already contrasts CLAIM-814
THEORY-305 | Cai and colleagues | no-relation | off | bullet THEORY-2188; directive code THEORY-2188 removed
QUESTION-608 | Hurley (2008) | no-relation | off | nothing moves: THEORY-2598 already names QUESTION-608 as a parallel
QUESTION-505 | Broido and Clauset | no-relation | off | nothing moves: THEORY-2172 `bears_on` QUESTION-505; directive code THEORY-2172 removed
CLAIM-1814 | Werner and Hardt (2026) | no-relation | off | bullet THEORY-2635
LIT-874 | Ghadimi Atigh and colleagues | no-relation | off | bullet THEORY-2192; directive code THEORY-2192 removed
CLAIM-837 | Wang, Wu and Fan | no-relation | off | bullet THEORY-2186; directive code ARG-188 removed
CLAIM-617 | Krohn and Weninger | no-relation | off | bullet THEORY-2070
CLAIM-039 | Godfrey-Smith (2020) | no-relation in heading | LEFT | qualifies the note of 2026-11-22's finding (affect does cross the split)
CLAIM-128 | Carnap | no-relation | off | bullet THEORY-2004
THEORY-999 | Carnap | no-relation | off | bullet THEORY-2004
CLAIM-690 | control in the legitimate-expectations literature | no-relation | off | bullets THEORY-2627, THEORY-2620; directive codes THEORY-2627, THEORY-2620, CLAIM-1963 removed
CLAIM-1183 | Dwork et al. (2015) | no-relation in heading | LEFT | raises an open question: a further check for an anchor consulted repeatedly
THEORY-1803 | Georgiev, Gómez-Serrano, Tao and Wagner | no-relation in heading | LEFT | argues a bearing: why the account reports no exploit of the evaluator
CLAIM-1962 | Slaby, Mühlhoff and Wüschner (2017) | no-relation | off | nothing moves: THEORY-2570 already names CLAIM-1962 as background and contrast
CLAIM-726 | Keller | no-relation in heading | LEFT | a correction: the example is not an instance; asks for an ARG and a body revision
CLAIM-1978 | Hopkins, Kane, Lovett and Moshkovitz | no-relation in heading | LEFT | raises an open question: the claim's novelty still waits on Cherapanamjeri et al.
CLAIM-613 | Hessel, Tan and Lee | no-relation | off | bullet THEORY-2080
THEORY-1288 | Kirchhoff and Kiverstein (2020) | no-relation | off | bullet THEORY-2585
THEORY-2340 | García-Godínez (2024) | no-relation in heading | LEFT | an objection: a published critique of the account
THEORY-2305 | Veeriah et al. (2019) | no-relation | off | bullet THEORY-2318
LIT-850 | Bui and colleagues | no-relation | off | bullet THEORY-2190
THEORY-2148 | Takeuchi and Sano | no-relation | off | bullet THEORY-2201; directive code THEORY-2201 removed
THEORY-2403 | Krier (2026) | no-relation in heading | LEFT | weighs the reading against the host's promote_when (second-hand, not met); THEORY-2548 already holds the judgement
THEORY-2221 | Bich (2024) | no-relation in heading | LEFT | weighs the reading against the host's promote_when
THEORY-2006 | Howard and Ruder | no-relation | off | bullet THEORY-2084
THEORY-975 | Hoogland et al. | no-relation in heading | LEFT | carries a caution on the host's estimate (fixed nβ and γ, CLAIM-812)
THEORY-742 | Transtrum et al. (2015) | no-relation | off | bullet THEORY-2154
THEORY-026 | readings for "Topological protection explained" | no-relation in heading | LEFT | a correction: A65's gloss is loose

### Counts (as in {OUT})

- no-relation (103 listed): 77 taken off (67 with bullets, 70 bullets; 10 where the reading already holds the judgement), 26 left.
- status (26 listed): 17 taken off, every one's reason written to status_note; 9 left (5 lead run reports, LEAD-163's run report on a host still Open, CASE-315 misclassed, QUESTION-015 and CLAIM-118 carrying argument).
- 76 host files edited; 26 listed hosts untouched.

## For the retro

- **Went right: checking the reading before writing its bullet.** For
  every no-relation note taken off, I grepped the reading's THEORY for the
  host's code before writing a bullet. That found 10 where the reading
  already held the judgement (THEORY-2672, THEORY-2169, THEORY-2569 twice,
  THEORY-2573, THEORY-2200, THEORY-2550, THEORY-2204, THEORY-2598,
  THEORY-2172, THEORY-2570). Those 10 bullets would have been duplicates
  the lead then had to catch.
- **Went right: deleting by exact heading with a script.** The notes came
  off by matching their exact `## ` line, which fails loudly if the line
  is missing or appears twice. Directives were cleaned by scanning the
  host outside its directive lines. So 94 deletions were mechanical, and
  judgement went only into deciding what to take off.
- **Went wrong, caught before it ran:** my first deletion script squeezed
  triple blank lines across the whole file. That would have edited prose
  outside the notes, which the brief forbids (CLAIM-1403 has a double
  blank line inside a note I left). I made the cleanup local to the cut
  before the first run.
- **Went wrong: a lookup that came back empty, read as "none".** My first
  source-field lookup returned nothing for all five readings. Its regex
  stopped at the first YAML list item (`- LIT-…` starts with a
  non-space), so every `source:` looked empty. I caught it only because I
  had just seen `LIT-4176` under THEORY-2669's `source:`. Otherwise "no
  THEORY, use the NOTE" would have looked like a finding (DP-015).
- **Theory that turned out wrong:** I expected the status guesses to be
  the easy half. They held the most misclassifications: every "carried
  out" note on a LEAD is the lead's run report, which the brief keeps.
  LEAD-163's "done" sits on a host that is still Open, and CASE-315's
  "rerun" reports no status change. I found out by reading each host's
  status line beside the note. A heading word ("done", "carried out")
  doesn't say whether a note is upkeep.
- **Workflow observation (DP-005 / the guard rule):** each of the nine
  2026-12-09 "done" notes restates the reason that its own history item
  of the same date already gives. The closing pass wrote the reason twice
  and never wrote a status_note. That pass produced 9 of this shard's 26
  status notes. Fixing that
  pass would stop the notes at their source, so the sweep need not be
  repeated.
