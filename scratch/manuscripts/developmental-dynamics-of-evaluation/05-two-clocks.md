<!-- scratch/manuscripts/developmental-dynamics-of-evaluation/05-two-clocks.md -->

# 5. Two Clocks: Adaptive Exposure and Organizational Development

## A benchmark ages by what its community learns from it, while the community grows by what it keeps

**Summary.** This chapter states three of A's theses, all Proposed, that turn the mathematics and measurements of chapters 2 to 4 into a picture of a field's development. First, a benchmark's loss of evaluative utility to adaptive overfitting is better predicted by the community's adaptive exposure to it than by its calendar age (CLAIM-1749, Proposed, empirical, untested). Second, the same research activity can build a community's productive capacity while depleting the evaluative capacity of its instruments, so the two develop at different rates, and their ratio Γ = T_eval/T_dev says whether evaluation keeps up (CLAIM-1752, Proposed, interpretive). Third, an evaluator's resolution is spent from two sides, by adaptive reuse and by successful development, so an organization that develops its capabilities must develop and protect the resolution through which they are judged, if it wants to keep telling its improvements apart (CLAIM-1851, Proposed, interpretive). The evidence of chapter 4 constrains the first and does not test it; a first test is feasible on a public dataset of Kaggle competitions (CLAIM-1749, its note of 2026-12-08), and the pending study would run it (LEAD-361, Open).

## 5.1 Three clocks

> *CLAIM-1749. Proposed; empirical; thesis. A's wording; rests on CLAIM-1801.*

"The loss of a benchmark's evaluative utility to adaptive overfitting is better predicted by the community's adaptive exposure to it than by its calendar age" (CLAIM-1749).

The reasoning: "A benchmark does not depreciate, in the sense of adaptive overfitting, because time passes; it depreciates because the community acquires and uses information about it" (CLAIM-1749). A distinguishes three clocks:

1. **Calendar time**: the benchmark's age.
2. **Adaptive exposure**: "evaluations, disclosures, searches and how their results propagate".
3. **Organizational development**: "the acquisition, retention, transmission and integration of reusable capabilities" (CLAIM-1749).

The thesis concerns the first two. The third is the subject of section 5.3 and of chapter 6.

The scope of the statement should be kept exactly. It is about "the loss of a benchmark's evaluative utility to adaptive overfitting" (CLAIM-1749), the second of CLAIM-1801's processes, not about saturation, the third. A benchmark that becomes too easy because the field has become capable is not, on this thesis, aging by exposure; it is being outrun. That is why the saturation study of chapter 4 is not a test of it (ARG-292, Rejected as an inference).

## 5.2 An exposure model, with no privileged form

A's candidate model: "E_b(t) = ∫ a_b(s) ℓ_b(s) ds, research intensity times an effective information-exposure factor, with the hypothesis that max-information or another measure of adaptive dependence is a function of it, k_b(t) ≈ h_b(E_b(t))" (CLAIM-1749). Here a_b is the research intensity on benchmark b (how much activity consults it) and ℓ_b is how much each unit of activity reveals about its test set. The function h_b converts accumulated exposure into adaptive dependence, which chapter 3's bound then converts into lost certifiable resolution.

The hypothesis's empirical signature: "If depreciation curves are more predictable by exposure than by age, and collapse onto one family across communities after normalization, that is evidence that useful lifetimes are set by the organization of research" (CLAIM-1749). And its caution: "No functional form is privileged yet" (CLAIM-1749).

The chain from activity to lost resolution has three links, and each is a different kind of claim.

- *Activity to exposure* (a_b ℓ_b integrated to E_b): a modelling choice. Nothing on the record measures ℓ_b.
- *Exposure to adaptive dependence* (h_b): A's hypothesis. Nothing on the record measures it either.
- *Adaptive dependence to certified resolution*: chapter 3's bound (CLAIM-1711), with its conditions.

Only the last link is mathematics. The drafter notes that linking E_b to chapter 3's k(t) is what the two entries together invite, and that CLAIM-1749 says "max-information or another measure of adaptive dependence", so the join is A's own and not new.

## 5.3 What the evidence says, and does not say

The entry names two findings that constrain it: "Rebuilt ImageNet and CIFAR-10 test sets showed accuracy drops but transferred improvements; Kaggle's public leaderboards showed little overfitting. Counting evaluations alone may overestimate adaptive dependence, and a theory must explain resilience as well as decay" (CLAIM-1749).

Read for the record, both still hold as constraints. "Recht and colleagues (NOTE-2532): a decade of reuse produced no growing adaptivity gap on ImageNet or CIFAR-10. Roelofs and colleagues (NOTE-2482): up to 35,000 adaptive submissions per Kaggle competition left public–private gaps of about a point or less, often detectable at large n" (CLAIM-1749, its note of 2026-12-08). "Both readings fit the claim's own caution that counting evaluations overestimates adaptive dependence; neither tells exposure from age" (CLAIM-1749).

Two points about the ground deserve plain statement.

- The entry still rests, for its Kaggle constraint, on an anticipated reading that the record has found overstated. "THEORY-2449 overstates the Kaggle result ('within sampling noise in most'); THEORY-2619 states it as read, and replacing the ground is the owner's call" (CLAIM-1749). This draft uses THEORY-2619's statement (chapter 4).
- The rival A expected is not a rival. A reported that Akhtar and colleagues "associate saturation with age, and find expert curation consequential and public test data not; their results are a rival to compare" (CLAIM-1749). Read, the work "is not the rival the claim expected. Its outcome is score compression among top models, lost resolution whatever its cause; its age effect is 'not statistically significant at conventional thresholds' on its own; and what it compares with age is adoption (citations, report appearances), not exposure in the claim's sense. It neither supports nor tells against the claim" (CLAIM-1749, citing ARG-292).

So the thesis is untested. Its defeater is clear: "across benchmarks, calendar age predicts depreciation at least as well as measures of adaptive exposure, or no exposure measure predicts divergence between reused and fresh evaluations" (CLAIM-1749).

## 5.4 Where a first test can be run

The record found where the test can begin. "Roelofs and colleagues' data source, MetaKaggle, has per competition both an exposure count (submissions, by team and time) and a depreciation measure (private minus public scores), so a first test of exposure against age is feasible on it; the fresh-set evaluations of the ImageNet line anchor depreciation only in its growth, not its level (ARG-306)" (CLAIM-1749, its note of 2026-12-08). The study's lead says the same: "MetaKaggle offers per competition both exposure (submission counts by time) and depreciation (private minus public), the first place the exposure-against-age comparison can be run" (LEAD-361, its note of 2026-12-08).

This is the most concrete link between the work's argument and evidence. The pending study's comparison phase lists "Calendar-age depreciation, exposure depreciation, capability-driven saturation, resource-driven progress, inherited organization under matched resources, and developmental acceleration" among the models to compare, and its prediction phase asks for "A benchmark's remaining useful life in another community, its public–fresh divergence, when its resolution fails, and the effect of changing its access regime" (LEAD-361). Its results would test CLAIM-1749 directly. Its prediction of remaining useful life would test, in addition, whether chapter 3's budget, joined to an exposure measure, has any predictive content.

A limit the record also states: competitions last weeks or months, and "A field's years-long reuse of a test set, with results passing through papers, is the case CLAIM-1801 is about and neither study observes in progress" (ARG-306). A positive result on MetaKaggle would support the exposure clock for short, explicit adaptive interaction; whether it extends to a field's decade-long use of a benchmark would remain open.

## 5.5 Differential development

> *CLAIM-1752. Proposed; interpretive; thesis. A's wording; rests on CLAIM-1736.*

"One body of research activity can increase a community's productive capacity while depleting the evaluative capacity of the instruments certifying its progress, so the two develop at different rates, and their ratio, an instrument's useful lifetime over the community's developmental timescale, characterizes whether evaluation keeps up" (CLAIM-1752).

A's gloss: "As a community accumulates knowledge it can acquire productive capacity, reusable methods that cheapen later results, and deplete evaluative capacity, the reliability of later adaptive evaluation against a fixed test. A calls this differential organizational development: the two need not develop together, and a community can become better at producing results while its shared means of telling substantive improvements apart become less adequate" (CLAIM-1752).

The ratio: "Γ = T_eval / T_dev, the useful lifetime of an evaluative instrument under a declared adequacy criterion over the community's developmental timescale; a fast-developing community needs correspondingly fast development of its evaluation, which it may lack" (CLAIM-1752). The two timescales come from different places. T_eval is an instrument's useful lifetime under a declared criterion, which chapter 3's budget would supply if exposure could be estimated. T_dev is the community's developmental timescale, which chapter 6's development rate would supply (a doubling time T₂ = ln 2/g). Neither is measured for any field; the ratio is a definition with no estimate.

**Its two premises.** "CLAIM-1736 is the depletion; CLAIM-761 the accumulation" (CLAIM-1752). The second is an Active, interpretive claim that "A stabilized constraint can be stored work: by replacing later work with cheaper operations it changes which activities are realizable within a fixed per-task budget, so amortization becomes capability expansion without any added degrees of freedom or resources; the expansion is conditional on the costs of constructing, keeping, retrieving, verifying and revising the constraint and on the distribution of later demands, and the persistence that buys it can entrench" (CLAIM-761). A technique a field keeps is stored work in that sense; a benchmark is consulted work whose certifying power is spent. CLAIM-1752 puts the two on one activity.

**A's claim of novelty.** "A finds it richer than Goodhart's law: the issue is not only that people optimize a metric, but that the infrastructure certifying progress has its own resource dynamics, coupled to the progress it certifies" (CLAIM-1752). That is A's judgment of the thesis, and it is not evidence. Its content, separated from the comparison, is the coupling: the activity that consumes evaluative capacity is the same activity that builds productive capacity, so the two rates are not independent.

**Its scope, as A speculates it.** "The pattern may extend to clinical trials, instruments, economic indicators, audits and examinations" (CLAIM-1752). "May" is the right word. Nothing on the record examines any of these.

**Its defeater.** "evaluative capacity is shown to grow with productive capacity in the communities examined, or the ratio predicts nothing about when evaluation fails" (CLAIM-1752). Chapter 4's evidence bears on the first disjunct in an interesting way. On ImageNet, the community's capability grew for a decade while the measured adaptivity gap did not grow (THEORY-2420). That is not evaluative capacity growing; it is evaluative capacity *not being depleted* at a rate the measurement could see. It neither defeats nor supports the thesis, and the drafter notes it as a case the thesis's own terms do not classify.

## 5.6 Resolution spent from both sides

> *CLAIM-1851. Proposed; interpretive; thesis. A's wording, from A9 §10 of the exchange "Universal Memory Schema Argument"; rests on CLAIM-1801 and CLAIM-1711.*

"An evaluator's resolution is spent from two sides: repeated adaptive use of an evaluation sample consumes its capacity to certify improvements, and successful capability development raises the resolution that judging further improvement requires; so an organization that develops its capabilities must also develop, and protect from depreciation, the resolution through which they are evaluated, or it loses the ability to tell its improvements apart" (CLAIM-1851).

The entry is the record's join of CLAIM-1801's third process to CLAIM-1711's bound, and A states it so: "An organization can become inadequate because the activity it successfully supports develops beyond the resolution at which the organization was constructed. A benchmark can distinguish relatively weak systems but fail to distinguish increasingly capable systems" (CLAIM-1851, quoting A). A's table of "two opposing developmental pressures" pairs four movements: more independent observations "Can improve statistically available resolution"; "Repeated adaptive use of an evaluation sample" "Can consume its capacity to certify improvements"; "Developing stronger capabilities" "Can increase required evaluative resolution"; and "Developing improved evaluators" "Can restore useful discrimination" (CLAIM-1851). Hence: "The same evaluator can become inadequate through either statistical depreciation or genuine progress" (CLAIM-1851, quoting A).

In the terms of chapter 3, the two sides are the two sides of an inequality. Certification at the needed resolution requires τ_cert(k, n) ≤ τ_needed. Reuse raises k and so raises the left side. Success lowers τ_needed, since the differences that matter among good systems are smaller than among weak ones. Either movement can break the inequality. This restatement is the drafter's; it adds nothing the entry does not hold but makes the two sides one condition.

**What the premises give and what they do not.** The entry is exact about its own step: CLAIM-1801 holds the superposition and CLAIM-1711 prices depreciation in bits; "Neither holds the normative step, which is this claim's own" (CLAIM-1851). And it keeps two limits:

- A's own caution: "The bound is a sufficient statistical guarantee under specific assumptions. It does not establish that a benchmark necessarily becomes invalid after a particular amount of ordinary use" (CLAIM-1851, quoting A).
- "'Must' is conditional on wanting to keep telling improvements apart. The claim does not say how much evaluative development is enough, or who governs the protected evaluation" (CLAIM-1851).

So the bolded sentence, "**The development of capabilities must be accompanied by the development and protection of the resolution through which those capabilities are evaluated.**" (CLAIM-1851, quoting A), is a hypothetical imperative. It binds an organization that wants to keep discriminating its improvements, and it says nothing about how much to spend or who decides. Chapter 8 takes up the second question.

**Two parallels from the readings.** "Akhtar and colleagues (NOTE-2503) recommend larger test sets, uncertainty-aware reporting and lifecycle criteria because saturation is 'primarily a structural consequence of exposure dynamics and measurement resolution' (p. 7), the claim's two sides; their index's dependence on test size is partly built in (CASE-475), so the empirical support is weaker than it reads (THEORY-2634)" (CLAIM-1851, its note of 2026-12-08). And Roelofs and colleagues "find the Kaggle competitions with large public–private gaps are those with small test sets and suggest 10,000 examples as a minimum, the protection side of the claim in one access regime" (CLAIM-1851). Both are parallels, not tests.

## 5.7 The two clocks together

Put together, the three theses give a picture of a field with two clocks running at once. One clock, exposure, measures what the field has learned about its instruments, and it runs down their certifying power (CLAIM-1749; CLAIM-1711). The other, development, measures what the field has learned and kept, and it raises the resolution the field's instruments need (CLAIM-1752; CLAIM-1851). An instrument fails when either clock outruns its design: when exposure has exhausted the budget, or when the field's improvements have become finer than the instrument's floor.

The picture is A's, and it is a conjecture. Its first clock has a feasible test (section 5.4) that has not been run. Its second clock is the subject of the next chapter, whose measures rest on two anticipated readings of works the record has not read. And the evidence it must explain, as A's entry says, includes "resilience as well as decay" (CLAIM-1749): the field's main benchmarks have, where measured, kept certifying much of the progress made on them.
