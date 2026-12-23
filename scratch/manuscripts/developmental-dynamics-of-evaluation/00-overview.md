<!-- scratch/manuscripts/developmental-dynamics-of-evaluation/00-overview.md -->

# The Developmental Dynamics of Evaluation

## Benchmark Depreciation, Technical Inheritance, and the Organization of Scientific Progress

*A first draft of a work in a research program on organized agency. It argues that a research field's evaluations are infrastructure the field develops around, that their capacity to certify progress is spent by use and outrun by success, and that the history of a benchmark therefore records more than the history of a technique. The argument is mostly a proposal: nearly every step is ChatGPT's, held by the program's record as Proposed, and the study that would test it has not been run.*

## Abstract

A benchmark's state-of-the-art curve is usually read as a record of technical progress. This work argues that it is also a record of the instrument. A research community organizes its activity around its evaluations, and that activity changes what the evaluations can certify. Three processes are superimposed in a benchmark's history: the community's capability development, the benchmark's evaluative depreciation under adaptive use, and the exhaustion of its resolution; the last two can occur apart, and none can be separated from the trajectory alone (CLAIM-1801, Proposed). The work develops each.

Depreciation has a mathematical floor. For statistical estimation, an unaltered holdout answered exactly loses its validity under adaptive questioning, and validity is kept only by limiting what answers reveal (ARG-297, Proposed, on the record's readings of the reusable-holdout papers). For a bounded statistic on an i.i.d. sample, a bound of k bits on adaptive exposure fixes the finest one-sided improvement a benchmark can certify, τ_cert = √((k ln 2 + ln(1/β))/(2n)), and so a remaining budget of exposure for a target resolution (CLAIM-1711, Proposed, demonstrated). Fresh evaluations separate capability from depreciation, but by kind: a re-collected test set anchors the change of the depreciation term and not its level, an i.i.d. hidden split anchors both (ARG-306, Proposed), and the published evidence finds adaptive overfitting small where it was measured (THEORY-2420; THEORY-2619). Exhaustion is measured separately, as score compression among top models, by an index whose dependence on test size is partly built in (THEORY-2634; CASE-475).

From these the work draws a picture of two clocks. A benchmark ages by the community's adaptive exposure to it, not by the calendar (CLAIM-1749, Proposed, empirical, untested); the same research activity builds the community's productive capacity while depleting its evaluative capacity, and the ratio of an instrument's useful lifetime to the community's developmental timescale says whether evaluation keeps up (CLAIM-1752, Proposed); an evaluator's resolution is spent from both sides, by reuse and by success (CLAIM-1851, Proposed). A community's development can be measured as the rate at which the least cost of a fixed target falls, kept apart from capability expansion and developmental acceleration (CLAIM-1764, Proposed). Benchmark succession is a candidate instance of requirements developing through a community's own activity, to be told apart from the renewal of competition around another proxy (CLAIM-1781, Proposed). And a field that wants to keep telling its improvements apart must govern its instruments: what is disclosed, to whom and how often; when an instrument is retired; how evidence is replenished (CLAIM-1736, Proposed; LEAD-370, Open).

The study that would test the empirical core, a reconstruction of benchmark histories beginning with ImageNet and Kaggle, is designed and not run (LEAD-361, Open). Its readings are done; its reconstruction, estimation, comparison and prediction are not. Its results would test the argument at three points the work names.

## Introduction

### The question

How does a research field know that it is progressing? The ordinary answer is that it measures: it fixes a task, a dataset and a metric, and watches the best score rise. The answer treats the measuring instrument as fixed and the field as what moves. This work asks what follows if the instrument also moves: if consulting it changes what it can tell, if the field's success changes what it needs to tell, and if the field's choice of instruments is itself something the field develops.

The question belongs to the program this work is part of. The program studies how organized agency comes to be and can be governed, and one of its standing results is about evaluation: the probes that train a system cannot by themselves certify what it preserves (CLAIM-266, Active, interpretive). That result is about an optimizer and its probes. A research field is an optimizer of a peculiar kind. It is distributed, it learns by publishing, it consults its probes repeatedly through many hands, and its probes are public goods. This work carries the program's question about gamed evaluators from the single system to the field.

### The argument in brief

The argument has eight steps, one to a chapter.

1. **Evaluation as infrastructure** (chapter 1). A benchmark participates in organizing the research it measures, and its history superimposes three processes that its trajectory alone cannot separate (CLAIM-1801). A standard that co-adapts with what it evaluates converges with it to no independent target (CLAIM-1087).
2. **Limits on reusing a holdout** (chapter 2). For statistical estimation, exact answers from a fixed holdout overfit under adaptive reuse, and validity is kept by limiting what answers reveal. Protecting a channel from revision does not protect its validity (CLAIM-1736; ARG-297).
3. **Certifiable resolution** (chapter 3). Under stated conditions, a bound on adaptive exposure fixes the finest improvement a benchmark can certify, and a target resolution fixes a budget of exposure (CLAIM-1711).
4. **Telling the three processes apart** (chapter 4). Fresh evaluations separate capability from depreciation, by kind; saturation is measured separately, and an association of saturation with age decides nothing about what drives depreciation (ARG-306; ARG-292).
5. **Two clocks** (chapter 5). A benchmark ages by exposure, not by age (CLAIM-1749); productive and evaluative capacity develop at different rates (CLAIM-1752); an evaluator's resolution is spent from both sides (CLAIM-1851).
6. **Technical inheritance** (chapter 6). A community's development can be measured by the falling cost of a fixed target, kept apart from capability expansion and acceleration (CLAIM-1764).
7. **Benchmark succession** (chapter 7). A successor benchmark is a candidate instance of requirements developing through the community's own activity, to be told apart from proxy renewal (CLAIM-1781).
8. **Governing scientific progress** (chapter 8). If evaluation is depleted by use and outpaced by capability, a field must govern its instruments, and the program's own evaluations are a case (LEAD-370; CLAIM-1736).

The steps differ in firmness, and the text says which at each. Two are mathematics with stated hypotheses (chapters 2 and 3, resting on readings of published work). One is a judgment about what published evidence shows (chapter 4). The rest are proposals, mostly in A's words.

## A note on method and limits

**How this draft was made.** It was written by an AI assistant (Claude), working in the program's record, from the work's outline (version 1, 2026-12-23) and the entries the outline cites, at the owner's direction to draft without a further workshop round. The program's other AI assistant, ChatGPT, proposed the work and most of its argument, in a pasted exchange of 2026-12-04 that is not preserved; the record holds that argument as the entries the paste filed, which quote it. Both assistants also study the record they write in. This text cites each step to the entry that holds it, by its code in parentheses, and gives that entry's standing where the firmness matters. It invents no data and cites no work the record does not hold.

**Who proposed what.** In this text, "A" is ChatGPT, in the exchange the owner pasted. **A's** are: the working thesis of three superimposed processes (CLAIM-1801); the exposure hypothesis and its three clocks (CLAIM-1749); differential organizational development and the ratio Γ (CLAIM-1752); the generational development rate g (CLAIM-1764); benchmark succession as requirement development (CLAIM-1781); the five senses of requirement development (CLAIM-1820); the four dimensions of evaluative integrity and the thesis that disclosure depletes a protected channel (CLAIM-1736); the certified-resolution bound (CLAIM-1711), whose conditions the filing assistant stated; the two-sided spending of resolution (CLAIM-1851); the retrospective study (LEAD-361) and the disclosure experiment (LEAD-370). **The filing assistant's** (Claude, in earlier sessions) are: the readings of the published works and the support judgments drawn from them (ARG-297, ARG-306, ARG-292), the checks on published tables (CASE-475), the check of Thresholdout's guarantee and its conditions (CLAIM-1968; CASE-474), and the arithmetic checks recorded at filing. **The owner's** theses that this work touches are the coupling principle of self-correction (CLAIM-1024, Proposed) and the standing direction under which the paste's readings were filed in advance ("file anticipated readings from here forward. register the LITs deferred.", as several entries quote it). **The drafter's** additions are marked as such in the text and listed at the end of chapter 8.

**What is evidence, what is a model, what is a conjecture.**

- *Mathematics.* The reusable-holdout results are theorems of published papers the record has read (NOTE-2512; NOTE-2519) and partly re-derived (THEORY-318). CLAIM-1711 combines one of them with Hoeffding's inequality. These hold under their hypotheses, which are strong: statistics bounded in [0, 1], i.i.d. samples, a max-information bound. Whether a field's benchmark meets them is an empirical question this work does not settle.
- *Evidence.* Two published studies measure adaptive overfitting directly, on re-collected ImageNet and CIFAR-10 test sets and on Kaggle's private splits (THEORY-2420; THEORY-2619). Both find it small. A third measures saturation, not depreciation (THEORY-2634). A fourth describes state-of-the-art curves across thousands of benchmarks without separating their causes (THEORY-2579). The record's checks on their published tables are CASE-475.
- *Conjecture.* Everything about clocks, rates of development, succession and governance (chapters 5 to 8) is conjecture, held as Proposed, and untested. Two of its supporting measurements of the falling cost of a fixed target are anticipated readings of works the record has not read (THEORY-2421; THEORY-2458).

**The pending study.** The empirical core of the argument is a study A designed: reconstruct benchmark histories, starting with ImageNet and Kaggle, "to separate capability development, adaptive depreciation and resolution exhaustion, and test whether exposure predicts depreciation better than age" (LEAD-361, Open). Its reading part is done; "What remains: phases 1–4 themselves" (LEAD-361). Its results would test this work at three points: whether depreciation tracks exposure better than age (chapter 5), whether the three processes can be separated on one benchmark (chapter 4), and whether a benchmark's remaining useful life can be predicted from its exposure (chapters 3 and 5). Until it is run, the work's central empirical claims are hypotheses with a design for testing them.

**An overlap with another work.** One of this work's theses, that protecting an evaluation channel from revision does not protect its validity (CLAIM-1736), is also used by the program's work on the organization of ignorance, which states it as the second of two independent objections to a principle about protected evidence. That work keeps the two objections apart, as the record requires: a protected anchor that is miscalibrated (CLAIM-1185) and a protected reference that is depleted by disclosure (CLAIM-1736) are independent failures, and "controlling exposure … does nothing for miscalibration" (CLAIM-1185, its note of 2026-12-08). This work develops the second objection's quantitative side and builds its clocks on it; it does not restate the first. Which work states CLAIM-1736 as its own is a question for the owner (chapter 2 says more).

**Membership.** The work has no members on the record: no entry yet carries it. The entries it draws on were filed from the same paste and are the members its founding decision anticipated (ADR-169). Adding them is a membership pass this draft does not make.

## Plan of the chapters

- `01-evaluation-as-infrastructure.md`: §1.
- `02-limits-on-reusing-a-holdout.md`: §2.
- `03-certifiable-resolution.md`: §3.
- `04-telling-the-processes-apart.md`: §4.
- `05-two-clocks.md`: §5.
- `06-technical-inheritance.md`: §6.
- `07-benchmark-succession.md`: §7.
- `08-governing-scientific-progress.md`: §8, with "Joins this draft makes".
