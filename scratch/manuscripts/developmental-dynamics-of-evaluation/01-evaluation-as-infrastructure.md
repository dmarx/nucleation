<!-- scratch/manuscripts/developmental-dynamics-of-evaluation/01-evaluation-as-infrastructure.md -->

# 1. Evaluation as Infrastructure

## A benchmark is part of the organization its community develops around

**Summary.** The chapter states the work's working thesis and the program's results it extends. A benchmark participates in organizing the research activity it measures, and its performance history superimposes three processes, capability development, evaluative depreciation and resolution exhaustion, which independent evaluations are needed to separate (CLAIM-1801, Proposed, interpretive, A's). Two results the program already holds make the thesis more than a metaphor: the probes that train a system cannot certify what it preserves (CLAIM-266, Active, interpretive), and a standard that co-adapts with the response it evaluates converges with it to a point fixed by their starting values, not by any independent target (CLAIM-1087, Active, demonstrated). The chapter ends with the conditions under which the thesis would be wrong.

## 1.1 The ordinary reading of a benchmark's history

A's starting sentence is the ordinary view: "A benchmark's state-of-the-art trajectory is usually read as a history of technical progress" (CLAIM-1801, quoting A). On that view the benchmark is a fixed instrument, and the curve records the field's movement against it. Every rise is a capability gained; a plateau is a capability not yet found; and the benchmark's only history is the history of the methods tested on it.

The view is not naïve. For a benchmark consulted rarely, by researchers who do not tune to it, it is close to right. The question is what happens to it when the benchmark becomes the organizing object of a community's work: when thousands of results are reported on it, when methods are selected because they raise its score, and when the community's sense of what counts as progress is shaped by what the benchmark rewards.

## 1.2 Three processes in one curve

A's thesis is that the curve then superimposes three processes:

- "**capability development**: the community acquires techniques that improve its ability on a class of problems;
- **evaluative depreciation**: repeated adaptive interaction reduces the benchmark's ability to certify generalizable improvement;
- **resolution exhaustion**: genuine improvement moves performance into a regime the benchmark no longer resolves" (CLAIM-1801).

> *CLAIM-1801. Proposed; interpretive; thesis. A's wording; "adopting it is the owner's call".*

The statement as filed: "A benchmark participates in organizing the research activity it measures, and its performance history superimposes the community's capability development, the benchmark's evaluative depreciation under adaptive use, and the exhaustion of its resolution, which independent evaluations are needed to separate" (CLAIM-1801).

Two features of the thesis carry the rest of the work.

**The last two processes can come apart.** "The last two can occur apart: a benchmark can stay statistically valid and become too easy, or stay hard and become overfit" (CLAIM-1801, quoting A). Saturation and overfitting are not degrees of one failure. A benchmark that every good system solves has lost resolution and may have lost no validity; a benchmark on which systems have been tuned to the test items has lost validity and may still be far from its ceiling. This matters for chapter 4, where the published evidence is found to measure one and not the other.

**The trajectory alone cannot separate them.** "They cannot be separated from the trajectory alone; fresh evaluations and other independent observations anchor them" (CLAIM-1801). A rising curve is what capability development predicts, and it is also what overfitting predicts; a flattening curve is what a ceiling predicts and also what stagnation predicts. The curve is a sum, and a sum does not determine its terms.

A further conditional, which is where the work's ambition lies: "If depreciation can be characterized as a function of adaptive exposure, a benchmark's history, with independent evidence of progress, could be used to infer how its community developed" (CLAIM-1801). That is, a benchmark's history, properly decomposed, would be evidence about the field's development, not only about its methods. Chapters 5 and 6 take this up.

A caution A attached to the thesis, which the entry keeps: "A cautions that Dwork and colleagues bound the deterioration of statistical guarantees; a decay law for benchmark utility would be a substantive extension" (CLAIM-1801). The mathematics of chapter 2 says how fast a *guarantee* can degrade under adaptive reuse. It does not say how fast a benchmark's *usefulness* does. A law of the second kind would be new, and the record holds none.

## 1.3 What the program already holds about gamed evaluators

The thesis extends two results the program already holds. They are of different kinds, and the difference matters.

> *CLAIM-266. Active; interpretive; thesis.*

"A family of probes that supplies an optimized system's training signal cannot also certify what the system preserves: optimization pushes toward whatever the probes reward, including what they cannot see, so preservation must be shown under probes not used to train it" (CLAIM-266). Its documented case: "a Projected FastGAN trained against ImageNet features matches StyleGAN2's FID, also computed in ImageNet features, while doing worse in CLIP space and with human judges" (CLAIM-266, on CASE-041). A's draft summary of the program's line on gamed evaluators states the consequence: "Optimization can exploit what the probes reward without preserving what they were intended to measure" (Executive summary 19, as the outline quotes it; a draft of A's, not an entry).

The claim is interpretive: its ground is an argument about what optimization does, not a theorem. And its unqualified form is in open tension with a demonstrated result that certifies preservation from a training family under a coverage bound (CLAIM-517, Active, demonstrated), and with an objection that training probes do certify a property a stated inequality bounds (CLAIM-1127, Proposed); the record has filed two resolutions and left the choice to the owner (CLAIM-266, its note of 2026-11-22). For this work the tension matters in one way: chapter 3's bound is a case in which an adaptively consulted sample still certifies, at a stated cost. So the work's thesis does not need CLAIM-266's unqualified form. It needs only that unqualified reuse degrades what the reused probes certify, which is the mathematics of chapter 2.

A research field differs from CLAIM-266's optimizer in where the selection happens. A's summary of the line describes the line's proposed distinction "between selection within an evaluator, selection of a learner trained against it and selection by an outside agent adapting to it" (Executive summary 19, a draft of A's); the record holds the account it summarizes as Proposed and interpretive (CLAIM-1393). A field's selection is of the third kind and of the second: researchers adapt their methods to the benchmark, and the methods that survive are those the benchmark rewards. The mechanism of chapter 2, adaptive choice of the next query from earlier answers, is the formal core of both.

> *CLAIM-1087. Active; demonstrated; thesis. A's toy model, rechecked.*

The second result is a model of what happens when the standard itself moves. "When a response adapts toward its evaluative standard and the standard adapts toward the response, their gap closes at the sum of the two rates while a weighted mean of the two is conserved, so both converge to a point fixed by their initial conditions and not by any independent target; a pull of the standard toward an independently grounded target makes that target the stable equilibrium" (CLAIM-1087). In the model, ȧ = α(q − a) and q̇ = β(a − q), "The common outcome is determined by their initial conditions, not by any independent measure of what the organization ought to accomplish" (CLAIM-1087, quoting A), and with an anchor κ(d − q) on the standard, a = q = d is the unique stable equilibrium whenever α, κ > 0 (CLAIM-1087).

A benchmark is a standard that does not move in the model's sense: its items are fixed. What moves is what the community takes the benchmark to show, and which benchmarks it consults. The model therefore applies to a field's evaluative practice, not to a single test set, and only by analogy; the record does not state the analogy, and it is not a result. Its lesson for this work is the anchor: without evaluation that answers to something the community's activity does not shape, the community's standard and its performance converge on each other and on nothing else. Chapter 4's fresh evaluations, and chapter 8's replenishment of evidence, are anchors in that sense. The analogy is the drafter's and is listed at the end of chapter 8.

## 1.4 Evaluation as governed infrastructure

If a benchmark's capacity to certify is spent by use (chapter 2) and its resolution is outrun by success (chapter 4), then a benchmark is not a fixed yardstick but infrastructure with a lifecycle: built, consulted, depleted, superseded. The outline's sentence is the work's: "Evaluation is therefore governed infrastructure with a lifecycle, not a fixed yardstick" (OUTLINE, §1). Who governs it, by what rules of access and renewal, is then a question about the field's organization, and the field's history of evaluations is part of its organizational history.

Three cautions on this framing.

1. **It is A's, and interpretive.** The outline's gap for this section says so: "The framing is A's and interpretive." CLAIM-1801 is Proposed.
2. **It does not say benchmarks fail.** The published evidence of chapter 4 finds adaptive overfitting small where it has been measured (THEORY-2420; THEORY-2619). The framing says what can happen and how to tell whether it has; it does not say that it has.
3. **It does not reduce progress to measurement.** A field can make real progress that its benchmarks record faithfully. The thesis is that the record does not show, by itself, whether it has.

## 1.5 When the thesis would be wrong

The entry states its defeater: "benchmark histories are fully explained by capability development alone, or the three processes cannot be separated even with fresh evaluations" (CLAIM-1801). The first disjunct is a substantive empirical possibility, and the evidence of chapter 4 does not exclude it: both direct measurements find adaptive overfitting small, and one of the record's support judgments says so: "The rival in the claim's defeated_if, that histories are capability alone, is not refuted by these readings: both find adaptive overfitting small. They support the claim's method (separate by fresh evaluation), not that depreciation is large" (ARG-306, Proposed). The second disjunct is a methodological possibility, and chapter 4 finds it false for two benchmark designs. So the thesis survives, as a method more than as a finding.

That distinction is the right frame for the whole work. Its firmest content is a method for reading benchmark histories: decompose, anchor with fresh evidence, measure exposure. Its least firm content is a picture of a field whose evaluative infrastructure depreciates as it develops. The pending study (LEAD-361, Open) is designed to tell how much of the picture the method would bear out.
