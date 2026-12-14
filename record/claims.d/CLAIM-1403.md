---
number: 1403
status: Proposed
formerly:
- CLAIM-tmpg2wk1
title: 'A tier is priced by retrieval noise and recovery'
statement: >-
  The tier an entry is kept in can be chosen by its cost over a review
  horizon, the sum of maintenance, the attention it consumes in contexts
  that do not need it, the expected cost of recovering it, the expected
  loss when it cannot be recovered in time, and the cost of moving it,
  under hard constraints of accountability, reproducibility, protected
  dissent and obligation that no sum overrides; so that what saves most
  reconstruction, not what is used most often, earns easy reach, and an
  entry rarely needed but costly to lose is not cooled for its rarity
version: 1
role: thesis
warrant: interpretive
defeated_if: >-
  A record in which the tier that minimizes the stated cost, with its
  constraints met, is the one recency or frequency of use alone would
  choose for every entry; or one in which the retrieval-noise term cannot
  be assigned to entries one at a time, because an entry's noise depends
  on which others are in default retrieval, and no corpus-level form of
  the rule picks tiers better than use does.
tags:
- databases
- information-retrieval
- operations-research
date: '2026-11-26'
line:
- records-of-inquiry
- nucleating-argument
works:
- organizational-origins-of-misalignment
rests_on:
- CLAIM-303
- CLAIM-314
bears_on:
- QUESTION-552
uses:
- TERM-186
summary: >-
  A27 §§4, 7 and 8 and A29 §§5 and 7 of the exchange "Alignment
  consequences brainstorm" (ChatGPT, 2026-11-26), extending [CLAIM-303](CLAIM-303.md)'s
  pricing of filing to the pricing of a tier. A's cost profile is
  J_e(k) = maintenance + retrieval noise + expected reactivation + expected
  unavailability loss + transition; its five retention values are current
  utility, reconstruction value, dependency value, negative knowledge and
  developmental option value. A29 §7 cites [CLAIM-308](CLAIM-308.md) correctly for the
  reconstruction-weighted rule. The assistant's check: A's per-entry sum
  sits uneasily with A27 §4's own point, held in [CLAIM-314](CLAIM-314.md), that an entry's
  cost depends on the rest of the corpus; [ARG-262](../arguments.d/ARG-262.md) narrows the claim
  accordingly. The wording is A's (ChatGPT, in the exchange of 2026-11-26);
  adopting it is the owner's call.
---
<!-- inactive-ok-file: ARG-tmpx66c2 THEORY-tmprh1iu — Proposed; readings and arguments of the forgetting lead, cited with their standing -->
<!-- inactive-ok-file: CLAIM-314 ARG-262 CLAIM-1368 — Proposed; the held claim it rests on, the argument filed beside it, and entries cited from the same exchange -->

# CLAIM-1403: A tier is priced by retrieval noise and recovery

## The claim

A27 §7, for an entry e and a tier k:

  J_e(k) = C_maintenance(k) + C_retrieval noise(k) + E[C_reactivation(k)]
           + E[L_unavailability(k)] + C_transition(k).

| Cost | Interpretation |
|---|---|
| Maintenance | Work required to keep the entry coherent and current |
| Retrieval noise | Attention consumed when it appears in irrelevant contexts |
| Reactivation | Work required to recover the entry or resume inquiry |
| Unavailability | Valuable activity lost because it cannot be recovered adequately or in time |
| Transition | Cost of cooling, condensing, migrating or restoring the entry |

"The last two prevent the model from simply recommending deletion of
everything infrequently used." And the sum is not sovereign: "There are
also hard constraints involving accountability, reproducibility, protected
dissent, obligations, and deadlines."

A27 §8 lists what forgetting would lose: current utility, reconstruction
value, dependency value, negative knowledge, and developmental option value,
"the hardest to price". Hence: "I would not use PageRank, citation counts,
recency or access frequency as the sole criterion for forgetting."

## Reconstruction, not frequency

A29 §7. Entry A is used 20 times at 1 unit of reconstruction per use;
entry B twice at 100. "Frequency alone would favor A. A
reconstruction-cost-sensitive policy might favor B." Checked: 20 × 1 = 20
against 2 × 100 = 200 units of reconstruction avoided. This is [CLAIM-308](CLAIM-308.md)'s
rule moved from filing to availability: recurrence weighted by
reconstruction cost. [CLAIM-303](CLAIM-303.md) already quotes the same point about
filing: "a rare, expensive-to-reconstruct argument might deserve persistence
more than an often-repeated trivial observation."

## The externality, and the assistant's check

A27 §4 says retention "cannot necessarily be determined in isolation": with
S the working corpus, an entry's marginal cost is
ΔC(e | S) = C(S ∪ {e}) − C(S), which includes its effect on "the
retrieval, interpretation and verification of other knowledge". This is
held: [CLAIM-314](CLAIM-314.md) shows that recognizing which stored answer covers a new
question grows with the store, so "per-item break-even decisions are not
independent".

*The assistant's (Claude, in this session).* A27 §7's J_e(k) then prices
each entry alone, with a retrieval-noise term that is a property of the
entry. The two do not fit unless noise is additive over entries. When it is
not, as [CLAIM-314](CLAIM-314.md) says, the rule has to be stated over the working corpus:
choose the set of hot entries that minimizes total cost, not each entry's
tier one at a time. [ARG-262](../arguments.d/ARG-262.md) records this narrowing. A27 §4's own
illustration (20 relevant results among 100, 80 distractors moved out of
default retrieval in steps) is correct arithmetic, the relevant fraction
going from 20 % to 20/(100 − c), and 100 % at c = 80, checked with
`python3 -I`, but it assumes, as A says, that no relevant result is
cooled.

## The collector's own cost

A29 §5: "The collector's activity must itself satisfy Nucleation's
amortization criterion. A sophisticated retention apparatus that costs
more to operate than the retrieval work it saves would be another instance
of organizational overdevelopment." The transition term is where that
cost enters.

## What it does not say

That one score should decide. A29 V keeps tracing, compression and caching
apart because each establishes something the others cannot: "A tracing
algorithm cannot establish semantic redundancy. A compression algorithm
cannot establish normative importance. A caching algorithm cannot establish
which knowledge the institution has an obligation to preserve. Combining
all three into an opaque relevance score would recreate the optimization
pathology we have been discussing." The hard constraints above are where
the third enters.


That use is no evidence. Use is evidence of current utility; [CLAIM-1368](CLAIM-1368.md)
is A's warning that in a record use is partly produced by availability, so
it is weaker evidence than in a cache. [CLAIM-1148](CLAIM-1148.md)'s maintained nuclei are
one way developmental option value can be kept without keeping everything
hot.

## Note of 2026-11-27: Gupta, Liu and Zou, read


[THEORY-2316](../theory.d/THEORY-2316.md) corroborates this claim's term for "the attention it consumes in contexts that do not need it" and gives it a magnitude. On contract question answering, adding distractor documents from K=1 to K=50 lowers F1 from 74.3 to 47.5, averaged over four models including two frontier ones ([NOTE-2425](../notes.d/NOTE-2425.md)). For a record read into a model's context, entries the task does not need are this cost.

## Note of 2026-12-13: Bacon, Cheng and Rajan (2004), read

A parallel. Bacon, Cheng and Rajan ([LIT-tmp94ci9](../literature.d/LIT-tmp94ci9.md), [NOTE-tmpc8jq2](../notes.d/NOTE-tmpc8jq2.md), §7) price
a collector by its collection cost κ, frequency φ, mutation overhead µ and
metadata space σ, with total time τ = φκ + µ (eq. 6): the cost of a review
pass, how often it runs, the cost added to every filing, and the
bookkeeping kept. This claim prices a tier per entry; Bacon prices the
policy that maintains tiers, which this claim's transition term only
touches.

## Note of 2026-12-13: Wilson (1992), read

A parallel. Wilson ([LIT-tmpel7o9](../literature.d/LIT-tmpel7o9.md), [NOTE-tmp4uqhb](../notes.d/NOTE-tmp4uqhb.md), §2.7, p. 16): "All garbage
collection strategies involve similar space-time tradeoffs—garbage
collections are postponed so that garbage detection work is done less
often, and that means that space is not reclaimed as quickly", and the cost
of holding garbage is locality, not space alone. Deferring review trades
detection work against carrying cost, which here is attention in contexts
that do not need the entry.

## Note of 2026-12-13: Kildall (1973), read

Parallel ([LIT-tmpr8yno](../literature.d/LIT-tmpr8yno.md), [NOTE-tmpa3yrd](../notes.d/NOTE-tmpa3yrd.md)); no relation. Kildall displaces
"the register containing the live expression with the largest distance
to its occurrence" (§6, p. 201): a rule by when an item is next needed,
not how often, with every reload costing the same, the case of this claim
with constant recovery cost. The record's paging readings ([THEORY-338](../theory.d/THEORY-338.md))
hold the bound such rules are measured against.

## Note of 2026-12-13: Weiser (1984), read

Parallel ([LIT-tmpq1jm6](../literature.d/LIT-tmpq1jm6.md), [NOTE-tmp6egnq](../notes.d/NOTE-tmp6egnq.md)); no relation. Weiser weighs
reusing earlier slicing work "at the expense of remembering the value of
R for all slices" (p. 355): retention against reconstruction, named but
not priced.

## Note of 2026-12-13: Chaitin (1982), read

Supports and narrows ([LIT-tmpf5bts](../literature.d/LIT-tmpf5bts.md), [NOTE-tmp7jf4l](../notes.d/NOTE-tmp7jf4l.md), [THEORY-tmprh1iu](../theory.d/THEORY-tmprh1iu.md), an analogy, so no edge (the owner's ruling of 2026-12-14)
). Chaitin's demotion cost is frequency-weighted
recovery work, lowered when a value "can be redone" (§5, p. 100), which
supports pricing by recovery. But the value spilled is the one whose cost
"divided by its current degree is as small as possible": a price relative
to the contention it relieves, not the entry's own sum. It also never
demotes what "cannot help" and allows "negative cost". Argued in
[ARG-tmpx66c2](../arguments.d/ARG-tmpx66c2.md); [THEORY-375](../theory.d/THEORY-375.md)'s finding that no compared replacement value
"weighs what a region would cost to fetch again" marks the gap this
claim's reactivation term fills.

## Note of 2026-12-13: Anderson and Schooler (1991), read

A parallel ([LIT-tmpxnb1l](../literature.d/LIT-tmpxnb1l.md), [NOTE-tmplypih](../notes.d/NOTE-tmplypih.md)); no relation. Their stopping rule,
"stop when C > pG" (p. 400), is a one-term version of this claim's cost: C
the attention an item takes where it is not needed, pG the expected value
of having it at hand. With G the same for every item, what is most likely
to be needed earns easy reach, the use-based choice this claim denies once
the loss of missing an entry varies by entry. The two agree when G varies;
the paper does not let it. The note is the assistant's (Claude, in this
session).

## Note of 2026-12-13: Bjork and Bjork (1992), read

A parallel to two terms ([LIT-tmpi6yze](../literature.d/LIT-tmpi6yze.md), [NOTE-tmpx4xos](../notes.d/NOTE-tmpx4xos.md)); no relation.
Retrieval noise is interference within the set of items a cue designates
(p. 43), so an item's noise depends on its competitors, the
non-independence this claim's own caveat names. Recovery is cheap for what
is high in storage strength, "relearnable at an accelerated rate" (p. 49).
The note is the assistant's (Claude, in this session).
