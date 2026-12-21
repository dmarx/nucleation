# Upkeep-notes sweep, shard f (2026-12-21)

Brief: upkeep-notes-sweep v1, applying ADR-tmpupk01. List: 129 notes on 102 host files
(98 marked `no-relation`, 31 marked `status`). Edits are in /home/user/nucleation
(branch claude/upkeep-study), unstaged, for the lead to commit.

## Counts

| Kind (as listed) | Listed | Taken off | Left | Reason to status_note |
|---|---|---|---|---|
| no-relation | 98 | 72 | 26 | — |
| status | 31 | 12 | 19 | 11 |

- **no-relation, taken off: 72.** 64 of them give THEORY bullets (69 bullets, five notes
  covering two readings); 8 move nothing, the reading's THEORY already naming the host
  with the same judgement. Left 26: the body argues a bearing (a written bears_on, a
  confirmation, "supports", "bears out", an answer to the host's open question) or raises
  a qualification or objection.
- **status, taken off: 12.** 11 reasons written as `status_note` (LEAD-053, LEAD-093,
  LEAD-084, LEAD-052, LEAD-180, LEAD-135, LEAD-171, CLAIM-313, THEORY-1101, THEORY-1109,
  THEORY-1104); one dropped as stale (LEAD-053's "done" of 2026-12-09, the lead being
  Open again after the "reopened" note of the same date). Left 19: 12 lead run reports,
  4 promotions with evidence weighed (CLAIM-329, CLAIM-331, CLAIM-275, CLAIM-113),
  CLAIM-443 (why its test is unrun), and 2 that are no status change at all (THEORY-265's
  re-run, CASE-285's simulation).
- **Directive edits:** 17 hosts lost a code from `pattern-ok-file: retired-citations`
  (16 whole lines removed, CLAIM-824's kept with one code dropped). Two notes carried
  their own file directive in the body; it went with the note.
- No `version` bump, no `history` item, no status changed.

The per-line log, the THEORY bullets and the picks are in the copy of {OUT} below.

## Files edited (73)

- record/cases.d/CASE-303.md
- record/cases.d/CASE-432.md
- record/claims.d/CLAIM-1165.md
- record/claims.d/CLAIM-1365.md
- record/claims.d/CLAIM-1395.md
- record/claims.d/CLAIM-157.md
- record/claims.d/CLAIM-162.md
- record/claims.d/CLAIM-1643.md
- record/claims.d/CLAIM-212.md
- record/claims.d/CLAIM-277.md
- record/claims.d/CLAIM-287.md
- record/claims.d/CLAIM-294.md
- record/claims.d/CLAIM-313.md
- record/claims.d/CLAIM-327.md
- record/claims.d/CLAIM-329.md
- record/claims.d/CLAIM-331.md
- record/claims.d/CLAIM-418.md
- record/claims.d/CLAIM-673.md
- record/claims.d/CLAIM-692.md
- record/claims.d/CLAIM-802.md
- record/claims.d/CLAIM-822.md
- record/claims.d/CLAIM-824.md
- record/leads.d/LEAD-052.md
- record/leads.d/LEAD-053.md
- record/leads.d/LEAD-084.md
- record/leads.d/LEAD-093.md
- record/leads.d/LEAD-135.md
- record/leads.d/LEAD-171.md
- record/leads.d/LEAD-180.md
- record/literature.d/LIT-1330.md
- record/literature.d/LIT-2401.md
- record/notes.d/NOTE-1262.md
- record/notes.d/NOTE-1293.md
- record/notes.d/NOTE-1443.md
- record/notes.d/NOTE-1907.md
- record/questions.d/QUESTION-058.md
- record/questions.d/QUESTION-260.md
- record/questions.d/QUESTION-284.md
- record/questions.d/QUESTION-515.md
- record/questions.d/QUESTION-603.md
- record/terms.d/TERM-058.md
- record/terms.d/TERM-151.md
- record/terms.d/TERM-229.md
- record/theory.d/THEORY-078.md
- record/theory.d/THEORY-081.md
- record/theory.d/THEORY-086.md
- record/theory.d/THEORY-1070.md
- record/theory.d/THEORY-1101.md
- record/theory.d/THEORY-1104.md
- record/theory.d/THEORY-1109.md
- record/theory.d/THEORY-1275.md
- record/theory.d/THEORY-1605.md
- record/theory.d/THEORY-169.md
- record/theory.d/THEORY-1830.md
- record/theory.d/THEORY-2025.md
- record/theory.d/THEORY-2103.md
- record/theory.d/THEORY-2229.md
- record/theory.d/THEORY-2259.md
- record/theory.d/THEORY-228.md
- record/theory.d/THEORY-2395.md
- record/theory.d/THEORY-2483.md
- record/theory.d/THEORY-2565.md
- record/theory.d/THEORY-265.md
- record/theory.d/THEORY-380.md
- record/theory.d/THEORY-420.md
- record/theory.d/THEORY-452.md
- record/theory.d/THEORY-612.md
- record/theory.d/THEORY-661.md
- record/theory.d/THEORY-663.md
- record/theory.d/THEORY-740.md
- record/theory.d/THEORY-743.md
- record/theory.d/THEORY-782.md
- record/theory.d/THEORY-790.md

## Copy of {OUT} (/tmp/claude-0/s/891547216263/scratchpad/upkeep/sweep-out-f.txt)

````text
# Sweep f — upkeep notes (ADR-tmpupk01), worker f, 2026-12-21

## THEORY bullets, for each reading's "## Parallels" section

Format: `THEORY-NNN | - HOST-CODE: <the parallel, with its page>`. The reading's THEORY is the one whose
`source` is the note's LIT, or the LIT of the NOTE the note names. None of these THEORY entries has a
"## Parallels" section yet (only three in theory.d do); the lead creates it. Where a reading has several
THEORY entries, the pick is by section; picks are listed under "Picks and overlaps".

THEORY-2671 | - CLAIM-1365: a parallel on availability alone: availability is graded by estimated need, independent of any truth-value; nothing on standing or fidelity.
THEORY-2665 | - CLAIM-1365: a parallel for separating availability from what is kept: storage strength, which "once accumulated is never lost" (p. 42), and retrieval strength, which alone fixes recall (pp. 42-44), are separate variables with separate dynamics; nothing on fidelity as representation or on standing.
THEORY-2676 | - CLAIM-1365: a parallel: a slice is a view for one purpose, and the original program keeps its standing.
THEORY-2678 | - CLAIM-1365: a parallel: a displaced register's value stays live and correct in memory, its availability changed and its standing not.
THEORY-2584 | - CLAIM-418: background and a parallel, not support: units of agency "can overlap" and persons "participate in different units", and "collective agency does not require collective preferences" (p. 165); nothing of perspectives, and since participation is grounded in "a collective agent, of which I am merely a part" (p. 165) it does not show rational participation without a collective agent (ARG-293).
THEORY-2633 | - CLAIM-418: a parallel for part 2: one legal judgment is distributed across a lay judge, experts and the institution's rules (manuscript p. 5), so the boundary of the cognitive process and that of the judging agent differ; nothing on agency.
THEORY-2592 | - CLAIM-418: a parallel for part 1, background for part 2: an ethos gives no group action until members accept it and act for the group's reason (p. 16; formal roles, p. 17), so it is not by itself an agent; the agent's boundary in its cases is the formal one (p. 14), not argued in general.
THEORY-2576 | - QUESTION-260: background: identifying as a team member is "an agency transformation from an individual agent to a team (or group) agent" (p. 189), assumed rather than given conditions; QUESTION-603 and QUESTION-604 carry what it bears on.
THEORY-2585 | - CLAIM-329: background: it rejects modelling cultural transmission as "transmission of information among individuals" (p. 6), consonant with transmission of an organization, but says nothing of what keeps a collective the same through turnover.
THEORY-2679 | - CLAIM-329: a parallel: formal reproduction, form without the parent's matter (pp. 14-15), is causal transmission without material continuity; the divide of persisting through turnover from reproducing something new (p. 20; LIT-4336, p. 58) places the claim's own divide, transmission against resemblance, within continuation.
THEORY-2675 | - CLAIM-1395: a parallel: a spilled value must still be stored "at each definition point" and reloaded "at each use" (§5, p. 100), so a demoted item stays wired to everything that uses it.
THEORY-2191 | - THEORY-1275: background: the authors place themselves in the line reading training's stages as the Bayesian posterior's transitions and name the link to SGD as their main gap, as THEORY-1275's comparison of SGD's chain with critical sample sizes does.
THEORY-2160 | - THEORY-1275: background: the paper cites it as its only empirical precedent, transitions of SGD and the posterior "reflected as sudden changes in the estimated LLC" (§5), and extends the coefficient to stages of transformer training.
THEORY-2168 | - CASE-303: background: a branching network of the case's kind driven by Poisson input, its transition at λ = 1, using the subcritical regime for computation; nothing on the cascade-size distributions the case computes.
THEORY-2177 | - CASE-303: a contrast: a power law from a supercritical branching process killed at a geometric generation, exponent 1 + κ with κ = ln[1/(1 − p)]/ln μ, where the case's s^(−3/2) needs the process exactly critical.
THEORY-2044 | - THEORY-265: a parallel: high-density regions of a network synchronize fast and act as leaders for sparse ones (p. 23), the same within-module-first ordering in a deterministic setting.
THEORY-2307 | - TERM-151: a parallel: one form of judgement, a ∈ A, read both as "a is an element of the set A" and as "a is a method of fulfilling (realizing) the intention (expectation) A" (p. 5), so the direction of fit belongs to the reading of the judgement, not its form, as the term's criterion has it.
THEORY-2188 | - QUESTION-515: background, leaves it open: an explicit population form for the "forces" half of A29 §2's particle picture, an alignment field and a partition field that is a mean field through the representation's density; nothing on activity or criticality.
THEORY-2186 | - THEORY-420: background: Theorems 2 and 9 are "no outliers" results for random-weight conjugate kernels whose input has no spikes, a random-matrix null for feature spectra beside THEORY-420's for weight spectra; Proposition 35 gives one outlier after a few gradient steps, only above a threshold.
THEORY-2162 | - THEORY-420: a parallel and a contrast: Xu cites THEORY-420's source for the same divergence of magnitude and consequence "inside the network", but removes a final-state component along the unembedding's least-amplified directions, whose singular values "decline smoothly" with no gap, so its effect rests on no outlier mechanism.
THEORY-2159 | - THEORY-420: a parallel: the paper cites THEORY-420's source and LASER (LIT-3012), which removes small singular components to improve a model.
THEORY-2669 | - THEORY-380: a parallel: garbage collection written as a fixed point of a monotone system over the object graph, tracing its least solution and reference counting its greatest (§3.2); THEORY-380's provenance is a least fixed point of the same kind, and CLAIM-1389's retention join a third.
THEORY-2677 | - THEORY-380: a parallel: liveness stated as Datalog-style rules saturated to their least model (L4 §3), with Datalog implementations of program analysis cited.
THEORY-2595 | - THEORY-663: a parallel for LEAD-313's question of honest and dishonest emotional signalling: a feigned anger display "naturally mean[s] anger and consequently express[es] it, whether or not anger is actually instantiated" (p. 177), and credibility rests on control precedence and reputational costs (pp. 180-181), a mechanism by which sham versions can be discounted.
THEORY-2328 | - THEORY-663: a parallel: people use displays of emotion strategically, "such as expressing sadness to solicit help" (p. 185).
THEORY-2301 | - CLAIM-331: a parallel: slow behavioral states that bias fast movement are metastable basins in a transfer operator's slow eigenvectors, slowness as an operational mark of a behavioral level; where the gap between fast and slow rates is wide, a single-resolution analysis misses the slow level.
THEORY-2187 | - TERM-058: background: SURD is a predictive measure relative to a stated information set, in this term's sense, and names its shortfall a "causality leak"; in its turbulence case conditional Granger causality does "not support the hypothesis of a forward energy cascade".
THEORY-2564 | - THEORY-612: a parallel: it relays Woodward's Independent Fixability, "causal dependency relations satisfy IF, whereas non-causal dependency relations such as constitution and supervenience manifestly do not" ("Mutual manipulability reformulated"), the principle THEORY-612 uses to deny that a whole and its parts are causally related; not evidence for its niche-construction argument.
THEORY-2573 | - QUESTION-603: background: fn 11 (p. 40) reports that Petersson (2007, LIT-3814) bases causal agency on Hurley's unit of activity and departs from it, "All causal agents are not units of activity in Hurley's sense"; nothing on when taking part is rational for a constituent.
THEORY-2573 | - THEORY-2483: a parallel: fn 9 (p. 37), after Elder-Vass, grants that Luhmann's self-perpetuating communications may meet closure but says the account "either struggles to satisfy the second, interactional asymmetry condition, or is at least conspicuously silent on how it would do so", a different ground from Mingers' doubt about literal self-production.
THEORY-2158 | - NOTE-1907: background: the capacity bound is met with equality only under fading memory, a state that forgets its initial condition, for which the contraction and the echo state property discussed in NOTE-1907 are the usual sufficient conditions.
THEORY-2215 | - NOTE-1262: a contrast: identification decomposed into cognitive, affective and evaluative dimensions after Wang (2017), without NOTE-1262's better-validated hierarchy of self-definition and self-investment; its "evaluative" items sit closest to centrality and satisfaction, so its finding that evaluative identity works through commitment may be a self-investment finding.
THEORY-2225 | - NOTE-1293: a parallel: the same group's measure of felt responsibility to future generations, there correlating with consideration of future consequences (r = .54) and future-self continuity (r = .21) as the outcome of self-oriented prospection, in NOTE-1293 the frame a moral reframing appeals to.
THEORY-2220 | - NOTE-1443: background: an earlier source of NOTE-1443's river-bed and water-cycle arguments, with the same verdict, "there is a single constraint, and then, no organisational closure" (pdf p. 9).
THEORY-2178 | - LIT-1330: a parallel: the Matthew effect is a status-confirming loop in science's reward system, recognition that "can be converted into an instrumental asset" (p. 57), "a special application of the self-fulfilling prophecy" (p. 61); LIT-1330's rankings are a measured, public loop of the same kind.
THEORY-2550 | - CASE-432: a contrast: Krier relies on "human approval, consumer demand, and legal liability" to set the direction of selection (p. 17) and on iterative correction (p. 23); the case, as A reports it and unverified, is a regulated sector where dependence made correction too costly to come in time, which bears on the assumption that correction stays affordable as dependence grows.
THEORY-2549 | - CLAIM-1643: a parallel: the Principle of Least Authority, permissions "narrowly attenuated ... for the exact set of tasks at hand" (p. 18) whatever the agent can do, is the claim's point that competence does not carry jurisdiction, as an engineering rule rather than a claim about justification.
THEORY-2549 | - THEORY-661: background Krier leans on: he quotes Simon on near-decomposability as "a major facilitating factor enabling us to understand ... such systems" (p. 9), as THEORY-661 reads him, and paraphrases subassemblies as adapting faster "because failures stay localized" (p. 11), which THEORY-661's separation of fast and slow dynamics supports only loosely.
THEORY-2549 | - THEORY-2395: a mixed parallel: it criticizes cooperative-AI and dealmaking scenarios for treating AI as "an 'other'" (p. 2), citing that literature and not THEORY-2395, shares the multi-agent emphasis (Leibo, p. 20; market design, p. 24), and treats cooperation among AI systems as protocol and harness design, not the systems' own capability.
THEORY-2685 | - QUESTION-284: a parallel: in conflict discourses "Actors in this regard are likewise constituted in discourses; one does not pre-exist the other" (Theorising), relations constituting the entities they relate, asserted from Foucault, not shown.
THEORY-2044 | - THEORY-1070: a parallel: with no uncoupled dynamics the coupled system converges to the initial average (Ex. 4.7), the Laplacian consensus THEORY-1070 generalizes to sheaves.
THEORY-2193 | - CLAIM-802: a contrast: the transition is a dynamical instability of a detached probe's loss at a saddle, nothing like training carrying out a blow-up.
THEORY-2191 | - CLAIM-802: background: its transitions are posterior mass moving between two regions U and V; no resolution appears.
THEORY-2193 | - THEORY-782: background: modular-addition grokking read as a probe's crossing near step 40, a plateau, and an escape driven by weight decay (τ ∝ WD^−1.23, six points); nothing of a critical training fraction.
THEORY-2219 | - LIT-2401: background: the review catalogues the design features whose demand effects LIT-2401 estimates and reports none of their effects, which it names as the field's gap.
THEORY-2476 | - CLAIM-277: a contrast from agent supervision: a supervisor whose trust is outcome-only memory is miscalibrated when one failure can have different causes, over-penalizing transient failures and under-reacting to persistent weakness; it bears neither on the claim's point that durable authority need not be primitive nor on the entrenchment loop.
THEORY-2672 | - CLAIM-294: a parallel: Karen's case (pp. 33-35) has the claim's structure, the same current beliefs calling for different revisions with and without the remembered report behind them, as does the order of inference (pp. 59-60); Harman's conclusion differs from the claim's use: a bounded reasoner should revise without the missing state.
THEORY-2031 | - THEORY-086: a parallel: the mean-field covariance recursion is the layerwise kernel recursion behind THEORY-086, at initialization; the identification is the reader's, not the paper's.
THEORY-2062 | - THEORY-169: background for TERM-131: in-context learning keeps no state beyond the sequence; on THEORY-169 conditioning and per-sequence weight updates differ in what is kept, not in kind, so retention is the test of whether it is learning.
THEORY-2009 | - QUESTION-058: a parallel: one answer to where learned structure comes from is the parameterization's own symmetry plus gradient noise, which pulls units toward exact copies with no data symmetry; the sets are redundancies, not structure of the data.
THEORY-2009 | - THEORY-790: a parallel: the same mechanism class as stochastic collapse, applied to a different symmetry.
THEORY-2188 | - CLAIM-822: background: a population energy for contrastive representations on a compact manifold, with experiments in two and three dimensions; nothing on concentration of measure in high dimension.
THEORY-2077 | - THEORY-2025: a parallel: the lazy, pretraining-dependent regime is reuse with little adaptation, optimal under complete overlap of the fine-tuning task's features with the pretrained ones; an analogy, not evidence about MAML.
THEORY-2598 | - THEORY-2103: a rival route that need not conflict: understanding of others' actions built from motor control circuits run in reverse reaches goals and means and leaves false belief to "language-based theorizing" (p. 18), the later end of THEORY-2103's sequence; it discusses Meltzoff's "like me" stages (p. 10), not joint attention.
THEORY-2172 | - CLAIM-824: a parallel: lognormal-like degree tails are common, and the paper names neither Gibrat nor multiplicative growth.
THEORY-2576 | - THEORY-1605: a parallel: team membership split in two, "an agency transformation from an individual agent to a team (or group) agent" and adopting "the team's preferences as her own" (p. 189), identification against preference adoption rather than perspective-taking against self-transformation; what the transformation buys can be had without it (p. 196).
THEORY-2179 | - CLAIM-692: a contrast and background: 1/f spectra read as the signature of "a self-organized critical state of minimally stable clusters of all length scales" (p. 384), the inference from 1/f structure to mechanism that CLAIM-692 denies for field recordings; the sandpile's own spectra are ω^(−1.58) in 2D and ω^(−1.1) in 3D (p. 384), and it concerns sandpiles, not neural data.
THEORY-2687 | - CLAIM-287: a parallel from another tradition: identity cannot split or merge (p. 124, the separation requirement taken from Gupta), the claim's reason run the other way: continuity that "can branch and merge" is "not an identity relation".
THEORY-2004 | - CLAIM-212: a parallel, not evidence: an order defined by agreement across every admissible measure, with incomparability where they disagree (§§81–82), as Blackwell's is across decision problems.
THEORY-2004 | - THEORY-452: a parallel: comparative confirmation holds where every regular confirmation function agrees (§§80–81), a supervaluation over admissible measures, as THEORY-452's is over precisifications.
THEORY-2569 | - CLAIM-1165: a parallel: a group may "evolve over time by adopting new goals" and persists "as long as there is still an overarching goal that remains" (p. 111, fn 39), with no account of the means by which goals are revised, which is where CLAIM-1165 locates identity.
THEORY-2295 | - CLAIM-157: a parallel: each community's order parameter obeys a closed equation at any coupling between communities (eq. 15), so closure of a collective variable does not wait on a weakly coupled block, the nonlinear counterpart of CLAIM-388 and the gap QUESTION-218 asks about.
THEORY-2605 | - CLAIM-162: background: flow sampled at work, where the longer-run stake is present by design; it does not measure whether any interest is overridden, so it does not test the conjecture.
THEORY-2590 | - CLAIM-162: background: flow taken as the challenge-skill quadrant, "the conditions that facilitate flow, rather than the actual experience of flow"; it does not measure whether any interest is overridden.
THEORY-2167 | - THEORY-081: a parallel: priors for sloppy models put point masses on nested boundary models, the optimal prior's atoms "lie only at the boundaries" (§5), prior changes of the kind THEORY-081 treats, the Savage–Dickey point mass among them; the review does not compute evidences this way.
THEORY-2163 | - THEORY-740: a parallel: THEORY-740's plateaus wait at the origin of a product parameterization, a singular point of the kind treated (w = 0, v = 0), and end in an escape whose time is of order the log of the inverse initial scale.
THEORY-2164 | - THEORY-740: a contrast: the long plateau is a noise-driven random walk along a line of equivalent models, an attracting set with a basin of positive measure left only by fluctuation, not THEORY-740's singular-point plateau.
THEORY-2072 | - THEORY-228: a parallel: downstream error bounded by how well the label agrees with a graph, the task's local consistency over an explicit pre-training graph for a nearest-neighbour classifier, a weaker and asymptotic counterpart of THEORY-228; HaoChen and colleagues are not cited.
THEORY-2151 | - THEORY-743: a parallel: statistical complexity identified with the entropy of the minimal compression of the past that keeps the predictive information, framed as an information bottleneck (§5.2, §6); THEORY-743's result that bottleneck optima coarsen the causal-state partition is the precise form of that sketch.

## Picks and overlaps

- THEORY-2595 for THEORY-663: pick: of THEORY-2595, THEORY-2311, THEORY-2609 from LIT-3285.
- THEORY-2220 for NOTE-1443: NOTE-2311 already names NOTE-1443 so.
- THEORY-2550 for CASE-432: pick: §4.3 and §5; NOTE-2450 already lists CASE-432 as a contrast.
- THEORY-2549 for CLAIM-1643: pick; NOTE-2450 already lists CLAIM-1643 as a parallel.
- THEORY-2549 for THEORY-661: pick; NOTE-2450 already lists THEORY-661 as a parallel.
- THEORY-2549 for THEORY-2395: pick; NOTE-2450 already lists THEORY-2395 as a parallel.
- THEORY-2687 for CLAIM-287: pick: of THEORY-2687, THEORY-2689 from LIT-4346.
- THEORY-2004 for CLAIM-212: pick: of THEORY-2004, THEORY-2017 from LIT-2818.
- THEORY-2004 for THEORY-452: pick, as above.
- THEORY-2295 for CLAIM-157: NOTE-2385 already names CLAIM-157 so.
- THEORY-2160, THEORY-2162, THEORY-2159, THEORY-2677: their NOTEs (NOTE-2248, NOTE-2249, NOTE-2251, NOTE-2567) already name the host with the same judgement; the THEORY entries do not, so the bullets are given.

## Nothing moves (the reading's THEORY already names the host with the same judgement)

- [77] TERM-229 — THEORY-2572 (Petracca and Gallagher 2025)
- [78] THEORY-2259 — THEORY-2262 (Rondon, Kawaguchi and Jhala)
- [79] CLAIM-673 — THEORY-2565 (Gallagher and Petracca 2022)
- [103] CLAIM-327 — THEORY-2288 (Müller)
- [105] THEORY-1830 — THEORY-2196 (Gingrich et al.)
- [106] THEORY-2565 — THEORY-2633 (Gallagher 2013)
- [109] THEORY-078 — THEORY-2161 (Song, Ahn and Yun)
- [112] THEORY-2229 — THEORY-2626 (Hurley 1994)

## Log, by line of the list

Taken off (no-relation): 1 3 4 5 7 8 9 12 13 14 20 21 22 23 24 25 28 29 31 32 33 34 35 37 47 49 50 51 52 55 57 58 60 63 64 66 68 69 70 71 72 73 74 77 78 79 80 81 82 83 84 85 86 87 88 89 90 92 93 94 95 99 100 102 103 105 106 107 108 109 111 112

Left (no-relation), with the reason:
- [2] CLAIM-1365 Harman: says it "supports part of the claim" and maps four passages onto the claim (A27 §9's capsule).
- [6] CLAIM-418 Rust: part 3 — Rust takes the stronger side the claim declines; a tension with the host.
- [10] QUESTION-260 Lewis-Martin: supplies a candidate criterion; a bears_on relation is written (THEORY-2567).
- [11] QUESTION-260 Hurley 2003: a bears_on relation is written (THEORY-2584).
- [19] CLAIM-1395 Dijkstra et al.: argues the claim's barrier is unavoidable — a bearing.
- [27] TERM-151 Rondon et al.: a qualification of the term's criterion ("and is checked").
- [30] QUESTION-515 Toner and Tu: bears on the criterion "What would count as an answer" cites (CLAIM-842).
- [36] THEORY-663 Alexander: confirms the record's reading of the multiparty section — corroboration.
- [48] LEAD-043 von Oswald: offers a candidate for one of the lead's categories.
- [53] NOTE-442 Howard et al.: answers the note's open question, in the negative.
- [54] NOTE-1502 Martela and Ryan: confirms the note's test ("is right").
- [56] QUESTION-507 Crutchfield and Feldman: a methodological caution for the question's point 2.
- [59] THEORY-677 Metzinger: a case of the move the account criticizes, argued.
- [61] NOTE-2240 Gutenkunst et al.: bears out the letter's citation and corrects its spectral picture (TERM-140).
- [62] THEORY-278 Yang, Steinhardt and Hu: attacks the model the account is derived in — an objection to its basis.
- [65] CLAIM-1430 Krier: "A bearing the reader did not name", a qualification.
- [67] THEORY-173 Krier: agreement, weighed against the host's promote_when.
- [75] CLAIM-1628 Slaby: qualifies — a route of loss the claim does not consider.
- [76] CLAIM-470 Kolmogorov: the contrast names what the calculus lacks; weighed in ARG-245.
- [91] CLAIM-798 Dandi et al.: consistent with the weak reading, bears out A32 §6.
- [96] CLAIM-1185 Dwork et al.: "makes formal this claim's point"; answers LEAD-362; THEORY-318 points to this note.
- [97] CLAIM-733 Tempe: "A bearing, with no relation written".
- [98] CLAIM-829 Beck and Cohen: "support this reading's contrast".
- [101] CLAIM-075 Leffler: argues the record's split closes Leffler's route (CLAIM-988 rests on the host).
- [104] CLAIM-283 Scarantino: answers LEAD-313's question at length and weighs the defeater.
- [110] THEORY-2556 Drexler: "Bears on it".

Taken off (status): 17 (stale: LEAD-053 was reopened; dropped with the note), 18 40 42 44 46 114 118 125 127 128 129 (reason to status_note).

Left (status), with the reason:
- [15] CLAIM-329: carries the argument answering the note of 2026-10-30.
- [16] [39] [41] [43] [45] [113] [115] [116] [117] [119] [120] [121] LEAD-053, LEAD-093, LEAD-084, LEAD-052, LEAD-180, LEAD-007, LEAD-128, LEAD-051, LEAD-040, LEAD-189, LEAD-133, LEAD-026: a lead's run report.
- [26] THEORY-265: a re-run with its results, not a status change.
- [38] CLAIM-331, [124] CLAIM-275, [126] CLAIM-113: evidence weighed at promotion.
- [122] CASE-285: how the design was carried out and the choices made; no status change.
- [123] CLAIM-443: says why its test is still unrun.

Directive edits after deletion (codes no longer cited outside the directive): THEORY-1275 (line removed: THEORY-2191); CASE-303 (THEORY-2177); QUESTION-515 (THEORY-2188); THEORY-380 (CLAIM-1389); CLAIM-331 (THEORY-2301); TERM-058 (THEORY-2187); CLAIM-802 (THEORY-2193, THEORY-2191); THEORY-782 (THEORY-2193); CLAIM-294 (THEORY-2672); CLAIM-822 (THEORY-2188); CLAIM-824 (THEORY-2172 dropped, line kept); CLAIM-692 (THEORY-2179); CLAIM-162 (THEORY-2605, THEORY-2590); THEORY-081 (THEORY-2167); CLAIM-327 (THEORY-2288); THEORY-1830 (THEORY-2196); THEORY-740 (THEORY-2164). The notes [28] TERM-151 and [78] THEORY-2259 carried their own file directive inside the note body; it went with the note, its code being cited nowhere else in the host.
````

## For the retro

- **Went right: reading each note whole, by script, with the reading's entry beside it.**
  One extractor printed each note and checked whether the reading's THEORY already names
  the host. Judging 129 notes took one pass, and the deletions were applied by a second
  script from the list of judged lines. That kept the edits mechanical: section bounds,
  directive pruning only for codes that the deletion left uncited.
- **Wrong theory: "the reading's THEORY is named in the note."** Most notes name only
  the NOTE (and LIT). The THEORY exists all the same, and only its `source` LIT finds
  it: NOTE `paper:` → LIT → THEORY `source:`. Searching for theories that cite the NOTE
  gave a list of neighbours, not the reading. I found this out when NOTE-2096 turned up
  in ten theories. Some LITs have two or three THEORY entries (Krier, Carnap, Scarantino,
  Guizzardi), and the pick is a judgement; I listed the picks.
- **Wrong theory: "nothing moves when the reading names the host."** Several readings'
  NOTEs (NOTE-2248, NOTE-2249, NOTE-2251, NOTE-2311, NOTE-2385, NOTE-2450, NOTE-2567)
  already name the host with the same judgement, but their THEORY does not. The brief
  says the THEORY, so I gave bullets and flagged the overlap. If the lead counts the NOTE
  as the reading, those bullets can go.
- **The classifier's error is mostly one-directional.** 26 of 98 "no-relation" notes
  argue a bearing. The tell is in the first sentence ("supports", "bears out", "is right",
  "answers", "Relation: … bears_on", "A bearing"), not in the heading's "read". "status"
  was right about the kind more often, but 12 of its 31 are lead run reports, which the
  brief keeps. A classifier that recognised "carried out" on a LEAD as a run report would
  save the next sweep from reading them.
- **Hazard for the lead:** CLAIM-313's new status_note mentions the section heading "How
  CLAIM-310 could answer", whose code `luria link --fix` may want to link. LEAD-053 keeps
  its run report of 2026-11-22. The "reopened" note's line "The closing note above stands
  as the record of the work done" is gone with both notes. One curation entry
  (record/curation.d/2026/12/08/192353.md) mentions the deleted Krier note on CLAIM-1643.
  It is a dated log, so I left it.
- **Structure:** no reading THEORY has a "## Parallels" section yet (only three in
  theory.d do). Adding one section to 50-odd THEORY entries is a sweep of its own.
- **Went wrong (process):** the lead said to write files with the file tool. I assembled
  this findings file and the tree edits (note deletions, status_note insertion) with
  Python and shell scripts. The scripts changed only the listed hosts, and every changed
  front matter parsed as YAML afterwards. Still, it was not the tool the lead named.
