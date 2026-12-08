---
status: Read
paper: LIT-3099
title: 'Snow Queen is Evil and Beautiful: Experimental Evidence for Probabilistic Contextuality in Human Choices'
version: 1
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Read in full for LEAD-182 on 2026-12-08, from the arXiv PDF
    1711.00418v8 (21 March 2018, 12 pages, text layer extracted), every
    section, the footnotes and the references; page numbers below are that
    PDF's. The quotes were checked against that text by the filer. The
    statistic and its bootstrap interval were recomputed from Tables 1-3
    (scratch/studies/lead-182/recheck_readings.py): 0.452 and [0.226,
    0.668] for the correct responses, exactly as printed; 0.276 and
    [0.012, 0.502] for all responses, against the printed 0.279 and
    [0.008, 0.506], the difference being the tables' rounding. CASE-053's
    quotations from this paper, read on 2026-10-10, were checked and are
    exact.
date: '2026-12-08'
summary: >-
  About 450 Mechanical Turk respondents a context each make two choices,
  a character and a characteristic from Andersen's story, under an
  instruction that the pair match the story. The system signals heavily
  and is still contextual by the Contextuality-by-Default criterion:
  0.452 on the correct responses (99.99% bootstrap interval [0.226,
  0.668]) and 0.279 on all responses ([0.008, 0.506]). Contextuality on a
  correct-response system of this design depends on the marginals alone.
---
<!-- inactive-ok-file: CASE-329 CASE-328 — Proposed; the design and simulation this reading bears on -->

# NOTE-tmpkhoif: Snow Queen is Evil and Beautiful: Experimental Evidence for Probabilistic Contextuality in Human Choices

## Contribution

The first behavioural data set reported contextual under
Contextuality-by-Default (CbD), the criterion that discounts direct
influences (signalling) instead of assuming them away. Earlier behavioural
imitations of the Bell experiment all came out noncontextual once their
signalling was counted. This one is designed so that the correlations are
as large as possible, large enough to outweigh the signalling.

## Key insight

Make the within-context correlations perfect by instruction, with the
sign pattern odd (three pairs matching the same way, one the other way),
and contextuality then turns on whether the marginals shift by less than
the criterion allows. Large signalling is compatible with contextuality
proper if the correlations are large enough.

## Assumptions

- Between subjects: "each respondent should be assigned to a single
  context only" (p. 10), so the four pairs are stochastically unrelated,
  as CbD requires. Asking one person all four would create an empirical
  joint distribution, "a nuisance relation" (p. 10).
- Binary coding of each choice, +1 and −1, "no matter which" option
  (Table 2 caption, p. 7).
- Rank-4 cyclic system (the Bell layout): contents α1 (Gerda or the Troll),
  α2 (the Snow Queen or the Old Finn Woman), β1 (Beautiful or
  Unattractive), β2 (Kind or Evil); contexts (α1, β1), (α1, β2),
  (α2, β1), (α2, β2) (Table 1, p. 5).
- "Direct influence" is a mathematical term, "defined by the differences
  between the distributions of random variables measuring (responding to)
  the same property in different contexts" (p. 9), not a claim about a
  psychological mechanism.

## Key results

- **The criterion** (Inequality 2, p. 4): the system is noncontextual iff
  the CHSH sum minus the summed marginal differences of the α's and of
  the β's is at most 2. With the differences zero it reduces to CHSH.
- **Sample** (p. 5): 1,989 signed up on Mechanical Turk, 1,799 completed;
  447, 453, 446 and 453 a context, of whom 425, 429, 410 and 388 answered
  "correctly" (Table 1). "The number of respondents was planned to exceed
  1600, estimated to be more than sufficient for construction of 99.99%
  bootstrap confidence intervals." Data collected 12-14 January 2017.
- **Correct responses** (p. 6): "the left-hand side of Inequality 2
  equals 0.452"; "the 99.99% bootstrap confidence interval for the left
  hand side of Inequality 2 is [0.226, 0.668]", none of 400,000 resamples
  non-positive. Signalling is large: P(Kind) is 0.841 with the Gerda and
  Troll pair and 0.374 with the Snow Queen and Old Finn Woman pair
  (Table 2, p. 7).
- **All responses** (p. 6): "the left-hand side of Inequality 2 equals
  0.279"; 99.99% interval "[0.008, 0.506]".
- **The claim** (p. 9), of the hypothesis that behavioural
  context-dependence is direct influence only: "This hypothesis is now
  falsified."
- **Is it forced by the design?** (p. 9): on the correct responses the
  correlation term is at its maximum, 4, so "The system's
  (non)contextuality therefore is determined entirely by" the summed
  marginal differences (expression 4), contextual iff it is below 2. A
  correct-response system with every marginal shifted by 0.07 (Table 4)
  is noncontextual, and a uniformly random quadruple of means is
  noncontextual with probability "about 0.6667. This is hardly a 'rare'
  event."
- **A design template** (p. 10): label the values ±1 and "create a 'story
  line' in which +1 of Aij and +1 of Bij are associated with a very high
  probability in three out of four pairs Aij, Bij, and with a very low
  probability in the fourth pair (or vice versa)."

## Claims

| id | claim | strength | support |
|---|---|---|---|
| C1 | The correct-response system is CbD-contextual | strong | 0.452, 99.99% bootstrap interval excludes 0; recomputed here |
| C2 | The all-response system is CbD-contextual | moderate | 0.279, 99.99% interval's lower end 0.008 |
| C3 | Not all behavioural context-dependence is direct influence | moderate | C1 and C2, on one design; disputed in print ([CASE-053](../cases.d/CASE-053.md)) |
| C4 | The result is not forced by the design | moderate | the Table 4 counterexample and the Monte Carlo figure; see Limitations |

## Concepts

- **Marginal selectivity** (consistent connectedness, no-signalling): a
  variable's distribution does not change with the context it is
  measured in.
- **Contextuality proper**: the variables measuring one property in two
  contexts must differ more, as random variables, than the difference
  in their distributions explains.
- **Correct responses**: the pairs that match the story line; about 8%
  of respondents chose otherwise (p. 5).

## Connections

It answers Dzhafarov, Zhang and Kujala's survey ([LIT-264](../literature.d/LIT-264.md)), which found no
behavioural data contextual and proposed that all of it is direct
influence. That survey is one of the two sources (p. 4) of the
hypothesis this paper calls falsified. Lo, Sadrzadeh and Mansfield ([LIT-3098](../literature.d/LIT-3098.md)) cite the
same criterion for their Winograd pair.

## Bearing on the record

- **The lead's question** ([LEAD-182](../leads.d/LEAD-182.md)): is it an adequately powered CbD test
  on human pragmatic judgements, with signalling accounted for and outcome
  coding fixed in advance?
  - *Human judgements*: met.
  - *Pragmatic content*: not met. The choices are instructed matching of
    story characters to traits; nothing turns on what an utterance does.
  - *Signalling accounted for*: met. The CbD criterion discounts it, and it
    is large.
  - *Adequate power*: met for the effect found. The sample was planned
    for a 99.99% interval, not by a power analysis against a stated
    effect, and the effect is large because the instruction makes the
    correlations perfect.
  - *Outcome coding fixed in advance*: partly. The ±1 coding is fixed by
    the design and is immaterial to the verdict. Whether to count the 8%
    of "incorrect" responses is not fixed: the paper reports both systems
    and leaves the choice open ("one might consider the legitimacy of
    excluding incorrect choices as outliers", p. 9). No preregistration
    is mentioned. Both systems are contextual, but the headline figure is
    the one with the responses excluded.
- **[CASE-053](../cases.d/CASE-053.md)** quotes the paper exactly. Its "about 450 MTurk respondents
  per context" is the assigned count; the correct-response system the
  quoted 0.452 is computed on has 388 to 429 a context.
- **[CLAIM-325](../claims.d/CLAIM-325.md)**: unchanged. The paper is the contextual result on
  non-pragmatic content that its defeat condition excludes.
- **[CASE-329](../cases.d/CASE-329.md)** and **[CASE-328](../cases.d/CASE-328.md)**: the precedent the design takes. The large
  effect is bought by perfect correlations, which free pragmatic answers
  will not have; the simulation's sample sizes are for a violation of
  about 0.19, a fraction of this one.
- **The faces study** ([LIT-3100](../literature.d/LIT-3100.md), read beside this one) uses the same kind
  of perfect correlation with an even sign pattern, which this paper's
  template excludes; see its NOTE.

## Limitations

- The perfect correlations are made by the instruction. On the correct
  responses, the verdict is then a fact about the marginals alone
  (expression 4, p. 9): the system is contextual because the choices
  between characters shift by less than 2 in sum across contexts. The
  paper's Monte Carlo answers whether such a system is rare under a
  uniform prior on the means, which is not the question of what
  mechanism the respondents follow.
- One design, one story, one sample. Yearsley and Halliwell's reply to
  the follow-up study, which [CASE-053](../cases.d/CASE-053.md) read, disputes whether richer
  direct-influence models can explain such data; this paper does not
  meet that objection, which postdates it.
- The exclusion of "incorrect" responses is not fixed in advance.

## Open questions

Whether CbD contextuality survives in a design where the correlations are
not imposed by the instruction, so that both the correlations and the
signalling are free to be what the respondents make them: the design of
[CASE-329](../cases.d/CASE-329.md).
