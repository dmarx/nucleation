# Upkeep-notes sweep, shard a (2026-12-21)

Brief: upkeep-notes-sweep v1, applying ADR-tmpupk01. Tree:
/home/user/nucleation (claude/upkeep-study), nothing staged or committed
there. List: 130 notes on 102 host files (`sweep-a.txt`).

## Report

**no-relation (105 on the list):** 74 taken off, 31 left.

- Of the 74: 33 notes gave a bullet for the reading (34 bullets; one
  note on THEORY-187 named two readings); for the other 41, the THEORY
  or NOTE the note names already names the host with the same judgement.
- Left (31), in a few words each: the note argues a bearing despite its
  heading (supports, qualifies, adds a case, corrects the host's
  comparison, sharpens or answers the host's question, gives evidence the
  host lacks), or raises an objection or an open `rivals` judgement.
  Per host in the log below.

**status (25 on the list):** 10 taken off, 15 left.

- Reasons to `status_note`: 9, on LEAD-036, LEAD-105, LEAD-094, LEAD-030,
  LEAD-090, CLAIM-368, THEORY-1099, THEORY-1049, THEORY-1103. None of these
  hosts had a `status_note` before. Each begins `On YYYY-MM-DD:` and names
  the codes its note named.
- Stale and dropped: 1, LEAD-094's "done" (the lead was reopened the same
  day; the "reopened" reason is its `status_note`).
- Left (15): 9 leads' run reports ("carried out ..." on LEAD-036, LEAD-105,
  LEAD-048, LEAD-122, LEAD-134, LEAD-129, LEAD-142, LEAD-123, LEAD-078); 1
  misclassified (CASE-346, a rerun check with "No status change"); 5
  carrying argument or corrections (QUESTION-092 ×2, CLAIM-130, CLAIM-027,
  CLAIM-359).

**Directives:** retired-citations codes left uncited by a deletion were
removed in 11 hosts, 15 codes in all (lines removed where empty); checked afterwards that no
code still cited lost its cover. **No** `version` bump or `history` item
anywhere.

**Host files edited: 68.** Listed under FILES at the end.

**For the lead, outside my list:** five readings' own bullets say the
judgement is "in a dated note there/on each", now stale: NOTE-2530
(CLAIM-528), THEORY-2633 (QUESTION-264), NOTE-2585 (CLAIM-2018), NOTE-2315
(QUESTION-299), NOTE-2592 (THEORY-549). NOTE-2450 (Krier) sorts five hosts
into categories without the pages the deleted notes gave.

## Copy of sweep-out-a.txt

The file is `/tmp/claude-0/s/891547216263/scratchpad/upkeep/sweep-out-a.txt`;
its content follows verbatim.

```text
# sweep-out-a: THEORY bullets for the lead, then the log

## THEORY bullets (for the reading's "## Parallels" section)

THEORY-2571 | - CLAIM-528: background, no defeater; the paper does not discuss interventions on constitution. Its §3 confound (an interactive-versus-observational manipulation changes co-presence, task knowledge, communication and attention at once, pp. 10, 12) is a cousin of fat-handedness about causes, not constituents, and its §4 conclusion that interactivity is "often the distal cause" (p. 21) is production on the claim's division.
THEORY-2170 | - THEORY-813: a parallel. Learned structure appears only off the kernel regime, after a maximal-update step, not in random features.
THEORY-2185 | - THEORY-813: a parallel; both concern the data's role in collapse. The paper is the feature-learning side: residual variation is structured by the input, against the unconstrained-feature model that "completely ignores the role of the input data". No kernel-regime comparison.
NOTE-2099 | - THEORY-813: a parallel. Poole and colleagues' layerwise covariance recursion is, in substance, the kernel recursion of the infinite-width regime; they predate the name and do not make the identification. (The note named no THEORY.)
THEORY-2172 | - CLAIM-830: a parallel. Lognormal-like degree tails are common (at least as good a fit as the power law for 88%), and the paper calls for "mechanisms that produce non-scale-free structural patterns, e.g., those with degree distributions better fitted by a log-normal"; it names neither Gibrat nor multiplicative growth.
THEORY-2178 | - CLAIM-830: background. The claim's "cumulative advantage" is the formal sense, growth in proportion to size; Merton's Matthew effect is credit allotted by rank, with cumulative advantage "one institutional version" of it. TERM-145 keeps the senses apart.
THEORY-2189 | - CLAIM-847: background, with a pointed control. The paper does not treat norms; its covariance-matched Gaussian, with "the same second-order moments", has an intrinsic dimension "two orders of magnitude larger", growing with N, so second moments (which fix D_PR and the claim's norm spread) do not fix nearest-neighbour geometry. Consistent with the claim's Gaussian scope, and a warning against carrying it to real representations' local geometry.
THEORY-2185 | - THEORY-246: a parallel and a contrast. The residual fine structure under coarse labels is the kind of information transfer to other classes would need, and it survives collapse in ResNet; but the paper does not test transfer, and THEORY-246's finding is about separation on the training classes.
NOTE-2138 | - THEORY-246: a parallel. McDermott and colleagues' Corollary 1 gives a mechanism of this shape, a shallow label-collapsed structure capping transfer, in a nearest-neighbour bound, not in ResNets. (The note named no THEORY.)
THEORY-2188 | - CLAIM-821: a parallel. The paper's "uniformity" is a property of the objective's optimum, a Gibbs density; measuring uniformity in a trained network would still need CLAIM-821's null, since near-equal distances arise in high dimension with no learning.
THEORY-2173 | - CLAIM-821: a parallel. The bootstrap p-value scores the data against a null fitted to the same data, refitting each synthetic set by "the same calculation that we performed for the real data set" (§4.1, p. 17), and warns that "a large p-value does not necessarily mean the power law is the correct distribution": a measure read against its null, and a null that cannot certify by itself.
THEORY-2186 | - THEORY-106: background. At random weights the conjugate kernel is the random-features baseline, with outliers when the input has spikes; after a few gradient steps at η of order one the trained kernel adds one label-aligned outlier beside the untrained bulk law.
THEORY-2170 | - THEORY-106: background. Its baseline is this random-features ridge model, the dashed initialization spectrum of Fig. 1; one maximal-update step turns it into a spiked random-features model whose bulk "is modified from the unspiked RF spectrum".
NOTE-2315 | - QUESTION-299: descriptive only. The responsibility items measure felt obligation ("People living today have an obligation to protect future generations, even if it means tightening our belts now") and impartial valuation of far-future lives, not what grounds the obligation; the link of future-self continuity to it is correlational (r = .21), and two pre-registered experiments did not reliably move it. (The note named no THEORY; NOTE-2315's line "dated notes on each" is now stale for QUESTION-299.)
THEORY-2191 | - NOTE-1188: background. Lee et al. cite Wang et al. among the works on stagewise development and use the same SGLD machinery for a per-sample, second-moment observable, the Bayesian influence, in place of a (refined) learning coefficient.
THEORY-2567 | - NOTE-458: a parallel reading. The chapter reads NOTE-458's individuality condition the same way, observer-independent, after Jonas, the agent "defining its environment for itself" (p. 40), and is a worked attempt at the social application NOTE-458 records Varela-style autonomy as allowing ("social habits"). (NOTE-2453 already says this.)
NOTE-2096 | - THEORY-1227: a parallel. Wang and Slotine build in-phase and anti-phase locked gaits by choosing the sign of each coupling (Ex. 4.3); they analyse no switching at a critical frequency, which is the account's phenomenon. (The note named no THEORY.)
THEORY-2193 | - LIT-858: background. Another dynamical account of grokking, by a probe's bifurcation on the encoder's features rather than an effective theory of the representation.
THEORY-2193 | - THEORY-2086: background. Another account of grokking in modular arithmetic, timed by a probe's crossing and a weight-decay-driven escape, with no transfer or pre-training.
THEORY-2307 | - CLAIM-984: a parallel on another axis. The book separates a set, given by rules that form its elements, from a category, "grasped" without "exhaustive rules for forming its objects" (p. 21); CLAIM-984 asks whether the vocabulary of tests is closed, CLAIM-1289 whether the candidates come from a set already given, each marking where something must be stated rather than generated. The book bears on neither inference nor annotation, so it does not test the prediction.
THEORY-2205 | - TERM-140: background, with a parallel. Shalizi and Moore reduce states by prediction, not parameters by sensitivity, and use no Fisher information; their macrostate is relative to the observables chosen, as sloppiness is relative to a design. CLAIM-861 (alternative a) states the shared shape.
NOTE-2160 | - THEORY-2037: a parallel. Brown and colleagues' outer loop is implicit in pretraining ("a 'natural' broad distribution of tasks implicitly contained in predicting the text itself"); the account makes it explicit. (The note named no THEORY.)
NOTE-2127 | - QUESTION-081: a parallel. Chen and colleagues' stochastic collapse is a noise-driven pull toward symmetric sets in the permutation and sign cases; it leaves the question where it was. (The note named no THEORY.)
NOTE-2127 | - THEORY-187: background. The teacher-student analysis extends Saxe and colleagues' deep linear modes to stochastic flow, where the smallest learnable mode is set by noise (§6); it does not bear on learning time.
NOTE-2099 | - THEORY-187: background. Poole and colleagues generalize the order-to-chaos transition at initialization that the account's body mentions; nothing on learning time.
THEORY-2188 | - CLAIM-838: background. The unimodal optimum is a Gibbs law of directional bias of order 1/τ, which is the claim's κ; the claim's three scales say when such a bias matters in high dimension, which the paper, with experiments on S¹ and S², does not address.
NOTE-2159 | - THEORY-997: a parallel. In Anguita and colleagues' rich, pretraining-dependent regime "nearly all representational dimensions expressed post-fine-tuning are inherited from the pretraining state", the same kind of finding as the account's. (The note named no THEORY.)
THEORY-2633 | - THEORY-2572: background, a contrast in emphasis. In 2013 the legal system's answer types and rules are "part of a system – stored in a system – ... maintained in textual, technological, institutional procedures or cultural practices" (manuscript p. 5), stored rules and texts beside practices; the 2025 account places norms in practices, not stored content. The 2013 paper already credits "local custom/practice" with cognitive work (p. 11).
THEORY-2172 | - THEORY-803: background. The test is of the degree distribution alone, "a weak discriminator between mechanisms"; THEORY-803's self-similarity under renormalization concerns clustering and degree–degree correlations too, a richer test of the kind the paper asks for, "beyond static degree distributions". Half the CAIDA Internet graphs are Strong in its test.
THEORY-2170 | - THEORY-2133: background. The step size η = Θ(d) is the maximal-update scaling, the regime in which THEORY-2133 says features are learned; the one-step theorem, a rank-one spike along the target in the first-layer weights, is a concrete instance of what is learned there.
NOTE-2592 | - THEORY-549: a parallel that agrees in part. Guizzardi's Beatles case: a Group with "an extensional principle of identity" is "generally incompatible with a principle supplied by Social Being", so band and member group are "distinct individuals" (p. 108), Ritchie's point that a group is not its members; but the remedy is two individuals of two kinds, not two groups of one kind as Ritchie's Coincidence needs. Collectives may have "non-extensional principles of identity" (p. 183), which leaves room for Coincidence without arguing it. (The note named no THEORY; NOTE-2592's line "dated notes" is now stale for THEORY-549.)
NOTE-2110 | - CLAIM-258: a parallel, not evidence. Carnap's comparative confirmation, like Blackwell's order, is defined over one fixed space (one language's state-descriptions) and says nothing across languages; confirmation is relative to the language (§§14, 52). (The note named no THEORY.)
NOTE-2110 | - THEORY-1072: a parallel. Degree of confirmation "is, in general, not a computable function", computable only in restricted classes, while checking a given proof is "practically effective" (§43): practicable rather than in-principle computability, as in the account.
THEORY-2692 | - THEORY-992: a parallel, not evidence for its measurement. On SAEs over two text embedding models "more prevalent features are more likely to be persistent"; Theorem 2 recovers an atom once its prevalence exceeds a constant times the prevalence mass beyond the m-th atom, which for power-law prevalences of exponent α scales as m^(1−α), and Templeton et al.'s rescaling by one over the number of live features is that form at α = 2. The bound is not tight and its constant unspecified, so the agreement tests nothing.

## Log

- CLAIM-528: took off 6 (De Jaegher et al. 2010 → NOTE-2487 already names it, same; Jurgens and Kirchhoff 2019 → NOTE-2460 same; Hurley and Noë 2003 → NOTE-2530 same, but its bullet says "Dated note there", now stale; Hurley 2008 → NOTE-2466 same; Schönherr and Westra 2017 → THEORY-2571 bullet; Kirchhoff and Kiverstein 2020 → THEORY-2585 same). Directive unchanged (CASE-163, THEORY-1294 still cited).
- QUESTION-264: took off 4; nothing moves (Werner and Hardt → THEORY-2635 same; Kirchhoff and Kiverstein → NOTE-2516 same; Petersson → NOTE-2524 same; Gallagher 2013 → THEORY-2633 same, its bullet says "in dated notes there", now stale). Rule read literally: the entry the note names; THEORY-2585 and THEORY-2624 also exist for two of these readings and do not name the host.
- THEORY-813: took off 3 (Poole → NOTE-2099 bullet; Dandi → THEORY-2170 bullet; Yang, Steinhardt and Hu → THEORY-2185 bullet).
- CLAIM-830: took off 2 (Broido and Clauset → THEORY-2172 bullet; Merton → THEORY-2178 bullet). LEFT Clauset, Shalizi and Newman: it draws a consequence for how the claim is tested (entry must be read from the dynamics, not a fitted cross-section). Directive: dropped THEORY-2172, THEORY-2178, TERM-145.
- CLAIM-847: took off 1 (Ansuini and colleagues → THEORY-2189 bullet). LEFT Stringer and colleagues: it supports the attribution and adds a restriction (Corollary 3.1), with a correction to CLAIM-848. Directive: dropped THEORY-2189, line removed.
- NOTE-456: took off 1 (Jurgens and Kirchhoff → NOTE-2460 already names it as background and a parallel). LEFT De Jaegher, Di Paolo and Gallagher: it answers in part the host's first open question and gives C4's figures.
- NOTE-689: LEFT both. Baik, Ben Arous and Péché corrects the host's own comparison with BBP (they differ in kind, not constant); Crutchfield and Feldman draws a consequence from Hypothesis 1 (infinitary process, no finite HMM), the filer's inference.
- THEORY-246: took off 2 (Yang, Steinhardt and Hu → THEORY-2185 bullet; McDermott and colleagues → NOTE-2138 bullet).
- QUESTION-091: LEFT both. Azizpour et al. offers itself as evidence on the question (readout sets the best distance from criticality; THEORY-2168 bears_on it); Natschläger et al. sharpens the question (a measured branching ratio must say whether it counts perturbations or activity).
- CLAIM-653: took off 1 (Gauthier et al. → NOTE-1742 already names it, same words). LEFT Ivern and Carbonell: "a weak bearing", names a mechanism a defender of the "shared product" premise would need to rule out (an objection).
- CLAIM-424: took off 2 (Gallagher and Petracca 2022 → NOTE-2462 same; Hurley 2008 → NOTE-2466 same).
- CLAIM-821: took off 2 (Cai and colleagues → THEORY-2188 bullet; Clauset, Shalizi and Newman → THEORY-2173 bullet). Directive: dropped THEORY-2173 and THEORY-2188, both lines removed.
- THEORY-106: took off 2 (Wang, Wu and Fan → THEORY-2186 bullet; Dandi and colleagues → THEORY-2170 bullet).
- CLAIM-1448: took off 1 (Weiser → NOTE-2571 same). LEFT Hayes 1997: "Supports, by contrast"; no precedent for disjunctive retention, which agrees with the claim.
- CLAIM-1711: took off 1 (Roelofs et al. → NOTE-2482 same). LEFT Dwork et al.: it gives Theorem 20, an approximate max-information bound far below the pure bound the claim's budget uses, which the claim's argument needs.
- THEORY-2407: LEFT both. Krier "qualifies" and checks the promote_when (not met); Drexler "conditions it". Both argue a bearing.
- QUESTION-024: took off 1 (von Oswald et al. → NOTE-2426 same, "analogy").
- THEORY-334: LEFT Gillett et al.: it relays a control the entry does not report (central fixation, about three times longer), which the host's evidence lacks.
- DISTINCTION-020: took off 1 (Rust 2025 → NOTE-2461 same, "a contrast that exposes a gap in the paper").
- TERM-080: took off 1 (Petersson 2017 → NOTE-2524 same, background).
- NOTE-1988: took off 1 (Dambre et al. → NOTE-2244 same, contrast).
- NOTE-1513: LEFT Howard, Gagné and Bureau: "a qualification of the index this reading relies on".
- NOTE-1530: LEFT Martela and Ryan: it bears out the host's keying worry.
- NOTE-1315: took off 1 (Čater, Čater and Ivašković → NOTE-2305 same, a different triad).
- QUESTION-517: LEFT Crutchfield and Feldman: a caution the question must meet (which 2-D excess-entropy definition; finite-window estimates).
- QUESTION-299: took off 1 (Syropoulos et al. → NOTE-2315 bullet).
- NOTE-1499: LEFT Metzinger: a precursor of the host's own point, with the unclarity that bears on it.
- NOTE-2263: took off 1 (Barabási and Albert, and the chapter → NOTE-2272 and NOTE-2270 already name it, same).
- NOTE-1188: took off 1 (Lee et al. → THEORY-2191 bullet). Directive: dropped THEORY-2191, line removed.
- NOTE-458: took off 1 (Lewis-Martin → THEORY-2567 bullet; NOTE-2453 already has it).
- THEORY-520: took off 1 (Jurgens and Kirchhoff → NOTE-2460 same).
- Krier (2026), NOTE-2450 (no THEORY named in the notes): took off 5, nothing moves, since NOTE-2450's bearing list already sorts each host the same way: QUESTION-487 (background), CLAIM-1696 (qualifies), THEORY-1784 (parallels, no edge; the note said "background, consistent"), THEORY-1735 (qualifies), THEORY-2409 (qualifies). NOTE-2450 gives the categories but not the notes' pages; the lead may want them added. LEFT THEORY-2398: "Opposed", with an unresolved `rivals` judgement left to the owner.
- CLAIM-2018: took off 1 (Pellis et al. → NOTE-2585 same, "parallels, in dated notes on each": now stale).
- THEORY-1227: took off 1 (Wang and Slotine → NOTE-2096 bullet).
- LIT-858: took off 1 (Yang → THEORY-2193 bullet). Directive: dropped THEORY-2193, line removed.
- THEORY-2086: took off 1 (Yang → THEORY-2193 bullet). Directive: dropped THEORY-2193, line removed.
- LIT-2467: took off 1 (Ivern and Carbonell → NOTE-2309 lists it as a neighbour, "pity mechanics"; counted the same).
- CASE-485: took off 1 (Fredericksen et al. → NOTE-2557 same, contrast; the case's own "What it cannot show" already disclaims Ophiocordyceps).
- CLAIM-175: took off 1 (Slaby → NOTE-2454 same).
- TERM-237: LEFT Segundo-Ortin: the note says it "bears on this term's clause" on contestability.
- CLAIM-1284: took off 1 (Petracca and Gallagher 2025 → NOTE-2458 same, background).
- CLAIM-984: took off 1 (Martin-Löf → THEORY-2307 bullet). The note carried its own directive (THEORY-2307, CLAIM-1289), gone with it; neither code is cited in the host any more.
- TERM-140: took off 1 (Shalizi and Moore → THEORY-2205 bullet). Directive: dropped THEORY-2205 and CLAIM-861, both lines removed.
- CLAIM-664: LEFT Harman: it bears on the claim's argument (Harman keeps no links for their cost, not for lack of weights; the record sits between his two theories).
- THEORY-2051: LEFT Poole and colleagues: "background, with a qualification" of the account's framing of the chaotic phase.
- THEORY-2037: took off 1 (Brown and colleagues → NOTE-2160 bullet).
- QUESTION-081: took off 1 (Chen et al. → NOTE-2127 bullet).
- THEORY-187: took off 1 (Chen et al. and Poole et al. → NOTE-2127 and NOTE-2099 bullets).
- CLAIM-838: took off 1 (Cai and colleagues → THEORY-2188 bullet). Directive: dropped THEORY-2188, line removed.
- THEORY-997: took off 1 (Anguita and colleagues → NOTE-2159 bullet).
- THEORY-2572: took off 1 (Gallagher 2013 → THEORY-2633 bullet; THEORY-2633 names it only as a later account that builds on it).
- THEORY-803: took off 1 (Broido and Clauset → THEORY-2172 bullet). Directive: dropped THEORY-2172, line removed.
- THEORY-2133: took off 1 (Dandi and colleagues → THEORY-2170 bullet).
- QUESTION-492: LEFT Chen et al.: it qualifies the source the question rests on, says the owner's hunch is untested, and offers a measure.
- CLAIM-795: LEFT Bak, Tang and Wiesenfeld: "supports the sandpile addition with a caution" on "no positive feedback", and leaves a grounds question open.
- THEORY-549: took off 1 (Guizzardi → NOTE-2592 bullet).
- CLAIM-258: took off 1 (Carnap → NOTE-2110 bullet).
- THEORY-1072: took off 1 (Carnap → NOTE-2110 bullet).
- CLAIM-328: took off 1 (Pham → NOTE-2455 same, background).
- CLAIM-188: took off 1 (Lau et al. → NOTE-2239 same).
- CLAIM-1024: LEFT Dwork et al.: it answers LEAD-362 for this claim and argues the claim's last clause omits a term (CLAIM-1736): a qualification of the wording.
- CLAIM-800: LEFT: Bui and colleagues "supports by example", and Atigh's independent measure is the kind the claim asks for.
- CLAIM-840: LEFT Beck and Cohen: "support 'What it does not say'".
- CLAIM-769: LEFT Mitzenmacher: "adding a case", a further instance of the claim's mechanism.
- CLAIM-731: took off 1 (Frischmann and Benesch → NOTE-2359 same).
- CLAIM-431: LEFT Scarantino et al.: "Qualifies"; it argues the claim's objection stands for sincerity and does not reach credibility.
- CLAIM-2017: took off 1 (Godfrey-Smith → NOTE-2586 and NOTE-2584 same, parallels).
- THEORY-055: LEFT Scarantino: "a use", keeping Frijda's readiness as what is communicated, answering LEAD-313's first question.
- THEORY-431: took off 1 (Gingrich et al. → THEORY-2196 same, "respects the current fluctuation theorem"). Directive: dropped THEORY-2196, line removed.
- THEORY-992: took off 1 (Peng, Kleinberg and Garg → THEORY-2692 bullet). Directive: dropped THEORY-2692, line removed.
- THEORY-071: LEFT Rust: "qualifies the account", reads asymmetry and normativity differently, names a counterexample candidate (Parkinsonian tremor) and checks the promote_when.
- THEORY-1693: LEFT Caliari: agrees with the account's first half on a second data set (evidence), promote_when checked.
- THEORY-731: took off 1 (Song, Ahn and Yun → NOTE-2250 same, background and parallel).
- THEORY-2548: took off 1 (Drexler → THEORY-2561 same: "the conditional reading ... that THEORY-2548 develops").
- THEORY-662: took off 1 (Dorsch et al. → NOTE-2307 same).
- THEORY-1560: took off 1 (Nystrom → NOTE-2566 same, background).

### Status notes

- LEAD-036: took off "done" (reason to status_note: owner's word, met in a simulation before ADR-195, CASE-343, CLAIM-921, what remains). LEFT "carried out by simulation": the lead's run report.
- LEAD-105: took off "done" (status_note: CASE-404, CLAIM-1030, CLAIM-1138/CLAIM-1199, what remains). LEFT "carried out on one small network": run report.
- LEAD-094 (Open): took off both. "done" is stale (the lead was reopened the same day), dropped; "reopened" → status_note (criterion is the CLAIM-1058/CLAIM-1088 choice argued in ARG-220). Its closing sentence, "The closing note above stands as the record of the work done", went with it; the work done is in the batch-read note, which stays.
- QUESTION-092: LEFT both. 2026-10-28 carries the answer's content (what CLAIM-485 says; the bridge narrows CLAIM-284); 2026-10-29 is cited by the remaining note of 2026-11-11 ("which the note of 2026-10-29 above leaves to it").
- LEAD-048, LEAD-122, LEAD-134, LEAD-129, LEAD-142, LEAD-123, LEAD-078: LEFT, the leads' run reports (status Open, no status change in them).
- LEAD-030: took off "closed" (status_note: LEAD-252's recomputation pass, CASE-367 reproduces, CASE-367 stays Proposed on one sentence, what remains).
- LEAD-090: took off "done" (status_note: CASE-363, CLAIM-947, CLAIM-948, what remains).
- CASE-346: LEFT. Misclassified: a rerun check ("No status change") that also argues the case belongs on the promotion list.
- CLAIM-130: LEFT "promoted": its second paragraph carries content beyond the status (QUESTION-030's split; this claim answers QUESTION-296).
- CLAIM-027: LEFT "status review": the status has since changed (Active), but the note holds the only record in the host that CLAIM-089 was answered (CLAIM-482) and Rejected; the body still says CLAIM-089 and CLAIM-024 are "both still open". It carries a correction the prose needs.
- CLAIM-359: LEFT "Active, not Proposed": a correction of the three notes above it.
- CLAIM-368: took off "promoted" (status_note: what it stands on, why THEORY-232, THEORY-052 and THEORY-217 corroborate rather than ground it under ADR-058, CLAIM-347 and CLAIM-357 rest on it).
- THEORY-1099, THEORY-1049, THEORY-1103: took off "promoted, and the wider thesis filed beside it" (status_note each: ADR-065, the NOTE that read it, the wider THEORY that keeps the old promote_when).

### Counts

- no-relation: 105 on the list; 74 taken off, 31 left. 34 THEORY/NOTE bullets above, for 33 notes (THEORY-187's one note gave two); for the other 41 taken off, the reading named in the note already names the host with the same judgement.
- status: 25 on the list; 10 taken off (9 reasons to status_note, on LEAD-036, LEAD-105, LEAD-094, LEAD-030, LEAD-090, CLAIM-368, THEORY-1099, THEORY-1049, THEORY-1103; 1 stale reason dropped, LEAD-094 "done"), 15 left (10 run reports or misclassified notes, 5 carrying argument or corrections).
- Host files edited: 68. No version bump, no history item.
- Readings whose bullet now says "dated note(s) there/on each", now stale for a host: NOTE-2530 (CLAIM-528), THEORY-2633 (QUESTION-264), NOTE-2585 (CLAIM-2018), NOTE-2315 (QUESTION-299), NOTE-2592 (THEORY-549). Not on my list, so not edited.
```

## For the retro

- **Went right: the edits were done by script, by exact heading.** A
  small script deleted each note by its exact `## ` heading and then
  recomputed the retired-citations directive against the rest of the
  file. That kept 74 deletions mechanical and caught 15 directive codes
  that would otherwise have been left uncited. A second pass checked that
  no directive deleted *with* a note (several notes carry their own
  directive inside the section) left a still-cited code uncovered.
- **Went wrong: a rewrap script destroyed two files, and I caught it.**
  The first two `status_note` blocks were wrapped with Python `textwrap`,
  which splits at hyphens ("pre-" / "registration", which a YAML folded
  scalar reads back as "pre- registration"). The regex I wrote to rewrap
  them used DOTALL, so `.*` ran to the end of the file, and LEAD-036 and
  LEAD-105 were folded whole into their `status_note`. A later diff check
  of added lines showed it. I restored both from `git show HEAD:` (a read,
  not a checkout; neither file had uncommitted changes before mine) and
  redid the edits. Lesson: check a file's diff right after a scripted
  edit, not at the end; and never use DOTALL with `.*` on a line-based
  pattern.
- **Wrong theory: the shared tree's `git diff` is my diff.** My first
  sanity check ran over every modified file under record/ and reported
  files I never touched (CLAIM-074, CLAIM-106, …): other workers' edits.
  I scoped the checks to the hosts on my list. A worker's check in a
  shared tree has to start from its own file list.
- **A judgement for the brief.** "Find the reading's THEORY (or its NOTE
  when it has no THEORY), named in the note" can be read two ways. I read
  it as "the entry the note names". On that reading QUESTION-264's
  Kirchhoff and Kiverstein note and its Petersson note move nothing,
  because NOTE-2516 and NOTE-2524 already name the host. THEORY-2585 and
  THEORY-2624 exist for those readings, do not name the host, and got no
  bullet. If the lead meant "the reading's THEORY whether named or not",
  those two need bullets, and the same check is owed on the other
  NOTE-only cases.
- **The classifier's misses ran one way.** The `no-relation` guess was
  wrong for 31 of 105 notes. Nearly all were notes headed or tagged "no
  edge" whose bodies say "supports", "qualifies" or "adds a case". The
  phrase "no edge" or "no relation written" often means only that no
  relation *field* was written (as the brief warns). A sharper classifier
  would key on the bearing word ("parallel", "background", "contrast",
  "analogy") rather than on "no edge". For `status`, the ten "carried
  out" run reports on leads are a separate kind the classifier should not
  label `status` at all.
- **Readings that say "dated note there" go stale when the note goes.**
  Five readings' bullets point at the notes this sweep removed. The sweep
  that moves the judgement to the reading should also rewrite that
  pointer, or the brief should say whose job it is.

FILES

record/cases.d/CASE-485.md
record/claims.d/CLAIM-1284.md
record/claims.d/CLAIM-1448.md
record/claims.d/CLAIM-1696.md
record/claims.d/CLAIM-1711.md
record/claims.d/CLAIM-175.md
record/claims.d/CLAIM-188.md
record/claims.d/CLAIM-2017.md
record/claims.d/CLAIM-2018.md
record/claims.d/CLAIM-258.md
record/claims.d/CLAIM-328.md
record/claims.d/CLAIM-368.md
record/claims.d/CLAIM-424.md
record/claims.d/CLAIM-528.md
record/claims.d/CLAIM-653.md
record/claims.d/CLAIM-731.md
record/claims.d/CLAIM-821.md
record/claims.d/CLAIM-830.md
record/claims.d/CLAIM-838.md
record/claims.d/CLAIM-847.md
record/claims.d/CLAIM-984.md
record/distinctions.d/DISTINCTION-020.md
record/leads.d/LEAD-030.md
record/leads.d/LEAD-036.md
record/leads.d/LEAD-090.md
record/leads.d/LEAD-094.md
record/leads.d/LEAD-105.md
record/literature.d/LIT-2467.md
record/literature.d/LIT-858.md
record/notes.d/NOTE-1188.md
record/notes.d/NOTE-1315.md
record/notes.d/NOTE-1988.md
record/notes.d/NOTE-2263.md
record/notes.d/NOTE-456.md
record/notes.d/NOTE-458.md
record/questions.d/QUESTION-024.md
record/questions.d/QUESTION-081.md
record/questions.d/QUESTION-264.md
record/questions.d/QUESTION-299.md
record/questions.d/QUESTION-487.md
record/terms.d/TERM-080.md
record/terms.d/TERM-140.md
record/theory.d/THEORY-1049.md
record/theory.d/THEORY-106.md
record/theory.d/THEORY-1072.md
record/theory.d/THEORY-1099.md
record/theory.d/THEORY-1103.md
record/theory.d/THEORY-1227.md
record/theory.d/THEORY-1560.md
record/theory.d/THEORY-1735.md
record/theory.d/THEORY-1784.md
record/theory.d/THEORY-187.md
record/theory.d/THEORY-2037.md
record/theory.d/THEORY-2086.md
record/theory.d/THEORY-2133.md
record/theory.d/THEORY-2409.md
record/theory.d/THEORY-246.md
record/theory.d/THEORY-2548.md
record/theory.d/THEORY-2572.md
record/theory.d/THEORY-431.md
record/theory.d/THEORY-520.md
record/theory.d/THEORY-549.md
record/theory.d/THEORY-662.md
record/theory.d/THEORY-731.md
record/theory.d/THEORY-803.md
record/theory.d/THEORY-813.md
record/theory.d/THEORY-992.md
record/theory.d/THEORY-997.md
