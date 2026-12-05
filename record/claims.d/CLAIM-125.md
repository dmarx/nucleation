---
number: 125
status: Active
formerly:
- CLAIM-tmpnyfix
title: 'Two open problems for cover-changing transport'
statement: >-
  Directed transport between empirical models whose covers change has two
  open problems: when it preserves decision-relevant information, and how it
  extends to signalling data
version: 8
history:
- version: 2
  date: '2026-10-10'
  note: >-
    Restated on 2026-10-10 after CLAIM-245, CLAIM-237 and
    CLAIM-235: part 1 posed on menus of experiments, part 2 given
    its monotone quantity, and the signalling evidence re-grounded.
    Version 1's condition read: 'An existing framework characterizes,
    for stochastic maps between empirical models with different
    covers, when they preserve decision-relevant information (an
    informativeness order such as Blackwell's, relative to a stated
    family of decisions), and extends that characterization, or the
    classification of classical transports, to signalling data.' The
    title is unchanged.
- version: 3
  date: '2026-10-29'
  note: >-
    Eleventh status review (ADR-057, ADR-059). CLAIM-207, granted on
    2026-10-10, is written in. The half of the bridge question that
    simulations answer is answered for kernels between empirical
    models, not for translation, which reaches them only once one
    kernel family is fixed across utterances and derived from the text
    channel. 'What it does not say' now says so. The title and the
    defeat condition are unchanged.
- version: 4
  date: '2026-10-29'
  note: >-
    Promoted at the eleventh status review (ADR-057) on the owner's
    assent. Both premises, CLAIM-121 and CLAIM-070, are Active, and so
    is every ground. CLAIM-237 and CLAIM-245 were written in at
    version 2 and CLAIM-207 at version 3, so no objection is live.
    Nothing in the record meets the defeat condition. The title, the
    defeat condition and the warrant are unchanged.
- version: 5
  date: '2026-11-11'
  note: >-
    A dated note says that the note of 2026-10-10, "displaced without
    argument", repeats version 1's reading that signalling is typical of
    language data, which version 2 withdrew, and gives version 2's
    position. No other change.
- version: 6
  date: '2026-11-11'
  note: >-
    Stale text corrected, from the by-topic reading review of
    2026-11-11: the note of 2026-10-27 says THEORY-174's
    characterization half stays Proposed. THEORY-174 was promoted
    on 2026-10-29. A dated correction after the note says so, as
    CLAIM-121 and CLAIM-245 carry; the note is kept as written and
    the grounds are unchanged. No other change.
- version: 7
  date: '2026-11-22'
  note: >-
    A dated note says what LEAD-072 found about testing the signalling
    counts 'How much signalling language data carry' quotes. No other change.
- version: 8
  date: '2026-12-05'
  note: >-
    At the owner's proposal of 2026-12-05 to tag opportunities for
    novelty and suspected novelty (ADR-tmp9ies6): two problems the
    works read do not settle; the converse of the first is still
    open. No other change.
role: thesis
warrant: interpretive
defeated_if: >-
  An existing framework characterizes, for stochastic maps between
  families of empirical models indexed by situations and with different
  covers, when the source's decision-relevant information is recoverable
  from the target (an informativeness order on menus of experiments,
  relative to a stated family of decisions) or bounds its loss by a
  deficiency, and extends that characterization, or the classification
  of classical transports, to signalling data.
tags:
- contextuality
- mathematics
- novelty-opportunity
date: '2026-10-09'
line: pragmatic-transport
rests_on:
- CLAIM-121
- CLAIM-070
grounds:
- THEORY-720
- LIT-846
- LIT-847
- LIT-845
- THEORY-1096
- THEORY-177
summary: >-
  [CLAIM-100](CLAIM-100.md) narrowed. Simulations between empirical models already give
  directed stochastic transport between scenarios whose covers change,
  and settle when it preserves global compatibility. What is left open is
  decision-relevant information and signalling data.
complements:
- CLAIM-126
- CLAIM-127
---
<!-- inactive-ok-file: CLAIM-937 CASE-359 — new; what LEAD-072 filed on 2026-11-22 -->
<!-- inactive-ok-file: CLAIM-001 — Proposed; open, and cited as the objection the superseded claim drew -->
<!-- inactive-ok-file: CLAIM-100 — Superseded; replaced, and cited as the history this entry narrows -->
<!-- inactive-ok-file: CLAIM-127 — Proposed; cited for its routes to signalling in elicitation, open -->

# CLAIM-125: Two open problems for cover-changing transport

## The claim

[CLAIM-100](CLAIM-100.md) posed the extension of sheaf-theoretic contextuality to directed
transport between observational scenarios whose covers change as the open
mathematical problem. It took that problem from A93's research opportunity
and A94's bridge question: "Under what conditions can a directed stochastic
transport preserve the decision-relevant information of a context-indexed
empirical model while changing its observational cover or global
compatibility structure?"

Half of that question is answered. Simulations between empirical models map
each target measurement to a jointly measurable set of source measurements,
so they are directed, stochastic and free to change the cover:

- Karvonen 2018 ([LIT-846](../literature.d/LIT-846.md)) builds the category of empirical models;
- Abramsky, Barbosa, Karvonen and Mansfield 2019 ([LIT-847](../literature.d/LIT-847.md)) give simulations
  as morphisms of a comonad;
- Barbosa, Karvonen and Mansfield, "Closing Bell" ([LIT-845](../literature.d/LIT-845.md)), characterise
  in Theorem 44, as corrected in arXiv v2, exactly which maps between model
  sets are classical transports.

Such transports preserve noncontextuality and cannot raise the noncontextual
fraction ([THEORY-174](../theory.d/THEORY-174.md)). The manuscript's Propositions 1 and 2 ([CLAIM-121](CLAIM-121.md),
[CLAIM-070](CLAIM-070.md)) are special cases of Karvonen's natural transformations.

Two parts remain open, and they are this claim:

1. **Decision-relevant information.** None of these works compares source
   and target models by what they let a decision-maker do. The comparison
   the bridge question asks for is an informativeness order in Blackwell's
   sense ([THEORY-156](../theory.d/THEORY-156.md)), relative to a family of decisions, taken across a
   change of cover. When a classical or contextual transport preserves that
   order is not addressed.

   Restated on 2026-10-10 ([CLAIM-237](CLAIM-237.md)): Decision-relevant information.
   Posed for families of models indexed by situations, each context an
   experiment and the model a menu of them. Under the menu order the
   preservation direction holds automatically for state-independent
   classical simulations, so what is open is the converse, the source's
   information recoverable from the target, and a deficiency bound.
2. **Signalling data.** All three works assume no-signalling models: their
   compatibility condition generalises no-signalling. Pragmatic judgements
   need not satisfy it. Contextuality-by-Default ([LIT-777](../literature.d/LIT-777.md)) treats
   inconsistently connected systems within one scenario, but not transport
   between scenarios.

   Added on 2026-10-10 ([CLAIM-245](CLAIM-245.md)): Per-content signalling is not
   monotone under context-wise recodings, and CbD contextuality can be
   created or removed by them; the quantity a transport can be asked to
   bound is the joint overlap discrepancy, which one kernel cannot raise.

## What it does not say

It does not say the global-compatibility problem is open: for no-signalling
models and non-adaptive procedures it is settled. It does not say that
diffusion or any other practice fails to transport meaning; [CLAIM-001](CLAIM-001.md)'s
objection was to [CLAIM-100](CLAIM-100.md) and concerned covers, which this claim no longer
holds open. Nor does it say the two open parts are hard. It says only that
the literature read here does not settle them. Nor does it say the
answered half reaches translation. The simulations, and Propositions 1 and 2 as their special
cases, are about kernels between empirical models, which map readers'
judgements to readers' judgements. A translation is a channel on texts,
T(v | u). For one source–target pair, a constant kernel meets their
hypotheses at zero distortion ([CLAIM-207](CLAIM-207.md)). They bear on translation only
once one kernel family is fixed across utterances and derived from the text
channel. No work read here does that, and it is not one of this claim's two
parts.

## Prior art

The simulations works above come first. Gogioso and Pinzani's topology and
geometry of causality ([LIT-808](../literature.d/LIT-808.md), [LIT-788](../literature.d/LIT-788.md)) define empirical models on any
open cover, with a lattice of covers and restriction to finer ones, but
within one family of spaces rather than as transport between scenarios.

## How much signalling language data carry

Wang, Sadrzadeh, Abramsky and Cervantes's journal follow-up to [LIT-842](../literature.d/LIT-842.md)
([LIT-851](../literature.d/LIT-851.md), read in [NOTE-654](../notes.d/NOTE-654.md)) bears on the second open part. It
does not consider transport. But it measures signalling in 90 rank-2
noun–verb systems from corpus data:

- Mean signalling is about 1.35 out of a possible 4.
- 69 of the 90 systems signal.
- 34 signal enough that they cannot be contextual at all.

The counts suggest that signalling is common in these corpus data.
(Version 1 read: "So for language data signalling is the typical case, not
an edge case, and an extension to signalling data is not optional.") The
counts are weak evidence ([CLAIM-235](CLAIM-235.md)): 51 of the 90 systems have Δ of
0, 2 or 4, and with one occurrence per context a system with no signalling
gives Δ̂ of 0, 2 or 4 with expectation 2. The conclusion that an extension
to signalling data is not optional rests instead on the reading of [LIT-264](../literature.d/LIT-264.md)
([NOTE-235](../notes.d/NOTE-235.md): behavioural data have plenty of inconsistent connectedness) and
on [CLAIM-127](CLAIM-127.md)'s routes to signalling in elicitation. The paper also gives a
quantity a transport could be asked to preserve or bound ([THEORY-177](../theory.d/THEORY-177.md)).
That quantity is each content's least direct influence of context in a
canonical causal model, which equals the total-variation distance between
the content's two marginals. Whether classical simulations ([THEORY-174](../theory.d/THEORY-174.md))
can increase it is not addressed by any work read here.

## Note of 2026-10-10: displaced without argument

Later turns moved this entry aside without arguing against it.

- A203 §36 gives the heading "The most important unresolved mathematical
  problem" to a different problem: a relational signature that is stable
  under transformations, sufficient for a family of decisions and
  discriminating on designated contrasts ([QUESTION-027](../questions.d/QUESTION-027.md)).
- A218's October outline demotes this entry's two parts. In outline v7
  (A178) they were the first two research questions: RQ1,
  "Information-preserving transport across changing covers", and RQ2,
  "Direct contextual effects". In A218 they appear as chapter items:
  Ch11.7 "Changing observational covers", Ch11.8 "Signalling and direct
  contextual effects", and Ch16.8 "Changing-cover transport and direct
  contextual effects". Part 1 survives among the research questions only
  inside RQ4's general transport question, which names "observational
  covers" but not decision-relevant information. Signalling has no
  research question in A218, although the record found signalling typical
  of language data ([NOTE-654](../notes.d/NOTE-654.md)). A218's priority theorem target is
  now "identifiability of task-sufficient structure without
  identifiability of the full latent model".

No turn gives a reason for either move, and nothing in them answers either
part. Both parts stay open. The narrowed form of [QUESTION-027](../questions.d/QUESTION-027.md), for
decisions outside the observed probes, is the factorization-side analogue
of part 1.

## Note of 2026-10-10: restored to the agenda (A232)

The converse of the note above. At U61 the owner asked for an updated
proposal, and the assistant's draft (A232 §10) puts part 1 back as one of
its four formal problems: "**F3 — Directed decision preservation:** Relate
source-to-target Bayes-risk change, actual receiver recovery, and
admissible changes of observational cover." It gives no argument for the
move, as A203 and A218 gave none for the displacement. Part 2 does not come
back as a problem of its own. Formal contextuality in pragmatic data
"remains an exploratory branch, requiring appropriate handling of direct
influences and sufficiently powered observation". This is the
interlocutor's draft, not a manuscript, and nothing in it answers either
part. Both stay open.

## Note of 2026-10-27: grounded in what it uses of Blackwell

The status review of this date ([ADR-057](../decisions.d/ADR-057.md)) moved this claim's ground from
[THEORY-156](../theory.d/THEORY-156.md) to [THEORY-1096](../theory.d/THEORY-1096.md). It uses Blackwell's definitions (an experiment, a
garbling, the informativeness order) or the easy direction, that a
garbling never helps a decision-maker free to choose any rule. Both hold
on any outcome spaces, with the proof written out there. [THEORY-156](../theory.d/THEORY-156.md)'s
general converse, which stays Proposed, is not used. Quotations of
[THEORY-156](../theory.d/THEORY-156.md) above are of the definitions it states.

## Note of 2026-10-27: grounded in the proved half

The status review of this date ([ADR-057](../decisions.d/ADR-057.md)) moved this claim's ground from
[THEORY-174](../theory.d/THEORY-174.md) to [THEORY-720](../theory.d/THEORY-720.md). The claim uses the classical simulations and their
monotonicity, that they never create contextuality, which is proved in
refereed venues and Active as [THEORY-720](../theory.d/THEORY-720.md). It does not use [THEORY-174](../theory.d/THEORY-174.md)'s
characterization, that a map is such a simulation exactly when a
non-contextual model of the hom scenario induces it. That half waits on an
independent proof of the corrected Theorem 44 and stays Proposed.

Correction of 2026-11-11: [THEORY-174](../theory.d/THEORY-174.md) is Active since the fifteenth status
review (2026-10-29), on a checked re-derivation of the corrected Theorem 44
(its note of 2026-10-29). This claim's grounds are unchanged, and
[THEORY-174](../theory.d/THEORY-174.md) is not among them.

## Note of 2026-10-29: promoted

The eleventh status review ([ADR-057](../decisions.d/ADR-057.md)) promoted this claim on the owner's
assent. Its premises [CLAIM-121](CLAIM-121.md) and [CLAIM-070](CLAIM-070.md) are Active, and so are its
grounds. Its three objections are written in: [CLAIM-237](CLAIM-237.md) and [CLAIM-245](CLAIM-245.md) by
version 2's restatement, and [CLAIM-207](CLAIM-207.md) by version 3's scope sentence, which
says the answered half is about kernels between empirical models and not
yet about translation. What the claim holds is that the literature read
here leaves its two parts open, and nothing in the record settles either.

## Note of 2026-11-11: how much signalling, as version 2 says

The note of 2026-10-10, "displaced without argument", says the record
found signalling "typical of language data ([NOTE-654](../notes.d/NOTE-654.md))". That is version
1's reading, which version 2 withdrew the same day: the counts suggest
that signalling is common in those corpus data, and they are weak evidence
([CLAIM-235](CLAIM-235.md)). The case that an extension to signalling data is not optional
rests on the reading of [LIT-264](../literature.d/LIT-264.md) and on [CLAIM-127](CLAIM-127.md)'s routes, as "How much
signalling language data carry" says.

## Note of 2026-11-22: the counts still cannot be tested

"How much signalling language data carry" quotes [LIT-851](../literature.d/LIT-851.md)'s counts and
calls them weak evidence after [CLAIM-235](CLAIM-235.md). [LEAD-072](../leads.d/LEAD-072.md) built a valid
interval and test for signalling ([CLAIM-937](CLAIM-937.md)), but [LIT-851](../literature.d/LIT-851.md) prints no
occurrence counts, so its 69 of 90 cannot be restated as systems that
signal beyond sampling error. On the three binary systems [LIT-842](../literature.d/LIT-842.md) prints
as fractions, with the least counts the fractions allow, one signals by
the guaranteed interval, a second by the exact test alone, and the third
by neither ([CASE-359](../cases.d/CASE-359.md)). The section's reading, that signalling is
common in these corpus data on weak evidence, stands as written.
