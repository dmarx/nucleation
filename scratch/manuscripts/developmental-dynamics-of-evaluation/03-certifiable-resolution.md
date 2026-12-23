<!-- scratch/manuscripts/developmental-dynamics-of-evaluation/03-certifiable-resolution.md -->

# 3. Conditional Laws of Declining Certifiable Resolution

## A bound on adaptive exposure fixes the finest improvement a benchmark can certify

**Summary.** This chapter states the work's one quantitative result and its conditions. If an adaptively selected statistic, bounded in [0, 1], has at most k bits of max-information about an i.i.d. evaluation sample of n points, the one-sided error certifiable at confidence 1 − β is τ_cert = √((k ln 2 + ln(1/β))/(2n)); inverted, a target resolution τ allows at most k_max = (2nτ² − ln(1/β))/ln 2 bits of exposure, and R(t) = k_max − k(t) is the remaining budget (CLAIM-1711, Proposed, demonstrated, A's). The chapter gives the derivation as the entry gives it, A's illustration as the record checked it, and three further illustrations of the drafter's computed from the same formula. It then states what the bound is and is not: a sufficient condition for certification, a law of certifiable resolution and not of realized utility, resting on a constant-leak hypothesis that has no test. Its empirical face is a meta-analysis's recommended minimum test size, which estimates no max-information (NOTE-2482).

## 3.1 The bound

> *CLAIM-1711. Proposed; demonstrated; thesis. A's, from the turn on benchmark depreciation; the conditions stated at filing; "adopting it is the owner's call".*

"If an adaptively selected statistic, bounded in [0, 1], has at most k bits of max-information about an i.i.d. evaluation sample of n points, the one-sided error certifiable at confidence 1 − β is √((k ln 2 + ln(1/β))/(2n)), so a target resolution τ allows at most (2nτ² − ln(1/β))/ln 2 bits of exposure" (CLAIM-1711).

**The derivation, as the entry gives it.** "Combining the two results THEORY-318 holds with Hoeffding's inequality: if the selected statistic's max-information about an n-point evaluation sample is at most k bits, and the statistic is bounded in [0, 1] on an i.i.d. sample, then for the observed mean μ̂ and population mean μ" (CLAIM-1711), Pr[μ̂ − μ > τ] ≤ min{1, exp(k ln 2 − 2nτ²)}. The two ingredients are these. Hoeffding's inequality bounds by exp(−2nτ²) the probability that the mean of n independent [0, 1] values exceeds its expectation by τ, for a statistic fixed in advance. The max-information bound (THEORY-318) says that a statistic chosen adaptively, with at most k bits of max-information about the sample, can raise the probability of any bad event by at most a factor 2^k = exp(k ln 2). Multiplying gives the bound. Setting it equal to β and solving for τ gives τ_cert; solving for k gives k_max.

**The source of the max-information bound, as confirmed.** "The max-information bound this claim uses is the NeurIPS paper's Theorem 13 with β = 0 (NOTE-2519), as stated here" (CLAIM-1711, its note of 2026-12-08). The same note records that the paper's approximate form, on i.i.d. data, bounds the β-approximate max-information of an ε-private mechanism by about ε²n/2 + ε√(n ln(2/β)/2) nats, "far below the εn·log₂e of the pure bound this claim's budget would otherwise use" (CLAIM-1711). So the exposure an ε-private release costs, in this accounting, is much smaller than the pure bound suggests; the claim's budget is conservative where private mechanisms are used.

## 3.2 A's illustration, and three of the drafter's

A's illustration, "checked by the assistant": "n = 10,000, β = 0.05, k = 5 bits gives τ_cert = 0.0180, 1.80 percentage points, and a target of 2.0 points allows k_max = 7.22 bits, leaving 2.22" (CLAIM-1711). The drafter re-ran the arithmetic: τ_cert = √((5 ln 2 + ln 20)/20,000) = 0.01797, and k_max = (2 × 10,000 × 0.02² − ln 20)/ln 2 = 7.22. Both agree.

Three further values, computed by the drafter from the same formula at β = 0.05, show how the bound behaves. They are illustrations of the formula, not findings about any benchmark.

| n | k (bits) | τ_cert (points) | k_max at τ = 2 points |
|---|---|---|---|
| 10,000 | 0 | 1.22 | 7.22 |
| 10,000 | 5 | 1.80 | 7.22 |
| 1,000 | any | ≥ 3.87 | negative: no budget |
| 100,000 | — | — | 111.1 |

Three things follow from the formula, and the table shows them.

1. **A floor with no exposure.** At k = 0 the bound is Hoeffding's alone, 1.22 points at n = 10,000. No accounting of exposure can certify finer than that on that sample at that confidence.
2. **Exposure is paid in the square root.** τ_cert grows as √(k ln 2 + ln(1/β)), so each bit costs less as bits accumulate, and doubling n buys the same resolution as halving the term under the root.
3. **A small test set has no budget at all.** At n = 1,000, k_max for a 2-point target is negative: the bound cannot certify 2 points even before any adaptive use. At n = 100,000 the same target allows about 111 bits.

The third point is what A's note on negative budgets addresses.

## 3.3 What the bound is, and what it is not

The entry states its own scope in three sentences, each of which this work keeps.

- "A negative budget means the bound no longer certifies the resolution, not that the benchmark has become invalid" (CLAIM-1711). The bound is a sufficient condition for certification. When it fails, nothing follows about the benchmark except that this argument no longer vouches for it.
- "The bound is a sufficient condition and a law of certifiable resolution, not of realized utility" (CLAIM-1711). A benchmark whose certified resolution has fallen below what a field needs may still rank methods correctly; chapter 4 finds that, on ImageNet and Kaggle, it largely did.
- "A constant leak per interaction is A's simplifying hypothesis" (CLAIM-1711). To turn the bound into a law of decline over time, one needs k(t), the accumulated exposure, as a function of the field's activity. A's simplest model has each interaction leak a fixed number of bits. Nothing on the record tests that; the outline's gap says so: "The constant-leak hypothesis has no test" (OUTLINE, §3).

**The conditions, and whose they are.** The bound needs a statistic bounded in [0, 1], an i.i.d. sample, and a one-sided test. The record's curation entry for the filing says these are the filing assistant's: "The certified-resolution claim states the conditions the bound needs (a statistic bounded in [0, 1], an i.i.d. sample, one-sided), which A's text leaves implicit" (record curation of 2026-12-04). The entry attributes its wording to A. The draft reads the two together: A's bound, with the conditions stated at filing.

Each condition matters for a benchmark.

- *Bounded in [0, 1].* Accuracy is; a loss without a cap is not.
- *An i.i.d. sample.* A benchmark's test set is usually a sample, but the field's queries are not drawn by one analyst under one mechanism, and k is not observed. The bound applies to a field only through a model of how much the field's activity reveals.
- *One-sided.* The bound certifies that a reported score does not overstate the population score by more than τ. It does not certify a ranking of two methods, which needs a two-sided or paired argument.

## 3.4 What the bound would make possible, if its premises were met

The outline calls these "conditional laws". The conditional is load-bearing. *If* a field's adaptive exposure to a benchmark could be estimated in bits, *then* the bound would give, at each time, the finest improvement the benchmark could still certify, and the remaining budget R(t) would say how much more exposure the benchmark could absorb at a target resolution. A benchmark's useful lifetime, under a declared resolution and confidence, would then be the time at which R(t) reaches zero (CLAIM-1711's budget; the lifetime reading is the drafter's restatement and is not stated in the entry).

That is the sense in which the bound is a starting point for a decay law, and A's caution in chapter 1 applies: "a decay law for benchmark utility would be a substantive extension" (CLAIM-1801). The bound is about certification; a decay law would be about usefulness, and the two differ by everything chapter 4 measures.

## 3.5 Its empirical face

The nearest empirical counterpart the record holds is a meta-analysis of Kaggle competitions. Read for the record, it "finds the competitions with large public–private gaps are those with effectively small test sets (private splits of 100 to 209 examples, a public split of 90), and suggests 'at least 10,000 examples is a reasonable minimum test set size to protect against adaptive overfitting' (p. 7)" (CLAIM-1711, its note on NOTE-2482). The record's judgment of the relation: "That is the empirical face of the claim's bound, in which the certifiable resolution scales with √(k/n); the paper estimates no max-information, so it is not evidence for the bound's form" (CLAIM-1711).

That is the right weight. A practical minimum test size of 10,000 is consistent with the bound's scaling, and the drafter's table shows why: at n = 10,000 a 2-point target leaves a budget of a few bits; at n = 1,000 it leaves none. But consistency with a scaling is not a test of the bound, because no one has estimated k for a competition.

## 3.6 What the chapter does and does not establish

It establishes, as a Proposed result with a demonstrated warrant, a bound on certifiable resolution under adaptive exposure, given its three conditions (CLAIM-1711), with a confirmed source for the max-information step (NOTE-2519).

It does not establish any law of decline over time, since that needs k(t), which no one has measured, and a model of leakage, which is A's untested hypothesis. It does not establish that any benchmark's certified resolution has fallen below what its field needs. And because the bound is a sufficient condition, it cannot show that a benchmark is invalid; only that the bound has stopped vouching for it.
