---
number: 605
status: Active
formerly:
- CLAIM-tmp6t2vz
title: 'Capacity support has a withdrawal deadline'
statement: >-
  Where capacity is learned by doing, decays with disuse and needs capacity
  already present to grow, support that does the work has a deadline after
  which withdrawal no longer restores capacity, and a slow taper of such
  support is worse than an abrupt cut because it holds practice down long
  enough to cross the threshold; support that covers only what the party
  cannot yet do needs no taper but cannot lift a party already below the
  threshold
version: 5
history:
- version: 2
  date: '2026-11-06'
  note: >-
    Promoted at the status review's ruling (the owner delegated
    these rulings), under ADR-057, with CLAIM-602 and CLAIM-604, on
    which it rests. The readings it reconciles or illustrates move
    from grounds to corroborated_by (ADR-058). The title states the
    disuse decay the deadline needs. Old title: 'Where capacity is
    learned by doing and its growth needs capacity already present,
    support that does the work has a deadline after which withdrawal
    no longer restores capacity, and a slow taper of such support is
    worse than an abrupt cut because it holds practice down long
    enough to cross the threshold; support that covers only what the
    party cannot yet do needs no taper but cannot lift a party
    already below the threshold'. The twenty-fifth status review
    re-ran scratch/formal/capability_trap_toy.py and checked by the
    comparison principle that a slower taper never leaves more
    capacity.
- version: 3
  date: '2026-11-10'
  note: >-
    Moves from readiness to transient-support, at the split of
    readiness (ADR-087, 2026-11-10): the entry is in that
    part's account. No other change.
- version: 4
  date: '2026-11-11'
  note: >-
    At the completion of the readiness split (ADR-088,
    2026-11-11): it no longer carries realizability, which no
    relation to a realizability-first entry supplies (ADR-085). No
    other change.
- version: 5
  date: '2026-11-23'
  note: >-
    Joins the work governance-of-possibility (ADR-144) at its
    membership pass of 2026-11-23, under ADR-104's rule: the revised
    manuscript in scratch/manuscripts/governance-of-possibility/ states
    its proposition or uses it as a step, in §12.4, §12.7. No other
    change.
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the model: capacity C with dC/dt = λPC(1 − C) − μC, where
  substitutive support A gives P = min(τC, 1 − A) and capacity-first
  support gives P = min(τC, 1), for which full substitution has no
  duration after which withdrawal fails to restore C; for which a linear
  taper of substitutive support from a given start recovers whenever an
  abrupt cut does; or for which capacity-first support lifts a party from
  below the unstable threshold. Not defeated by organizations whose
  learning does not need capacity already present, which CLAIM-602
  covers, nor by evidence that some tapers work, which the claim allows
  for tapers shorter than the limit.
tags:
- society-and-governance
- complex-systems
- mathematics
date: '2026-11-05'
line:
- transient-support
rests_on:
- CLAIM-602
- CLAIM-604
complements:
- CLAIM-600
bears_on:
- QUESTION-398
summary: >-
  The assistant's, filling gaps the supplied-maintenance filing left, at
  the owner's request of 2026-11-05 to "proceed systematically filling
  all of those identified gaps". [CLAIM-602](CLAIM-602.md) modelled crowding out with no
  threshold, so capacity always regrew from a seed. Its own limits named
  the threshold case, Azam et al.'s trap. Here learning by doing needs
  capacity already present, dC/dt = λPC(1 − C) − μC. With λ = 1, μ = 0.3
  and τ = 1.5, a party alone keeps C = 0.7, and C below 0.276 decays to
  nothing. The model gives three results. Support that does all the work
  has a deadline: after ln(0.7/0.276)/0.3 = 3.10 time units capacity has
  crossed the threshold, and withdrawal no longer restores it. Tapering
  such support is worse the slower it is: from C = 0.45 under support
  doing 95 % of the work, an abrupt cut recovers, a taper over 5 periods
  recovers, and any taper longer than 9.13 periods traps the party.
  Capacity-first support needs no taper, since it withdraws itself, but
  it cannot lift a party already below the threshold. That reconciles
  Azam et al.'s optimal up-front cut, made for substitutive aid, with the
  Kenya exit study's success with gradual exits in which participants
  already did the work. The wording is the assistant's (Claude, in this
  session); adopting it is the owner's call.
works:
- governance-of-possibility
- political-economy-of-alignment
- organizational-origins-of-misalignment
- governance-of-becoming
- from-obstruction-to-reorganization
---
<!-- inactive-ok-file: CLAIM-756 CLAIM-758 — Proposed; cited in this filing of 2026-11-19 -->
<!-- inactive-ok-file: CLAIM-684 — filed from the exchange "Analyze technological civilization trap" (2026-11-13), Proposed; the principle the note of that date checks -->
<!-- inactive-ok-file: CASE-262 — filed from the exchange "Analyze technological civilization trap" (2026-11-13), Proposed -->
<!-- inactive-ok-file: CASE-225 — filed from the same exchange, Proposed -->
<!-- inactive-ok-file: CASE-364 CLAIM-950 CLAIM-721 — new or Proposed; the restriction variant, its finding and the claim it reaches, note of 2026-11-22 -->

# CLAIM-605: Capacity support has a withdrawal deadline

## The model

Demand is 1 unit of work, and the party's output is τC for capacity C
between 0 and 1. Capacity grows with the work the party does, P, at a
rate that also needs capacity already present, and decays with disuse:

  dC/dt = λPC(1 − C) − μC.

- **Substitutive support** A does the work first: P = min(τC, 1 − A).
- **Capacity-first support** covers only what the party cannot do:
  P = min(τC, 1).

With λ = 1, μ = 0.3 and τ = 1.5 (scratch/formal/capability_trap_toy.py
reproduces and asserts every number), a party with no support has three
steady states:
- C = 0, which is stable;
- an unstable threshold at C = 0.276, where λτC(1 − C) = μ;
- a kept state at C = 0.7.

The extra factor C in the learning term is what [CLAIM-602](CLAIM-602.md) left out. It
makes capacity something that is needed to build capacity.

## The claim

1. **Full substitution has a deadline.** Under support that does all the
   work, capacity decays as e^(−μt) from 0.7. It crosses the threshold
   after ln(0.7/0.276)/0.3 = 3.10 time units. Withdrawn after 2 or 3
   units, the party recovers to 0.7. Withdrawn after 3.5 or 5, it decays
   to nothing. This is the capability trap that [CLAIM-602](CLAIM-602.md) named as a
   limit and did not model.
2. **A slow taper of substitutive support is worse than an abrupt cut.**
   From C = 0.45, under support that does 95 % of the work:
   - an abrupt cut recovers, with a service shortfall of 0.97 over 60
     periods;
   - a linear taper over 5 periods recovers, with a larger shortfall of
     2.61;
   - any taper longer than 9.13 periods traps the party.

   The taper keeps doing the work while capacity is still low, so it
   holds practice down until capacity crosses the threshold. A gentler
   withdrawal is the riskier one.
3. **Capacity-first support needs no taper, and cannot ignite.** From
   C = 0.45, capacity-first support lets capacity grow to 0.7. The
   support it supplies, 1 − τC, falls to zero by itself. From C = 0.20,
   below the threshold, the same support lets capacity decay to nothing.
   Covering the shortfall keeps service whole. It does not supply the
   capacity that growth needs. Lifting a party past the threshold takes
   support of another kind, one that adds capacity directly, as Balboni
   et al.'s asset transfer did ([THEORY-1465](../theory.d/THEORY-1465.md)).

## What it reconciles

- **Azam, Devarajan and O'Connell** ([THEORY-1483](../theory.d/THEORY-1483.md)) find the optimal exit
  from aid that fills a fiscal gap is to reduce aid "up front". Their aid
  substitutes, displacing revenue at the margin. On this model an abrupt
  cut is then the safer exit.
- **The Kenya exit study** ([THEORY-1492](../theory.d/THEORY-1492.md)) finds that gradual exit with
  participants operating independently before closure made it more likely
  that activities continued. There the participants already did the work,
  which is the capacity-first case, where a gradual withdrawal is what the
  support does anyway.

The two findings disagree only if the support is the same. On this model
the kind of support decides the exit: cut substitutive support abruptly,
and let capacity-first support withdraw itself.

## What it does not say

- **That abrupt cuts are costless.** The abrupt cut's service shortfall is
  real, and in the model it is borne by the party. A taper shorter than
  the limit trades a smaller trap risk for a larger shortfall. The claim
  is about the risk of the trap, not about welfare.
- **That the numbers carry over.** The threshold, the deadline and the
  longest safe taper all depend on invented parameters. The model shows
  the direction: slower tapers of substitutive support are riskier.
- **That substitutive support should never be tapered.** A taper shorter
  than the limit recovered. The point is that the limit exists, and that
  lengthening a taper "to be safe" can cross it.

## Note of 2026-11-07: A12's capability trap, from "Individuation, Possibility, and Disposition"

A12 §7 of the exchange (2026-11-06 to 07) writes this claim's model without the cap on practice, ċ = λ(1 − s)τc²(1 − c) − μc, and says it is "the kind of effect Nucleation already models" here. The reader reran it with λ = 1, τ = 1.5, μ = 0.3: threshold 0.2764 (unstable) and kept state 0.7236 (stable), against this claim's 0.276 and 0.7. The kept state differs because this claim caps practice at demand. The deadline is 3.21 from 0.7236 and 3.10 from 0.7, matching this claim. A12 proposes to measure "**how much of the system's own generative work is displaced by external forcing**, rather than treating forcing amplitude as equivalent to substitution", which is [CLAIM-602](CLAIM-602.md)'s point that the order of use, not the amount of supply, decides dependence. [CASE-225](../cases.d/CASE-225.md), filed from the same exchange, separates suppression from this claim's disuse decay. Supports; no status change.

## Note of 2026-11-13: the exchange "Analyze technological civilization trap"

A17 §V of the exchange "Analyze technological civilization trap"
(https://chatgpt.com/share/6af6b47c-8b0c-83ea-ae04-3e3eb2649597) applied this claim to AI assistance, one design that "performs the
difficult reasoning and supplies the answer" and one that "helps the
person reason through the problem", and kept the claim's limits: "The
model is illustrative, not empirical evidence that a particular
technology produces such decline." Two entries were filed from it:
[CLAIM-675](CLAIM-675.md), which derives from this model that two supports with the
same present capabilities can leave different capabilities later, and
[CASE-262](../cases.d/CASE-262.md), a proposed study of whether the trap holds for a human
skill. No change.

## Note of 2026-11-13: what this model says about a reversibility principle read as "go gradually" (the assistant's)

One of the filer's own ideas from the exchange "Analyze technological
civilization trap" (https://chatgpt.com/share/6af6b47c-8b0c-83ea-ae04-3e3eb2649597), accepted by the owner on 2026-11-13, was that this
claim's second result cuts against reading [CLAIM-684](CLAIM-684.md)'s reversibility
principle, that the burden of justification rises with the size and
irreversibility of a narrowing, as "go gradually". It was checked in this
claim's model, with its parameters, by
scratch/formal/capability_trap_reversibility.py, which asserts every number
below (run with `python3 -I`).

- **On exit, the tension holds, and the principle survives it.** A slow
  taper of substitutive support is the irreversible path (result 2 above).
  But the principle prices irreversibility, not speed: on its own terms it
  favours the abrupt cut, whose cost is a recoverable service shortfall.
  What fails is the gloss "go gradually", not the principle.
- **On entry, gradualism helps.** Support phased in linearly from none to
  full stays reversible by an abrupt cut at the end of the ramp for any
  ramp up to 8.52 time units, against 3.10 for full support from the start.
  In this model gradual is right on adoption and wrong on exit.
- **Reversibility runs down while a pilot runs.** A pilot of full
  substitution is reversible by an abrupt cut until 3.10. The longest exit
  taper that still recovers shrinks as the pilot runs: 13.92 after no
  pilot, 9.67 after 1 unit, 5.17 after 2, 2.84 after 2.5, 0.46 after 3. A
  pilot evaluated after its deadline has evaluated a choice that is no
  longer reversible, and a long pilot wound down gently can trap a party
  that an abrupt end would not.
- **Size can set irreversibility, not only add to it.** Substitution at a
  constant share a below a* = 1 − μ/(1 − C_LOW) = 0.585 has no deadline:
  capacity settles lower and recovers on withdrawal however long it ran.
  Above a*, there is a deadline, as for full substitution, and support
  kept long enough is irreversible.

The numbers are demonstrated in the model; the parameters are invented,
and the bearing on [CLAIM-684](CLAIM-684.md) holds only for support of a capacity
learned by doing that decays with disuse. Nothing here changes this
claim, which already states the taper result; the other three are new. The
note is the assistant's (Claude, in this session); adopting it is the
owner's call.

## Note of 2026-11-19: the exchange "Topological protection explained"

A41 §8 cited this claim rightly for the converse of recursive capability formation: a competence learned by practice can decay below the threshold for its own recovery, so "the same recursive structure can produce either capability accumulation or a capability trap". A43 §5.3 says the same. That recursion is this claim for one capacity. [CLAIM-756](CLAIM-756.md), filed from the same exchange, gives the two-capacity case, where acquiring one capacity lowers the cost of acquiring another.

A48 §8's "learning oneself into a trap" is an internal case of this model. The learner's own efficient procedure, not outside support, does the work its exploratory competence would have done, "a highly efficient learned procedure that gradually replaces the exploratory competence through which the procedure was originally developed". The model applies if exploratory competence is learned by doing and decays with disuse, which A does not show. The owner's U22 read it as a generalization of overfitting that captures "over cooking" a learning process; that is filed as [CLAIM-758](CLAIM-758.md).

No status change.

## Note of 2026-11-22: the restriction variant of this model ([LEAD-104](../leads.d/LEAD-104.md))

Carrying out [LEAD-104](../leads.d/LEAD-104.md), [CASE-364](../cases.d/CASE-364.md) rebuilds this model with the
outside support replaced by a restriction that removes the doing, and with
exit made a threshold on capacity: reinstatement when C ≥ C_r. It reaches
[CLAIM-721](CLAIM-721.md)'s restriction-induced capability trap, and recovers two of this
claim's own results by that route: a deadline (a restriction held past
t_dead = ln(C₀/C_LOW)/μ can no longer be undone by release, the twin of
result 1's substitution deadline) and the ignition distinction (a practice
route that restores exercise cannot lift a party below threshold, a
training route that adds capacity directly can, which is result 3's
capacity-first/transfer contrast reached by restriction). The finding is
[CLAIM-950](CLAIM-950.md). No status change.

## Note of 2026-12-06: the exchange "Contemporary Advertising Ecosystem", A30 §§III.2 and V, and A32 §12

A30 §III.2 of the exchange (ChatGPT, 2026-12-06), answering the owner's U21 on whether
incremental reform is possible, cites this claim for its threshold: "CLAIM-605 identifies
conditions under which substitutive support can cause capability decay beyond a recovery
threshold", with the newsroom whose "source relationships, experienced investigators, archives
and institutional knowledge have disappeared", so that "simply restoring funding may not
immediately restore investigative capacity". That use is faithful. A32 §12, on defunded research,
draws the same asymmetry: "A research program can be terminated administratively in a matter of
days. Reconstructing its expertise, infrastructure and relationships can take years", so "a
future electoral reversal or restoration of funding cannot necessarily reverse the developmental
consequences of an intervention." Supports, on the threshold.

A30 leaves out this claim's second result. Its §V puts "Develop sustainable alternatives without
abruptly withdrawing the capabilities people currently rely upon" under gradual construction,
and its §IV lists "Withdrawal of existing support" as a risk of rapid change. This claim shows
that the kind of support decides the exit: a slow taper of substitutive support "holds practice
down" and can cross the threshold an abrupt cut would not, while capacity-first support
withdraws itself. So, where a relied-on arrangement does the work through which a capability is
kept, gradual withdrawal is not the cautious default, and the cautious course is to restore
practice, which can mean a faster cut. The filer judged this an application of the claim's own
reconciliation (its section "What it reconciles") to reform, not a new thesis, and filed no
separate claim; it is recorded as a qualification in [CLAIM-tmpgnq7h](CLAIM-tmpgnq7h.md) and [CLAIM-tmp7y4mv](CLAIM-tmp7y4mv.md). [LEAD-tmp1wp8k](../leads.d/LEAD-tmp1wp8k.md)
would compare forms of assistance as this claim separates them. No change proposed. This note is
the assistant's (Claude, in this session), relaying A's text.

A23 §IX (exchange l.7659-7661), at the owner's U18 on advertising in LLM
products, cites this claim with [CLAIM-673](CLAIM-673.md): they "suggest why long-term
capability development must become an explicit object of evaluation."
"An assistant can perform extraordinarily well while its user becomes
less capable of evaluating, replacing or governing it." The citation
carries less than A gives it. This claim models a withdrawal deadline
and the shape of an exit; it says nothing about evaluation. Read
generously, it supplies a reason: under substitutive support, capacity
decays while the support keeps the work done, and past the deadline
withdrawal no longer restores it, so performance measured during support
can hide a loss that becomes irreversible. That is a reason to measure
capacity and not only performance; the step to "an explicit object of
evaluation" is A's. A23 §XVII's fourth test is the measurement it would
need: "Compare what users can independently understand, maintain and
verify after different forms of assistance are withdrawn." A stretches
the claim; no change proposed. This addition is the assistant's (Claude,
in this session), relaying A's text.
