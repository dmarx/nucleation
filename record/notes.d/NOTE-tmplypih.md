---
status: Read
paper: LIT-tmpxnb1l
title: 'Anderson & Schooler — Reflections of the environment in memory'
version: 1
history:
- version: 1
  date: '2026-12-13'
  note: >-
    Read in full by a delegated reader for LEAD-tmp7hpp8: text, figure
    captions, the equations the scan's text layer kept, and the
    references. Copy: a scan of the published article (Psychological
    Science 2(6), pp. 396-408), hosted by the course "Learning in Humans
    and Machines" at
    https://dyurovsky.github.io/learning-humans-machines/class/13-class/papers/anderson1991.pdf,
    a course-hosted copy (ADR-074), fetched 2026-12-13. Equations 7-11
    were lost from the text layer; their content is taken from the prose
    around them. Figure data skipped beyond the captions and the fits the
    text states. No copy was found on the ACT-R site at CMU (its
    publication search returned none for the title).
date: '2026-12-13'
summary: >-
  Memory faces a store too large to keep everything accessible, and would
  be optimal if it made most available what is most likely to be needed. In
  newspaper headlines, speech to children and e-mail, the odds that an item
  is needed next fall as a power function of time since its last use, rise
  as a power function of its past frequency, and fall more slowly after
  spaced than after massed use, as human retention does; a system paying C
  to consider an item of gain G should stop when C > pG.
---
<!-- inactive-ok-file: ARG-tmp0n928 THEORY-tmpf2eat — Proposed; readings and arguments of the forgetting lead (LEAD-tmp7hpp8), cited with their standing -->
<!-- inactive-ok-file: CLAIM-1365 CLAIM-1368 CLAIM-1403 TERM-186 — Proposed; the claims and term the reading bears on -->

# NOTE-tmplypih: Anderson & Schooler — Reflections of the environment in memory

## Contribution

An environment-first account of forgetting. Lower availability is the
right response to lower estimated need; need is estimated from an item's
history of use; and the shape of forgetting, a power function and not an
exponential, is the shape of need decay in the environment. Forgetting
becomes a retrieval-ordering policy under a cost of consideration, not a
malfunction. The paper replaces Anderson and Milson's earlier argument
from library loans and computer file access with data on demands made on
human memory.

## Key insight

A memory system that cannot make everything instantly available should
rank its items by the probability that each is needed now, and stop
considering items once that probability no longer repays the cost of
considering them. The statistics of the environment, not a decay
mechanism, fix what that ranking looks like.

## Assumptions

- The demand stream is exogenous: the environment produces needs and
  memory estimates them. Nothing lets retrieval itself produce later
  demand.
- Need is estimated from the item's own history of use (frequency,
  recency, spacing).
- The gain G of a successful retrieval and the cost C of considering a
  memory are the same for every item; need p is the only item-specific
  term.
- Three sources stand in for the demands on human memory: 730 days of New
  York Times headlines (1986-1987), speech to children in CHILDES, and the
  senders of the first author's e-mail (March 1985 to December 1989).

## Key results

- **The task** (p. 396): "It is just too expensive to maintain access to an
  unbounded number of items." Memory "would be behaving optimally if it
  made most available those items that were most likely to be needed." "In
  any system responsible for managing a vast data base there must be
  failures of retrieval."
- **The stopping rule** (p. 400): "memories are considered in order of
  their need probabilities until the need probability is so low that it no
  longer is worth considering any more. If we let p be the need
  probability, C be the cost of considering a memory, and G be the gain
  associated with a successful retrieval, one should stop when C > pG."
- **Mechanism-neutral** (p. 400): "We prefer a parallel model in which
  different memories are allocated different resources according to their
  need probability"; "whatever memory is doing parallels a correct
  statistical inference."
- **Frequency** (p. 402): future probability is proportional to past
  frequency; "The constant of proportionality (1.0 for New York Times, .76
  for child language, and .9 for mail messages) reflects the rate at which
  new terms are appearing." Log need odds are linear in log frequency below
  frequency 50.
- **Recency** (p. 403): need odds against time since last use follow power
  functions with exponents .73 (headlines), .77 (speech) and .83 (mail);
  "in each case the data do not satisfy an exponential relationship."
- **Spacing** (pp. 404-405): in the environment as in Glenberg's
  experiment, "At short test lags, probability decreases with study lag,
  but the reverse relationship holds for long test lags"; retention
  functions are "steeper for more massed practice" (p. 405).
- **Practice and delay** are approximately additive in log odds, in memory
  and in the environment, with "no investment in the claim that the
  effects are truly additive" (p. 404).
- **The causal reading, hedged** (p. 405): "We also believe that there is a
  causal link here ... However, it is possible to hold out for the
  hypothesis of an accidental correlation between the two."
- **A strength model** (pp. 405-407): summed traces whose strength decays
  as a power function, with a decay rate that falls with the spacing since
  the previous presentation, reproduces the practice, spacing and additivity
  data; the form of its spacing equation is "a bit arbitrary" (p. 407).
- **Why the environment looks like this** (p. 407, after Anderson and
  Milson 1989, [LIT-tmpoeeg7](../literature.d/LIT-tmpoeeg7.md), and Burrell 1980): items vary in a "desirability" that sets
  their rate of use and rises and falls with an item-specific volatility;
  "an item that has had a number of massed presentations a long while ago
  is identified as probably being a volatile item that had a momentary rise
  to high desirability and is no longer in use."

## Concepts

- **need probability** — the probability that a particular memory trace
  is needed now; **need odds** p/(1 − p).
- **C, G** — the cost of considering a memory and the gain of a successful
  retrieval.
- **desirability, volatility** — in the environment model, an item's rate
  of use and how much that rate changes.

## Connections

Anderson's rational analysis of memory (Anderson 1989, 1990) and Anderson
and Milson (1989, [LIT-tmpoeeg7](../literature.d/LIT-tmpoeeg7.md), not read), whose model of need was borrowed from "library
borrowings and accesses to files in computer systems", which this paper
calls "an argument by analogy" (p. 401). The record holds that earlier
paper only second-hand: [QUESTION-095](../questions.d/QUESTION-095.md) names Anderson and Milson's need
probability as "the formal 'expected reuse' for internal memory", and
[NOTE-873](NOTE-873.md) quotes Lieder and Griffiths' reading of it as a resource-rational
stopping rule; this note's stopping rule is that rule from a primary
source.

## Bearing on the record

- **[QUESTION-552](../questions.d/QUESTION-552.md)**, partial answer to its first item, what to cool: a
  rule for lowering availability by estimated need, with a cost per
  consideration and a gain per retrieval. Silent on condensing, erasing
  and governance. [THEORY-tmpf2eat](../theory.d/THEORY-tmpf2eat.md) `bears_on` it.
- **[QUESTION-095](../questions.d/QUESTION-095.md)**: the empirical companion of the Anderson and Milson
  need probability the question cites; recency and spacing, not only
  recurrence, are evidence of reuse. [THEORY-tmpf2eat](../theory.d/THEORY-tmpf2eat.md) `bears_on` it.
- **[CLAIM-1368](../claims.d/CLAIM-1368.md)**: bounds it from the other side. The analysis is optimal
  because the demand stream is exogenous; it does not cover a store whose
  retrieval shapes its later demand, which is [CLAIM-1368](../claims.d/CLAIM-1368.md)'s case. [ARG-tmp0n928](../arguments.d/ARG-tmp0n928.md)
  argues this.
- **[CLAIM-1440](../claims.d/CLAIM-1440.md)**: a parallel. The same premise for a mind: keeping costs
  access, not storage. An analogy; no edge.
- **[CLAIM-1403](../claims.d/CLAIM-1403.md)**: a parallel. C > pG is a one-term version of its cost: C is
  the attention an item takes where it is not needed, pG the value of
  having it at hand. With G uniform, what is most likely needed earns easy
  reach, which [CLAIM-1403](../claims.d/CLAIM-1403.md) denies once G varies by entry.
- **[CLAIM-1594](../claims.d/CLAIM-1594.md)**: a parallel to its first ground, recurring economy,
  estimated from frequency, recency and spacing; its other three grounds
  are cases of large G and small p that the uniform-G analysis cannot
  represent.
- **[CLAIM-1365](../claims.d/CLAIM-1365.md), [TERM-186](../terms.d/TERM-186.md)**: a parallel on availability, which the paper
  grades continuously by need with one threshold set by C/G, closer to a
  ranking than to discrete tiers. Nothing on standing or fidelity.
- **[CLAIM-1455](../claims.d/CLAIM-1455.md), [CLAIM-758](../claims.d/CLAIM-758.md)**: none.

## Limitations

- Exogenous demand by construction; the authors do not consider retrieval
  that shapes later need.
- G is uniform, so a rare need of high value cannot appear.
- The causal claim is hedged by the authors; the evidence is a match of
  functional forms between three environmental sources and laboratory
  data.
- Fits are taken below frequency 50; the authors set aside the
  high-frequency tail as unlike memory experiments.
- Availability only: nothing on whether what is forgotten stays stored.

## Open questions

Whether the same functional forms hold for demand streams that the
system's own retrieval shapes, and how the stopping rule changes when G
varies by item.
