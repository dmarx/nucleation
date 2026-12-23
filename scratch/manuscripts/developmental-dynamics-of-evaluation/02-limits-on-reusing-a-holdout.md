<!-- scratch/manuscripts/developmental-dynamics-of-evaluation/02-limits-on-reusing-a-holdout.md -->

# 2. Information-Theoretic Limits on Reusing a Holdout

## Protecting an evaluation from revision does not protect its validity

**Summary.** This chapter states the mathematics on which the work's account of depreciation rests, and the thesis A drew from it. For statistical estimation, the record has read two companion papers that prove three things: bounded max-information between data and an analysis's output bounds the chance that the analysis overfits; differentially private answers stay valid for queries chosen adaptively from earlier answers; and a mechanism that consults its holdout only through noisy thresholds can check many adaptive queries with a holdout that grows only logarithmically in their number, on conditions the record has since stated exactly (THEORY-318; THEORY-2462; THEORY-2463; CLAIM-1968). From the same papers, exact answers on a fixed sample can be made wrong after linearly many queries, and an unaltered, protected holdout reported exactly can certify a classifier at chance as 63% accurate (ARG-297, on NOTE-2512 and NOTE-2519). A's thesis is the generalization: "Protecting an evaluation channel from revision by the process it evaluates is insufficient to preserve its corrective capacity" (CLAIM-1736, Proposed, interpretive). The step from statistical queries to evaluation channels in general is a stated generalization with conditions (ARG-297, Proposed). The chapter ends with the thesis's overlap with the work on the organization of ignorance.

## 2.1 Two ways an evaluation can be compromised

The program's earlier results on protected evidence asked whether a system can rewrite, reject or control the evidence it is evaluated against. In a simulated sensor network, revision improves accuracy "only when it answers to beacons whose position and channel the revision can neither rewrite nor refuse" (CLAIM-1183, Active, demonstrated, in that construction). A's observation was that the reusable holdout asks something else: "whether a system can progressively accommodate itself to that evidence through repeated interaction, without altering it" (CLAIM-1736). So A split evaluative integrity into four dimensions:

| Dimension | Failure it addresses |
|---|---|
| Evidential independence | The evaluated process selects its own evidence. |
| Authority independence | It rewrites or rejects its evaluator. |
| Reference calibration | The protected reference is itself wrong. |
| Information-exposure control | It adaptively overfits a protected reference. |

(CLAIM-1736, A's table.) "The first three are developed in the record; the fourth has mathematical support (THEORY-318) not yet tied into the architectural account. In A's words: 'Evaluative validity can be a consumable organizational resource even when the underlying evidence is not consumed.'" (CLAIM-1736).

The fourth dimension is this work's subject. Its claim is that a reference can be perfectly protected, never rewritten, never refused, correctly calibrated, and still lose its power to tell real improvement from accommodation, because what it reveals each time it is consulted is information the evaluated process can use.

## 2.2 What the mathematics proves

The record's mathematical ground for the fourth dimension is a set of readings of the reusable-holdout work. Their standings differ, and the text gives each.

> *THEORY-318. Active. Re-derived from the supplementary material (read in NOTE-848, Skimmed).*

"A bound k on the max-information between a dataset and an analyst's chosen statistic multiplies by at most 2^k the probability that the statistic overfits that dataset, and an ε-differentially private mechanism on datasets of n points keeps k at most log₂e·εn, whatever the distribution on datasets" (THEORY-318). Its reading was of the supplementary material only, "the main text was not reached" (THEORY-318's summary), and the two results it states "were checked" there.

> *THEORY-2462. Active. An account filed in advance of reading, at the owner's direction; confirmed when the paper was read (NOTE-2519, Read).*

The NeurIPS paper's account: Dwork and colleagues "define the max-information between a dataset and the output of an analysis, show that bounding it bounds the probability that an adaptively chosen analysis behaves on the data as it would not on fresh data, that pure differential privacy and short description length both bound it and that the bounds compose; their Thresholdout mechanism consults the holdout only when the training and holdout estimates differ by more than a noisy threshold, then returns a noised holdout value, so that many adaptive queries can be checked with a holdout whose size grows only logarithmically in the number of queries, given a budget of queries whose training estimates are in fact more than τ/2 off" (THEORY-2462).

> *THEORY-2463. Active. An account filed in advance of reading; confirmed when the paper was read (NOTE-2512, Read).*

The STOC paper's account: "when each answer to a statistical query on a sample is computed by a differentially private mechanism, an analyst who chooses later queries using earlier answers still receives answers close to the population values with high probability, a transfer from privacy to generalization; with it, computationally efficient mechanisms answer a number of adaptively chosen queries growing roughly quadratically in the sample size, where returning the empirical values directly can overfit after a number of queries roughly linear in it" (THEORY-2463).

Both accounts were filed before the papers were read, under the owner's direction of 2026-12-04, and "are confirmed" by the reading of 2026-12-08 (CLAIM-1736, its note of 2026-12-08).

**The negative result.** The reading supports two facts that carry A's thesis. The record's support judgment states them with their page references: "Exact empirical answers on a fixed sample can be made wrong after a number of queries linear in its size, 'a single round of adaptivity' enough (STOC §1.1, p. 3)"; and "A holdout kept apart from training and never altered, but reported exactly to an analyst selecting variables, reports 'accuracy of over 63%' where none above 50% is possible (NeurIPS §5, p. 21)" (ARG-297, Proposed). The second is an experiment, and its point is exact: the holdout was protected and unchanged; what depleted it was what was reported from it.

**The positive result.** "Validity is restored by limiting what each answer reveals about the sample (bounded max-information, differential privacy), not by protecting the sample from change" (ARG-297). This is the converse the thesis needs: exposure is the operative variable, and controlling it restores validity.

## 2.3 Thresholdout's guarantee, as proved

The record checked the proof of the guarantee the outline's mechanisms rely on, and found it holds on conditions its earlier statement had left out.

> *CLAIM-1968. Proposed; demonstrated; thesis. The filing assistant's; the paper's proof "checked step by step"; numerical checks in CASE-474.*

"Thresholdout's guarantee holds as Theorem 25 of the NeurIPS paper proves it: with T = 3τ/4 and σ = τ/(96 ln(4m/β)) fixed in advance, an arbitrary adaptive analyst's m statistical queries are each answered within τ of their true means, with probability 1 − β jointly, for every answer given before B queries have had training estimates more than τ/2 off, on an i.i.d. holdout of size O(ln(m/β)/τ²)·min{B, √(B ln(m/(τβ)))}" (CLAIM-1968).

The three conditions it adds are the budget ("It covers only answers given before B queries have overfit the training set by more than τ/2"), the number of queries fixed in advance ("σ depends on m, so the number of queries must be fixed before the first, and m ≥ B"), and a corrected form of the bound (CLAIM-1968). The outline asked whether this answers the record's open question on Thresholdout (QUESTION-196, Open). It does: the question asks whether Thresholdout keeps every one of m adaptive queries within τ "on a holdout whose size grows only logarithmically in m", and CLAIM-1968 answers "yes", holding "for fixed B" (CLAIM-1968). The question's status has not been changed, which is a status change for the owner; the answering claim is itself Proposed. Its one clause first taken as stated, the transfer theorem behind the second branch of the bound, has since been read and checked: it "holds as Dwork and colleagues use it", except that Lemma 24's explicit constant "80 falls short of what the route needs by up to 8.5% where n1 < n0, which in Theorem 25 needs a budget B of 10⁵ or more; 87 covers it", and "The O-form of Theorem 25's bound is unaffected" (CLAIM-2001, Proposed, demonstrated; NOTE-2556, Read; CASE-501).

**What the guarantee costs.** The case behind CLAIM-1968 gives the sizes: "At τ = β = 0.05, Thresholdout's proven sufficient holdout is 6.9·10⁷ points for B = 10 and m = 10³ and grows only by a factor 2.8 to m = 10¹²; it beats a fresh holdout per query only past m ≈ 10⁴ for B = 1, 10⁵ for B = 10 and 10⁶ for B = 100" (CASE-474, Active). So the guarantee is asymptotically strong and practically expensive; the entry says so: "Not that Thresholdout's constants are practical" (CLAIM-1968). The papers' experiments used parameters "lower than the values necessary for the proof" (CLAIM-1968, quoting them).

**A gap in a companion proof.** The same reading found that a lemma in the STOC paper's written proofs is false as stated, by an exact counterexample at k = 2, n = 10,000, p = 0.5: "the moment is 0.250025 and the bound 0.2500008" (CLAIM-1970, Proposed, demonstrated). The theorems' conclusions "are not shown false", and the pure-privacy transfer "which carries Thresholdout's guarantee, does not use the lemma" (CLAIM-1970). For this work the finding is a caution about building on the papers: the guarantees it uses stand; one route to a related guarantee has a gap the record has not seen repaired.

**The leaderboard mechanism.** The outline lists a second mechanism that releases a score only for a significant improvement, A's "the Ladder": "Blum and Hardt define a leaderboard's error as the gap between the reported best score and the true performance of the best submission so far, and propose the Ladder, which releases a new score only when a submission beats the previous best by more than a threshold and reports it rounded, keeping that error growing only logarithmically in the number of submissions even against adaptive submitters" (THEORY-2470). This is an anticipated account of a work the record has not read, and it is Proposed. This draft cites it as the mechanism A named and not as an established result.

## 2.4 The thesis, and its generalization

> *CLAIM-1736. Proposed; interpretive; thesis. A's wording.*

"Protecting an evaluation channel from revision by the process it evaluates is insufficient to preserve its corrective capacity: the informational consequences of repeated interaction with it must also be governed, since an unchanged, independently maintained reference can lose its ability to tell genuine improvement from adaptive accommodation, so evaluative validity can be consumed when the evidence is not" (CLAIM-1736).

Its defeater is scoped: "adaptive reuse of an unchanged protected reference is shown not to reduce its ability to discriminate improvement from accommodation under the conditions the record's evaluations meet" (CLAIM-1736).

**The generalization and its conditions.** The papers prove the thesis for statistical queries on i.i.d. samples. Whether it holds of evaluation channels in general is the step the record holds as a Proposed support judgment, with four critical questions answered (ARG-297):

- "**Are the instances typical of the class generalized to?** They are evaluation channels in the claim's sense: a reference the evaluated process cannot rewrite, consulted repeatedly, whose verdicts feed the process's next choice."
- "**Is the property the instances share the one claimed?** Yes for the core … so exposure is the operative variable, not tampering."
- "**Are there counter-instances?** Evaluations whose verdicts do not feed the evaluated process's choices, or which are scored on fresh data each time, are not depleted; the claim's scope must exclude them."
- "**Does the generalization reach beyond the statistical setting?** Not by the papers' proofs, which need i.i.d. samples and [0, 1]-valued queries. For an evaluation of arguments or schemas, depletion needs a sense in which the reference is a sample of what it is meant to represent and the process can tune to its particulars. Where that holds, the mechanism transfers" (ARG-297).

For this work's subject the conditions are close to met. A machine-learning benchmark *is* a sample of what it stands for, and a research field *can* tune to its particulars, since results on it feed the choice of the next method. So ARG-297's last condition, the one that keeps the argument Proposed for the program's own evaluations, is less of an obstacle for benchmarks than for evaluations of arguments. What is not met in general is the i.i.d. condition across the field's history: methods are not chosen by one analyst from one sequence of answers, and the test set is not consulted only through a mechanism with a stated max-information bound. That gap between the theorem's analyst and a field's many hands is where chapter 3's conditions and chapter 5's exposure measure come in.

## 2.5 What the chapter does and does not establish

It establishes, from read papers, that exact reuse of a fixed sample can overfit after linearly many adaptive queries and that controlling what is revealed restores validity (THEORY-2462; THEORY-2463; ARG-297), and, by the record's check, the conditions under which Thresholdout's guarantee holds (CLAIM-1968).

It does not establish that any benchmark has depreciated by this mechanism. The theorems bound what *can* happen to a statistical guarantee under adaptive reuse; whether it did happen to a given benchmark is measured in chapter 4, and the measurements find it small. And it does not establish CLAIM-1736 beyond statistical estimation: that is ARG-297's generalization, Proposed.

## 2.6 The overlap with the organization of ignorance

This work's README flags an overlap. CLAIM-1736 is also used by the program's work on the organization of ignorance, in its section on protected evidence and epistemic self-government, where it is the second of two objections to a principle of the owner's: that a system's ability to correct itself depends "on how evidence, evaluation and authority are coupled, and on what the system is prevented from rewriting or rejecting" (CLAIM-1024, Proposed, the owner's). The first objection is that a protected beacon that is itself miscalibrated "drives the network's error to the beacon's own error while keeping it internally consistent" (CLAIM-1185, Active, demonstrated, in its model). The record keeps the two apart: Thresholdout's guarantee "is a statement about the distribution the holdout is drawn from: a holdout drawn from P′ ≠ P certifies answers about P′, however well it is protected and however little is disclosed from it", so "controlling exposure, the remedy for the failure CLAIM-1736 names, does nothing for miscalibration: the two failures are independent, as CLAIM-1736's table of dimensions has them" (CLAIM-1185, its note of 2026-12-08). That work's outline says its section "must keep them as two objections".

This work keeps them apart too. It develops only the fourth dimension, information-exposure control, and its consequences for a field's benchmarks: a bound (chapter 3), measurements (chapter 4), clocks (chapter 5) and governance (chapter 8). It does not restate the third dimension, reference calibration, except to say that a fresh evaluation drawn from a different distribution, as a re-collected test set is, introduces exactly the calibration term that the depletion mechanism does not (chapter 4).

Which work should state CLAIM-1736 as its own is an open question for the owner. The drafter's suggestion, not a decision: the work on the organization of ignorance states it as an objection to a principle of self-correction, and needs only its qualitative content; this work needs its quantitative development and builds on it. So the claim's statement could live in either, and its development here.
