<!-- scratch/manuscripts/developmental-dynamics-of-evaluation/04-telling-the-processes-apart.md -->

# 4. Saturation, Overfitting and Capability Told Apart

## What fresh evaluations separate, and what they do not

**Summary.** CLAIM-1801 says three processes are superimposed in a benchmark's history and that independent evaluations are needed to separate them. This chapter reports what the record found when it read the five published works its study names. Fresh evaluations separate capability development from adaptive depreciation, but by kind: a re-collected test set shows whether the depreciation term grew, and leaves its level confounded with a distribution gap; an i.i.d. hidden split measures the level itself (ARG-306, Proposed). On ImageNet and CIFAR-10, the decade's gains transferred to re-collected test sets, with no growing adaptivity gap (THEORY-2420, Active); on Kaggle, public–private gaps were about a point or less, detectable at large n (THEORY-2619, Proposed). Resolution exhaustion is measured separately, as compression of top scores against a size-dependent noise term, by an index whose test-size effect is partly built in (THEORY-2634, Proposed; CASE-475, Active). An association of that index with benchmark age decides nothing about what drives depreciation (ARG-292, Rejected). And a survey of thousands of state-of-the-art curves describes their shapes without separating their causes (THEORY-2579, Proposed). No study measures all three processes on one benchmark; that is the pending study's task (LEAD-361, Open).

## 4.1 The decomposition

The record's support judgment writes the decomposition the fresh evaluations rely on. "Write the reused-set score as capability plus an adaptivity term. A fresh evaluation of the same models removes the adaptivity term and adds, if the fresh set differs in distribution, a distribution term" (ARG-306).

So there are two kinds of fresh evaluation, and they remove different things:

- **A re-collected test set**, built by repeating the original data collection, removes the adaptivity term and may add a distribution term, since the new set may differ slightly in distribution from the old.
- **An i.i.d. hidden split**, drawn from the same pool as the reused split and never shown, removes the adaptivity term and adds nothing, because it has no distribution difference.

That is the whole of the method's logic. What it yields depends on which kind one has.

## 4.2 Re-collected test sets: ImageNet and CIFAR-10

> *THEORY-2420. Active. An account filed in advance of reading, corrected at promotion after the work was read (NOTE-2532, Read).*

"Recht, Roelofs, Schmidt and Shankar rebuilt test sets for CIFAR-10 and ImageNet by following the original data-collection procedures and evaluated many published models on them; accuracy fell by several to more than ten percentage points, yet the models' order was largely kept and accuracy on the new sets was close to a linear function of accuracy on the old, so gains on the original test sets mostly transferred; they attribute the drop mainly to the new sets' slightly harder distribution, finding no adaptivity gap growing from years of reuse, without excluding a roughly constant one" (THEORY-2420).

The reading confirms the details: "drops of 3–15 points on CIFAR-10 and 11–14 on ImageNet, the order 'almost exactly preserved', new accuracy linear in original with slopes 1.69 and 1.11 (bootstrap intervals above 1), and the drop attributed to the distribution gap" (THEORY-2420, its note of 2026-12-08). And one precision the original account lacked: "the authors say their experiments 'do not exclude all variants' of adaptive overfitting, in particular a roughly constant drop for every model (p. 11), and on ImageNet the gap is in fact close to constant" (THEORY-2420).

**What the slope shows.** "Had later, more tuned models gained by adaptivity, the gap would grow with reused accuracy; it does not, so the decade's leaderboard growth was capability" (ARG-306). The record's check on the published table: on the eight ImageNet rows, the gap between original and new accuracy has slope −0.007 against original accuracy, "about 11–12 points throughout", and the published full-testbed fit implies a gap falling from 13.6 points at 60% to 10.3 at 90%; on CIFAR-10 the gap falls steeply, slope −0.73 (CASE-475). "Prototypical adaptive overfitting predicts a gap that grows with original accuracy" (CASE-475), and none does.

**What it leaves confounded.** "The ImageNet gap is near-constant (CASE-475), and a constant term is either a uniform adaptivity penalty or the distribution gap; the authors say so" (ARG-306). That is the precise sense of the outline's sentence that "a re-collected set anchors the change of the depreciation term but not its level" (CLAIM-1801, its note of 2026-12-08).

## 4.3 Hidden i.i.d. splits: Kaggle

> *THEORY-2619. Proposed. The account of the work as read (NOTE-2482, Read); offered to replace an earlier anticipated account (THEORY-2449, Proposed) that overstates the finding.*

"Roelofs, Shankar, Recht, Fridovich-Keil, Hardt, Miller and Schmidt treat the private split of 120 Kaggle classification competitions, scored once and i.i.d. with the public split contestants saw all along, as a fresh evaluation of the submissions adapted to the public one; in the 34 accuracy competitions private accuracy tracks public along the diagonal, gaps among the top tenth of submissions reach about one percentage point, and the public–private differences exceed what an idealized random-split null allows in most of the four largest competitions, while the competitions with large gaps have small or non-i.i.d. test splits; so test-set reuse produced detectable but small overfitting" (THEORY-2619).

The earlier anticipated account said the differences were "consistent with sampling noise" in most competitions (THEORY-2449); the reading found that at the finest level they usually exceed it, and "Which entry the record holds is the owner's call" (THEORY-2619's summary).

**What the record's check adds.** "Under Roelofs and colleagues' random-split null, the standard deviation of public minus private accuracy is 0.08–0.25 points in three of the four largest accuracy competitions and 0.9 in the fourth, so the one-point public overestimate in competition 3788 is about four standard deviations" (CASE-475). So the adaptivity gap on Kaggle is "real at large n (four null SDs) and small in size (about a point)" (CASE-475).

**What it shows.** "No distribution term, so the public–private difference is the adaptivity term itself, measured per submission: about a point or less, detectable at large n (CASE-475), with capability gains on the public board carried to the private one" (ARG-306). This is the one design on the record that measures the *level* of depreciation directly.

**Its scope.** "For Kaggle, yes under the authors' stated assumption that contestants did not overfit the private split through the unlabeled test inputs" (ARG-306). And competitions last weeks or months; "A field's years-long reuse of a test set, with results passing through papers, is the case CLAIM-1801 is about and neither study observes in progress" (ARG-306).

## 4.4 What the two designs show together

> *ARG-306. Proposed. The filing assistant's support judgment.*

"Recht and colleagues' re-collected test sets and Roelofs and colleagues' private Kaggle splits are fresh evaluations of models adapted to a reused one. Both separate the community's capability development from adaptive depreciation in part: a slope above 1 of fresh on reused accuracy, or private scores tracking public ones, shows that leaderboard gains were capability and that no growing adaptivity gap accumulated. Only the i.i.d. private split also measures the level of the adaptivity gap; a re-collected set leaves a constant adaptivity penalty confounded with the distribution gap. So CLAIM-1801's requirement of fresh evaluations is supported, with the qualification that the kind of fresh evaluation decides how much of the depreciation term it anchors" (ARG-306).

Its critical questions make two further points that this work needs.

- It supports CLAIM-1801's *method*, not its picture. "The rival in the claim's defeated_if, that histories are capability alone, is not refuted by these readings: both find adaptive overfitting small. They support the claim's method (separate by fresh evaluation), not that depreciation is large" (ARG-306).
- It supports only two of the three processes. "The decomposition into three processes is supported only for capability against adaptivity; resolution exhaustion is untouched here" (ARG-306).

This is the most important empirical fact in the work, and it cuts against the work's own picture: where adaptive depreciation has been measured directly, it is small. The mathematics of chapter 2 says how bad it *could* be; the measurements say it *was not*, on these benchmarks and in these access regimes. One of the entries that A filed anticipated exactly this: "Counting evaluations alone may overestimate adaptive dependence, and a theory must explain resilience as well as decay" (CLAIM-1749).

Why the gap between the worst case and the measured case? The record does not say. The drafter notes two candidate explanations the record's entries make available, neither tested. First, the theorems bound an analyst who chooses each query to exploit earlier answers; a field's researchers mostly do not, since they are trying to improve their methods, not to fit the test set. Second, the max-information a field acquires from a reported accuracy is small: a score reported to one decimal place reveals few bits. These are the drafter's suggestions, offered as what LEAD-361's estimation phase would need to tell apart.

## 4.5 Resolution exhaustion, measured separately

> *THEORY-2634. Proposed. The account of the work as read (NOTE-2503, Read).*

"Akhtar, Reuel and colleagues score 60 text benchmarks for language models with an index of how closely the top five scores of one leaderboard snapshot cluster relative to a size-dependent standard error (n_eff = n^0.5); 29 score high or very high; the share saturated rises from 42.9% under 24 months to 54.5% over 60 months, a trend not significant alone; adoption proxies do not predict the index once age is controlled; in a joint Bayesian regression age and test-set size are the most consistent effects, while private test sets (4 benchmarks), output format and templating show none; expert curation goes with lower saturation at comparable ages" (THEORY-2634).

The record reads this as the third process measured: "Its outcome is lost resolution among top models, not loss to adaptive overfitting; the age effect is cross-sectional and weak; and the test-size effect is partly built into the index" (THEORY-2634's summary).

**The check.** The record computed the index from its published formulas on illustrative scores: a 5-point top-five spread at 90% accuracy on 1,000 items scores 0.70 with the paper's α = 0.5 and about 0 with the nominal n; at n = 100 and 10,000 the same spread scores 0.89 and 0.32; so "under α = 0.5 a spread of 3.4 nominal standard errors scores 'high', and at a fixed spread the index falls with n by construction, so part of the reported test-size effect belongs to the measure" (CASE-475). The check uses "the paper's formulas on illustrative scores, not its benchmarks" (CASE-475).

**Why it does not decide the exposure question.** A's entry on exposure named this study as a rival to compare (CLAIM-1749). Read, it is not one, and the record rejected the inference that it is:

> *ARG-292. Rejected. The filing assistant's support judgment, rejected as an inference.*

The inference was that the association of saturation with age "would tell against CLAIM-1749's thesis that adaptive exposure predicts depreciation better than calendar age. It does not: their outcome is score compression among top models, which measures lost resolution whatever its cause, not loss to adaptive overfitting; their age effect is cross-sectional and not significant alone; and their exposure proxies are citations and report appearances, not evaluations or disclosures" (ARG-292). The critical question that fails it: "Does the measure measure what it is said to? No, for this conclusion … compression arises equally from adaptive overfitting, contamination, a capability ceiling or a small test set" (ARG-292). And "If exposure drives depreciation, exposure accumulates with age, and the index rises with age whichever clock is causal" (ARG-292). "The work remains useful … as an operationalization of resolution exhaustion, the third of CLAIM-1801's processes, not of depreciation" (ARG-292).

The outline's sentence states the lesson: "An association of saturation with age does not decide what drives depreciation, because saturation is not depreciation" (OUTLINE, §4). That is CLAIM-1801's separation of the second and third processes, used.

## 4.6 Curves without causes

> *THEORY-2579. Proposed. The account of the work as read (NOTE-2495, Read).*

"Ott, Barbosa-Silva, Blagec, Brauner and Samwald curate 3,765 computer-vision and NLP benchmarks from Papers With Code and cluster 1,079 state-of-the-art trajectories of 654 benchmarks into continuous growth (460), saturation or stagnation with near-ceiling values early (378) and stagnation followed by a burst (241)" (THEORY-2579). "It describes shapes; the authors name technological stagnation, waning research intensity and a reached ceiling as causes of a plateau and do not tell them apart, and the study has no fresh evaluation to separate capability gains from adaptive overfitting" (THEORY-2579's summary).

This is evidence for CLAIM-1801's premise, not its conclusion: a large survey of trajectories, by itself, cannot separate their causes. The record reads it as "a parallel to the claim's premise that the trajectory cannot do it" (CLAIM-1801, its note of 2026-12-08). A fifth reading adds a related caution: the state-of-the-art front is an extreme-value statistic whose values move with the number of submissions, a concern another study remarks on "without measuring it" (CLAIM-1801's note, on NOTE-2521).

## 4.7 What remains: all three on one benchmark

The outline's gap: "No study measures all three on one benchmark (LEAD-361)". The record's readings confirm it. The re-collection measures the growth of depreciation; the hidden splits its level; the saturation index measures exhaustion on different benchmarks; the trajectory survey measures none. A's study would put them together, and its first phase names what a reconstruction needs: "all reported results (not only state-of-the-art ones, since the frontier is an extreme-value statistic that rises with the number of attempts), submission and publication activity, the evaluation-access regime, sample size, resource budgets, fresh re-evaluations, and the inheritance of the techniques behind each gain" (LEAD-361). Its estimation phase proposes "a hierarchical state-space model across communities with capability and benchmark-specific adaptation as separate latent processes, anchored by the fresh evaluations" (LEAD-361).

Its results would test this chapter's argument in a specific way. If the state-space model, anchored by fresh evaluations, recovers a depreciation term that is small and flat, the work's picture of depreciating infrastructure is at most a description of worst cases. If it recovers one that grows with exposure, the picture has evidence. Either outcome would bear on CLAIM-1801's method, which the readings already support.

## 4.8 What the chapter does and does not establish

It establishes, as Proposed support judgments on read evidence, that fresh evaluations separate capability from depreciation by kind (ARG-306), that on two image benchmarks and on Kaggle the measured adaptive overfitting is small (THEORY-2420; THEORY-2619; CASE-475), and that a saturation index associated with age is not evidence about what drives depreciation (ARG-292, Rejected as an inference).

It does not establish that any benchmark's history has been decomposed into all three processes, or that depreciation is large anywhere. It establishes the method's feasibility and the evidence's modesty.
