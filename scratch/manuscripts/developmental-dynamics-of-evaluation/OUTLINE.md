<!-- scratch/manuscripts/developmental-dynamics-of-evaluation/OUTLINE.md -->

# The Developmental Dynamics of Evaluation — outline

Version 1, 2026-12-23. WORK-031.

Seeded from the prospectus as WORK-031 records its sections (the paste's
third and fourth turns are not available; see the README) and filled from
the entries those turns filed, which carry A's argument in A's words, and
from the readings of 2026-12-08 that tested it. There is no seed prose; the
seeds below are A's sentences as the entries quote them.

**A** marks ChatGPT's proposals; **Record** marks entries, bare, status
read 2026-12-23. Nearly every step here is A's and Proposed.

Working thesis (CLAIM-1801, Proposed, A's): a benchmark is part of the
organization its community develops around, and its history superimposes
three processes, capability development, evaluative depreciation and
resolution exhaustion, which the trajectory alone cannot separate.

---

## §1. Evaluation as infrastructure

**Argues.** A benchmark's state-of-the-art curve is usually read as a
history of technical progress. It is also a history of the instrument: a
community develops around its evaluations, and its activity changes what
they can certify. When a system is selected by judgments of something it
cannot afford to examine fully, the probes used to optimize it cannot
independently certify the result. Evaluation is therefore governed
infrastructure with a lifecycle, not a fixed yardstick.

**Record.** CLAIM-1801 (Proposed). CLAIM-266 (Active, interpretive):
optimization games the probes that train it. CLAIM-1087 (Active): a
co-adapting standard converges to no target.

**Seeds.** CLAIM-1801 (A): "A benchmark's state-of-the-art trajectory is
usually read as a history of technical progress." Executive summary 19 of
"Propose Executive Summaries" A3 (A): "Optimization can exploit what the
probes reward without preserving what they were intended to measure."

**Gaps.** The framing is A's and interpretive.

## §2. Information-theoretic limits on reusing a holdout

**Argues.** A holdout consulted adaptively leaks: each answer the analyst
sees can be used to choose the next query, and exact answers from a fixed
holdout overfit under that reuse. Bounded max-information between data and
an analysis's output bounds the overfitting; answers computed by a
differentially private mechanism, or released only through noisy
thresholds (Thresholdout) or only for significant improvements (the
Ladder), stay valid. So protecting an evaluation channel from revision
does not preserve its corrective capacity: repeated disclosure can deplete
it.

**Record.** LIT-964 (Active), the reusable holdout. THEORY-318 (Active),
THEORY-2462 (Active), THEORY-2463 (Active), THEORY-2470 (Proposed).
NOTE-848 (Skimmed), NOTE-2519 (Read). CLAIM-1968 (Proposed, later):
Thresholdout's guarantee holds as proved, on conditions the record's
statement left out. QUESTION-196 (Open). CASE-474 (Active): numeric check
of the bounds. ARG-297 (Proposed). CLAIM-1736 (Proposed). LEAD-362 (Done).

**Seeds.** CLAIM-1736's title (A): "Protecting an evaluation channel from
revision does not preserve its corrective capacity, since repeated
disclosure can deplete its validity".

**Gaps.** QUESTION-196 is still Open after CLAIM-1968; check whether
CLAIM-1968 answers it before drafting.

## §3. Conditional laws of declining certifiable resolution

**Argues.** For a statistic bounded in [0, 1], an i.i.d. holdout of size n
and a one-sided test, a bound on the adaptive exposure k fixes the finest
improvement τ the benchmark can certify; inverted, a target resolution
allows k_max = (2nτ² − ln(1/β)) / ln 2 bits of exposure, and R(t) =
k_max − k(t) is the remaining budget. A negative budget means the bound no
longer certifies the resolution, not that the benchmark is invalid. This is
a law of certifiable resolution under stated conditions, not of realized
utility; a constant leak per interaction is A's simplifying hypothesis.

**Record.** CLAIM-1711 (Proposed, demonstrated). THEORY-318 (Active).
CASE-474 (Active). NOTE-2482 (Read): Roelofs and colleagues' "at least
10,000 examples is a reasonable minimum test set size to protect against
adaptive overfitting", the empirical face of the √(k/n) scaling, which
estimates no max-information.

**Seeds.** CLAIM-1711, A's illustration as checked: n = 10,000, β = 0.05,
k = 5 bits gives τ_cert = 0.0180; a 2.0-point target allows 7.22 bits,
leaving 2.22.

**Gaps.** The conditions (bounded statistic, i.i.d., one-sided) are the
assistant's, added at filing (curation 2026-12-04). The constant-leak
hypothesis has no test.

## §4. Saturation, overfitting and capability told apart

**Argues.** Evaluative depreciation (adaptive overfitting) and resolution
exhaustion (saturation) can occur apart: a benchmark can stay valid and
become too easy, or stay hard and become overfit. Fresh evaluations
separate them by kind: re-collected test sets show leaderboard growth was
capability, with a constant adaptivity penalty confounded with the
distribution gap; i.i.d. private splits measure the adaptivity gap itself;
score compression among top models against a size-dependent noise term
measures saturation. An association of saturation with age does not
decide what drives depreciation, because saturation is not depreciation.

**Record.** CLAIM-1801 (Proposed) and its note of 2026-12-08. ARG-306
(Proposed). THEORY-2420 (Active): ImageNet and CIFAR-10 re-collected.
THEORY-2619 (Proposed), THEORY-2449 (Proposed): Kaggle. THEORY-2634
(Proposed): Akhtar and colleagues' saturation index. NOTE-2495 (Read): Ott
and colleagues. CASE-475 (Active). ARG-292 (Rejected).

**Seeds.** CLAIM-1801 (A): "The last two can occur apart: a benchmark can
stay statistically valid and become too easy, or stay hard and become
overfit." Its note: "a re-collected set anchors the change of the
depreciation term but not its level".

**Gaps.** No study measures all three on one benchmark (LEAD-361).

## §5. Two clocks: adaptive exposure and organizational development

**Argues.** A benchmark ages by exposure, not by the calendar: its loss of
utility to overfitting tracks the community's adaptive exposure to it.
Meanwhile the same research activity builds the community's productive
capacity while depleting the evaluative capacity of its instruments, so
the two run at different rates. Their ratio, an instrument's useful
lifetime over the community's developmental timescale, says whether
evaluation keeps up. An evaluator's resolution is spent from both sides:
reuse consumes it and success raises the resolution needed.

**Record.** CLAIM-1749 (Proposed, empirical). CLAIM-1752 (Proposed).
CLAIM-1851 (Proposed, later). ARG-292 (Rejected), on why the age finding
does not tell against CLAIM-1749.

**Seeds.** CLAIM-1752's statement: "their ratio, an instrument's useful
lifetime over the community's developmental timescale, characterizes
whether evaluation keeps up".

**Gaps.** CLAIM-1749 is untested; exposure needs a measure (submissions,
papers, public probes) before it can be.

## §6. Technical inheritance and generational development rates

**Argues.** A community's development can be measured by g = −d ln C*(q,
t)/dt, the rate at which the least cost of reaching a fixed target under a
declared accounting falls. Efficiency growth, capability expansion and
developmental acceleration are three distinct measures. What one
generation of work hands the next (techniques, code, models, results) is
technical inheritance, and its rate is what g measures; Hernandez and
Brown's 44-fold fall in the compute needed for AlexNet-level accuracy from
2012 to 2019 is one estimate.

**Record.** CLAIM-1764 (Proposed). THEORY-2421 (Proposed): Hernandez and
Brown, halving about every sixteen months. THEORY-2458 (Proposed): Erdil
and Besiroglu's decomposition. CLAIM-1811 (Proposed): development changes
the conditions of development.

**Seeds.** CLAIM-1764's statement, as above. The curation entry's check: a
doubling time of 15.4 months, reported by A as about sixteen.

**Gaps.** "Technical inheritance" has no TERM. The Anthology of the SOTA,
which A names as a source, is not read for this.

## §7. Benchmark succession

**Argues.** When a benchmark is exhausted, a successor that resolves
capabilities the old one cannot is a candidate instance of requirements
developing through the community's own activity. It must be told apart,
from the history of benchmark generations, from a successor that only
renews competition around another proxy. Abstractions that give little
present benefit but open a new family of problems are where succession
would show.

**Record.** CLAIM-1781 (Proposed). LEAD-354 (Open). CLAIM-470 (Active):
inquiry is a form of specification (the requirements-development reading
the claim borrows).

**Seeds.** CLAIM-1781's statement.

**Gaps.** No criterion is filed that tells development from proxy renewal.

## §8. Governing scientific progress

**Argues.** If evaluation is depleted by use and outpaced by capability,
then a field must govern its instruments: disclosure regimes (how much is
released, to whom, how often), succession policy, fresh-sample
replenishment, and the record of exposure. The record's own evaluations are
a case: running an improving collective under different disclosure regimes
would show whether an unchanged battery loses its power.

**Record.** LEAD-370 (Open). LEAD-361 (Open): the retrospective study.
CLAIM-1736 (Proposed). CLAIM-1851 (Proposed). CLAIM-1754 (Proposed):
governing adds value over routing only where evaluation is incomplete,
endogenous or contested.

**Seeds.** LEAD-370's title (A): "Run the improver-improving collective
with its evaluation battery under different disclosure regimes".

**Gaps.** This section is a programme; nothing in it is run.

---

## Change log

- v1, 2026-12-23: first outline, from WORK-031's prospectus and the
  entries the paste of 2026-12-04 filed, with the 2026-12-08 readings.
