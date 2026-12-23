<!-- scratch/manuscripts/developmental-dynamics-of-evaluation/06-technical-inheritance.md -->

# 6. Technical Inheritance and Generational Development Rates

## Measuring how fast a community's achievements become cheap

**Summary.** The second clock of chapter 5 needs a measure. A proposes one: the rate at which the least resource cost of reaching a fixed target, under a declared accounting, falls, g_c(t; q) = −d/dt ln C*_c(q, t), with a doubling time T₂ = ln 2/g when g is roughly constant; efficiency growth, capability expansion and developmental acceleration are three distinct measures that must be kept apart (CLAIM-1764, Proposed, interpretive, A's). The measurements the entry cites are two anticipated readings of works the record has not read: a 44-fold fall from 2012 to 2019 in the compute needed for AlexNet-level ImageNet accuracy, which the filing assistant computed as a doubling time of about 15.4 months against the reported sixteen (THEORY-2421, Proposed), and an estimate of a halving roughly every nine months, with wide uncertainty, from a decomposition of ImageNet progress (THEORY-2458, Proposed). The organizational reading is that a technique a community keeps is stored work (CLAIM-761, Active, interpretive). "Technical inheritance", the outline's name for what g measures, has no term on the record and no data source yet read.

## 6.1 A generation, and its rate

A's definition: "A generation, here, is a transition between bodies of technical organization in which acquired methods become inherited resources" (CLAIM-1764). The measure:

> *CLAIM-1764. Proposed; interpretive; thesis. A's wording; the doubling time recomputed by the filing assistant.*

"A research community's development can be measured by g = −d ln C*(q, t)/dt, the rate at which the least resource cost of reaching a fixed target under a declared accounting falls, and efficiency growth, capability expansion and developmental acceleration are three distinct measures of it" (CLAIM-1764).

The entry's fuller form: "A proposes g_c(t; q) = −d/dt ln C*_c(q, t), where C*_c(q, t) is the least resource cost of reaching target performance q with the methods community c has at time t, under a declared accounting; when g is positive and roughly constant the doubling time is T₂ = ln 2 / g" (CLAIM-1764).

Three features of the definition matter.

1. **The target is fixed.** g measures how fast a *given* achievement becomes cheaper, not how fast the frontier moves. That is what separates it from a state-of-the-art curve, and what makes it, in principle, immune to the depreciation of chapters 2 to 5: whether a method reaches a fixed accuracy at a stated cost can be checked on a fresh evaluation, and the frontier's extreme-value inflation (chapter 4) does not enter.
2. **The cost is a least cost.** C* is the cheapest known way, with the methods the community has. A fall in C* is a gain in what the community can do with its resources.
3. **The accounting is declared.** Compute, data, wall-clock, labour: the rate depends on what is counted, and the definition requires that the choice be stated.

The drafter's observation on feature 1, offered as a reading of the two entries together and not stated in either: CLAIM-1764's measure is exactly the kind of evidence of progress that CLAIM-1801 says must be independent of the benchmark trajectory. A fixed-target cost curve, checked on fresh data, is one such independent anchor. That would make g both a measure of the second clock and an instrument for separating the first.

## 6.2 Three measures kept apart

"Three measures stay apart:
- **efficiency growth**: existing achievements become cheaper;
- **capability expansion**: previously inaccessible achievements become realizable;
- **developmental acceleration**: the work to acquire later capabilities falls" (CLAIM-1764).

The distinctions are worth spelling out, because a single score history confounds all three.

- *Efficiency growth* is g at a fixed q. It says nothing about whether anything new has become possible.
- *Capability expansion* is a change in which q are reachable at all within a budget. It can happen with g constant at every old target, if a method opens targets that were not reachable before. The program's notion of stored work gives a reading: a kept constraint "changes which activities are realizable within a fixed per-task budget, so amortization becomes capability expansion without any added degrees of freedom or resources" (CLAIM-761).
- *Developmental acceleration* is a change in g itself, or in the cost of acquiring new capabilities: the community gets better at getting better. "The third measure ties the empirical program to recursive improvement" (CLAIM-1764).

The entry's defeater is the possibility that the distinctions add nothing: "the three measures cannot be estimated apart from benchmark histories, or efficiency to a fixed target tracks the other two so closely that keeping them apart adds nothing" (CLAIM-1764).

## 6.3 The measurements, and their standing

Both measurements the entry cites are anticipated readings, filed from the assistant's prior knowledge of the works at the owner's direction of 2026-12-04, unread, and so "unverified until read" (THEORY-2421's and THEORY-2458's summaries). The record may build on them meanwhile, and "a claim resting on it carries its Proposed standing, and is a reason to read the work sooner" (THEORY-2421's summary).

> *THEORY-2421. Proposed. An anticipated account; the work is unread.*

"Hernandez and Brown measure algorithmic progress as the reduction in training compute needed to reach a fixed performance, and find that reaching AlexNet-level ImageNet accuracy took 44 times less compute in 2019 than in 2012, efficiency doubling about every sixteen months, faster than hardware improved over the period; they report similar trends in other domains and argue that tracking compute to a fixed target measures algorithmic progress more directly than tracking state-of-the-art scores" (THEORY-2421).

**The arithmetic.** CLAIM-1764: "Hernandez and Brown's 44-fold reduction in the compute to reach AlexNet accuracy from 2012 to 2019 is the precedent: the assistant computes a doubling time of about 15.4 months from it, which they report as about sixteen" (CLAIM-1764). The drafter re-ran it: over seven years, g = ln 44 / 7 ≈ 0.541 per year, so T₂ = ln 2 / g = 7 ln 2 / ln 44 ≈ 1.282 years ≈ 15.4 months. It agrees with the entry. The gap to "about sixteen" is not explained on the record; the drafter notes that it would follow from a fit over the individual data points rather than the endpoints, or a slightly different span, and that this is a conjecture to be checked when the work is read. (The outline says the sixteen months was "reported by A"; the entry and the anticipated account attribute it to the authors. This draft follows the entries.)

> *THEORY-2458. Proposed. An anticipated account; the work is unread.*

"Erdil and Besiroglu fit a model of ImageNet accuracy as a function of compute, data and parameters with terms for algorithmic progress over time, and estimate that algorithmic improvements reduced the compute needed for a given accuracy by half roughly every nine months, with wide uncertainty, so that compute-augmenting algorithmic progress was comparable in importance to increases in compute, and more important than data-augmenting progress" (THEORY-2458).

The two estimates differ, nine months against about sixteen, and the record does not reconcile them. They measure different things on the same benchmark: one tracks the cost of a fixed target, the other fits a model with progress terms across many targets. That difference is the kind CLAIM-1764's three measures are meant to keep visible. Whether the difference is an instance of it cannot be said until both works are read.

**What follows.** The measure's two precedents are, as the record holds them, unverified. CLAIM-1764 is interpretive and does not rest on them for its definition; but the claim that the measure is estimable from published data, which its defeater puts at stake, does rest on them, and the right next step is to read the two works. The outline lists this as a gap; this draft repeats it.

## 6.4 Technical inheritance

The outline's name for what g measures: "What one generation of work hands the next (techniques, code, models, results) is technical inheritance, and its rate is what g measures" (OUTLINE, §6). The outline's gap: "'Technical inheritance' has no TERM" (OUTLINE, §6). The draft keeps the phrase as the outline's, not as a defined term of the record.

Where the record uses it, it uses it as a thing to be reconstructed. The pending study's first phase asks for "the inheritance of the techniques behind each gain" (LEAD-361), and its comparison phase for "inherited organization under matched resources" (LEAD-361). One reading names a data source and its limit. Martínez-Plumed and colleagues' study supplies "what the lead's reconstruction calls research activity and technical inheritance at the level of groups" for 25 benchmarks; but "communities are found per benchmark, so persistence across benchmarks, which technical inheritance needs, is not tracked" (NOTE-2521, Read). The lead adds: "The Anthology of the SOTA could supply the record of technical inheritance" (LEAD-361). That is A's suggestion of a source; it has not been read for this purpose, and the draft says nothing about what it holds.

**The organizational reading.** "CLAIM-761 (stored work) is the organizational reading" (CLAIM-1764). A technique a community inherits is a stabilized constraint in CLAIM-761's sense: it replaces later work with cheaper operations. CLAIM-761 is Active and interpretive, and its conditions apply to inheritance: the expansion "is conditional on the costs of constructing, keeping, retrieving, verifying and revising the constraint and on the distribution of later demands, and the persistence that buys it can entrench" (CLAIM-761). An inherited technique that has stopped fitting the demands made of it is, on this reading, a cost and not a gain; the measure g would not see that, since it tracks only the targets it fixes.

## 6.5 Recursion

The third measure, developmental acceleration, meets two pieces of the program's work on recursive improvement. One is an open question: whether a collective that keeps its inquiry in a governed record can "become better at improving its own procedures, a later improver doing better than an earlier one from the same starting state at the same budget, without losing the capacity to detect failures in that apparatus" (QUESTION-457, Open, its title). The other is a simulation: "from the same fresh state at the same budget the later improver does better in every arm that may change it, through its settings and not through a record its predecessor cannot read; judged by the public metric, by its own suite or by an outside test of products, some lineages shed the checks that find damage" (CASE-348, Active). The same comparison on a team of agents that keeps its inquiry in a governed record is designed and not run (CASE-255, stipulated; LEAD-140, Open).

The drafter notes the shape these give to the measure. CASE-348's improvement is developmental acceleration, measured at a fixed budget against a fixed start; and its failure mode, lineages that shed their checks, is the evaluative depletion of chapter 5 occurring inside the improver. The same activity that accelerates development removes the capacity to detect damage. That is CLAIM-1752's differential development in a constructed case. CLAIM-1764 cites the two entries; the reading of CASE-348 as an instance of CLAIM-1752 is the drafter's join and is listed in chapter 8. A broader thesis on the record, Proposed and interpretive, proposes as the program's unifying hypothesis that "an organized system's activity transforms the conditions under which its later activity takes place", "without its having been shown to be one mechanism" (CLAIM-1811). Developmental acceleration is that thesis's quantitative face for a research community; the hedge in its last clause applies here too.

## 6.6 What the chapter does and does not establish

It establishes a definition, A's, of a community's development rate at a fixed target, and the distinction of three measures that a single score history confounds (CLAIM-1764), with an arithmetic check that the precedent's numbers give the stated doubling time.

It does not establish any rate for any community, since the two precedents are unread; it does not establish that the three measures can be estimated apart; and it does not give "technical inheritance" a definition or a data source beyond what one read study supplies per benchmark.
