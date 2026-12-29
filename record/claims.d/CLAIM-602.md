---
number: 602
status: Active
formerly:
- CLAIM-tmpoh07b
title: 'Supplied work erodes learned capacity'
short_label: "Supplied work cuts skill"
statement: >-
  Where an organization's capacity is learned by doing the work it serves,
  and decays with disuse, outside supply that does the work first lowers the
  capacity kept, and the longer it does all of it the longer recovery takes
  once it stops, while supply that covers only what the organization cannot
  yet do leaves its learning untouched, so what decides dependence is the
  order in which supply and capacity are used, not the amount of supply
version: 6
history:
- version: 4
  date: '2026-11-11'
  note: >-
    At the completion of the readiness split (ADR-088,
    2026-11-11): it no longer carries realizability, which no
    relation to a realizability-first entry supplies (ADR-085). No
    other change.
- version: 6
  date: '2026-11-26'
  note: note
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the model: capacity C with dC/dt = λP(1 − C) − μC, where P
  is the work the organization does, that does not settle at
  λ(1 − A)/(λ(1 − A) + μ) when outside supply A < 1 does the work first
  and the organization's output at that capacity covers its share,
  τC* ≥ 1 − A;
  whose time to meet demand after full substitution stops does not grow
  with the substitution's length at rate μ/(λτ − μ); or that is lowered
  by supply which covers only 1 − τC. Not defeated by organizations whose
  capacity is not learned by doing, which the claim does not cover, nor by
  evidence that aid harms capacity by other routes, which it leaves open.
tags:
- society-and-governance
- complex-systems
- mathematics
date: '2026-11-05'
line:
- transient-support
- readiness
complements:
- CLAIM-604
bears_on:
- QUESTION-398
- QUESTION-386
summary: >-
  The assistant's, at the owner's request of 2026-11-05 to look to aid and
  development for theory on how aid-dependent organizations become
  self-sufficient. [CLAIM-597](CLAIM-597.md) holds an outside supply that repairs the
  organization and leaves its own capacity alone. The readings say aid
  does not leave it alone: it does the work the capacity is learned from.
  Moss, Pettersson and van de Walle cite Kaldor, that a state leaves aid
  dependency as it "learns how to tax". Azam, Devarajan and O'Connell's
  1999 model already has taxing experience built by revenue collected
  and decaying with time, and capacity kept lower the more aid finances. Moore says raising
  revenue keeps a state's machinery alive at the grassroots. Ostrom et al.
  find recipients losing skill and rebuilding plants they did not
  maintain, and Andrews, Pritchett and Woolcock find capability stagnating
  under aid. In a model where capacity grows with the work done and decays
  with disuse ([CLAIM-558](CLAIM-558.md)), aid that does a share A of the work first holds
  capacity at λ(1 − A)/(λ(1 − A) + μ): with λ = 1, μ = 0.3, 0.769 without
  aid, 0.625 at A = 0.5, 0.25 at 0.9 and none at full substitution. After
  full substitution for 10, 20 and 40 time units, meeting demand takes
  3.8, 6.4 and 11.4 units once aid stops, because the work an organization
  can do is capped by its capacity, so it regrows from a seed. Aid used
  after capacity, covering only what it cannot yet do, keeps service whole
  and leaves capacity to grow as if there were no aid. The first point is
  Azam et al.'s; the second and third are not in their paper. The wording is the assistant's (Claude, in this
  session); adopting it is the owner's call.
works:
- governance-of-possibility
- governance-of-becoming
- from-obstruction-to-reorganization
- organizational-origins-of-misalignment
---
<!-- pattern-ok-file: retired-citations THEORY-2630, THEORY-2580 — Proposed; the readings filed by the lead's run of 2026-12-08, cited in its dated note -->

# CLAIM-602: Supplied work erodes learned capacity

## The model

A demand of 1 unit of work per unit time is met by outside supply and by
the organization, whose output is τC for capacity C between 0 and 1.
Capacity grows with the work the organization does, P, and decays with
disuse:

  dC/dt = λP(1 − C) − μC.

The disuse term is an assumption, stated in the claim's condition;
[CLAIM-558](CLAIM-558.md) holds it for individual procedural skill. Two
rules for using the supply A are compared.

- **Substitution: supply first.** The supply does min(A, 1) and the
  organization does the rest, P = min(τC, 1 − A).
- **Capacity-first.** The organization does what it can, P = min(τC, 1),
  and the supply covers 1 − τC while that is positive. Azam et al. call
  aid that fills the gap between spending and the revenue a state chose
  "gap-filling"; in their model it displaces revenue at the margin, which
  is substitution here, so the name is not used for this rule.

With λ = 1, μ = 0.3 and τ = 1.5 (scratch/formal/supplied_maintenance_toys.py
reproduces and asserts every number), the organization alone keeps
C = 0.769, an output of 1.15, more than demand.

## The claim

1. **Substitution lowers kept capacity in proportion to its share.** At a
   steady share A < 1, C* = λ(1 − A)/(λ(1 − A) + μ), while the organization's output covers its
   share, τC* ≥ 1 − A, as it does at these parameters: 0.625 at A = 0.5 and
   0.25 at A = 0.9. Service is whole throughout, so nothing looks wrong
   while the supply continues. This is not new. In Azam et al.'s model kept
   experience is the revenue collected over its decay rate, which falls
   with aid; the form here only saturates it.
2. **Full substitution makes dependence deepen with time.** At A = 1 the
   organization does no work, and capacity decays as e^(−μt), to 0.038
   after 10 units. Once the supply stops, demand is met again only after
   3.84, 6.38 and 11.38 units for substitution lasting 10, 20 and 40. Each
   further unit of substitution adds μ/(λτ − μ) = 0.25 units of recovery,
   because capacity regrows from a smaller seed at the rate λτ − μ. That
   depends on the work being capped by capacity, P ≤ τC, which Azam et
   al.'s model does not assume, and they do not analyse exit. The
   shortfall in service after exit grows from 2.1 to 4.6 to 9.6
   unit-times. After partial substitution at A = 0.9 for 50 units it is
   0.58, and at A = 0.5 it is 0.009.
3. **Capacity-first leaves learning untouched.** From a capacity of 0.05,
   capacity under the capacity-first rule regrows as if there were no supply, meeting
   demand within 5 units and reaching 0.769. Service is whole throughout,
   and the supply falls to zero by itself. Equal service can be bought
   with either rule. What differs is whether the organization does the
   work it learns from.

## What the readings add, and where the model stops

- **The assumption is the readings'.** That a state's capacity is learned
  by doing the work is the route out of dependency that Moss, Pettersson
  and van de Walle ([NOTE-1661](../notes.d/NOTE-1661.md)) take from Kaldor (the state "learns how to tax") and
  from Azam et al.'s learning by doing ([NOTE-1682](../notes.d/NOTE-1682.md)), and it is Moore's
  revenue machinery kept alive by use ([NOTE-1663](../notes.d/NOTE-1663.md)). Ostrom et al.'s
  recipients lose skill under repeated help ([NOTE-1647](../notes.d/NOTE-1647.md)), and Andrews,
  Pritchett and Woolcock's capability stagnates under aid that pays for
  form ([NOTE-1664](../notes.d/NOTE-1664.md)).
- **Matched in practice, in one study.** In the Kenya summary of the FANTA
  exit study ([NOTE-1650](../notes.d/NOTE-1650.md)), "gradual exit, with the opportunity for
  project participants to operate independently prior to project closure,
  made it more likely that activities would be continued", and activities
  supplied by the project until the end declined. Operating independently
  before closure is the capacity-first rule's doing of the work while
  support remains. The summary is eight pages without a comparison group.
- **A second mechanism the model leaves out.** In Ostrom et al.'s
  Samaritan's dilemma the recipient chooses low effort because help is
  assured. That is an incentive, not a learning rate, and it would lower
  P under either rule. Capacity-first removes the learning loss, not the
  incentive problem. Ostrom et al.'s remedy, that beneficiaries put in
  some of their own assets and share the decision to continue, addresses
  the incentive.
- **Load beyond capacity.** Pritchett, Woolcock and Andrews warn against
  "premature load bearing" ([NOTE-1678](../notes.d/NOTE-1678.md)), demands on a fledgling system
  that break it.
  The model has no overload failure, and capacity-first asks for the work up
  to capacity, not beyond it. A model in which overload damages capacity
  would make the order of use matter even more.
- **To [CLAIM-597](CLAIM-597.md).** There the supply repairs the structure and leaves its
  own capacity alone. Here the supply is not neutral: used first, it takes
  the work the capacity is kept by. Under full substitution [CLAIM-597](CLAIM-597.md)'s
  dependence is the best case.
- **To [QUESTION-398](../questions.d/QUESTION-398.md).** The organization becomes independent of the
  supply exactly when its output covers demand. Under capacity-first the
  supply withdraws itself as capacity grows, so A's withdrawal measure D
  falls to zero as the supply does. Under substitution D grows with the
  supply's duration.
- **To [QUESTION-386](../questions.d/QUESTION-386.md).** Funding that rewards disbursing, or that pays for
  the work rather than for the organization doing it, selects
  substitution. Ostrom et al. find both pressures inside the donor.

## What the ecological readings add

- **A faster route than disuse.** In hatchery steelhead, captive rearing selects for success in captivity. Fitness in the wild falls within one generation, and the loss compounds over generations ([NOTE-1652](../notes.d/NOTE-1652.md), [NOTE-1668](../notes.d/NOTE-1668.md)). The pattern is this claim's: support that does the work lowers the capacity kept, and more so the longer it runs. The mechanism is selection, not unlearning, and recovery after withdrawal is not measured.
- **A confound to keep apart.** Morris et al. ([NOTE-1657](../notes.d/NOTE-1657.md)) find longer release programmes with fewer failures. That is continued supply, not substitution, and it does not test this claim.

## What the counterpoint readings add

- **Cash is this claim's benign case.** Cash supplements the recipients' work rather than doing it, and work did not fall ([NOTE-1685](../notes.d/NOTE-1685.md), [NOTE-1684](../notes.d/NOTE-1684.md)). The claim gives no reason to expect crowding out from it.
- **The amount matters in another way.** Under capacity-first support, the amount does not cause dependence. But Balboni et al.'s threshold ([NOTE-1654](../notes.d/NOTE-1654.md)) shows that the amount decides whether the capacity-building process starts at all. Support too small decays without any dependence. "Not the amount of supply" holds only for dependence.

## What it does not say

- **That aid harms capacity by this route in practice.** The readings
  report the mechanism and its contested evidence, including reverse
  causation and confounding by low income. The claim is about the model.
- **That capacity-first is always available.** It needs the supply to
  observe what the organization can do and to stop when it can. Ostrom et
  al. report that a threat to withdraw is not credible when a donor will
  not write off what it has spent.
- **That a threshold is absent.** Here capacity regrows from any non-zero
  seed. Azam et al. have a real trap: with long enough memory there are two
  steady states, a high-aid one that is locally stable and a low-aid one
  on a saddle, and a threshold on initial institutions decides which a
  myopic planner reaches. Their recipient is better off in the high-aid
  state, so graduating is the donor's gain, and their optimal exit is to
  reduce aid "up front". None of that is in this model. If capacity grows only once enough of it exists, as a flame's
  upkeep does ([CLAIM-604](CLAIM-604.md)), full substitution long enough leaves a
  capacity that does not regrow when the supply stops, the shape of a
  capability trap.

## Note of 2026-11-05: the threshold case, modelled

The assistant's, filling gaps the supplied-maintenance filing left. This claim's "That a threshold is absent" named the case it did not model: capacity that grows only once enough of it exists, the shape of Azam et al.'s trap. [CLAIM-605](CLAIM-605.md) models it, with learning by doing that needs capacity already present. Full substitution then has a deadline (3.10 time units in the example) after which withdrawal no longer restores capacity. A slow taper of substitutive support is worse than an abrupt cut. Capacity-first support needs no taper but cannot lift a party below the threshold. No status changes.

## Note of 2026-11-05: the readings in medicine, on suppression, disuse and weaning

Read to fill a gap the supplied-maintenance filing left; the works were chosen by the assistant. The links from physiology to organizations are analogies.

- **Supply that does a gland's work suppresses the gland.** Adrenal suppression after corticosteroids affects 48.7 % of oral users in Broersen et al.'s meta-analysis ([NOTE-1703](../notes.d/NOTE-1703.md)). It rises with dose and with duration: 1.4 % for courses under a month, 27.4 % over a year. The cross-study gradient is confounded.
- **The cure is capacity-first.** The 2024 guideline ([NOTE-1705](../notes.d/NOTE-1705.md)) asks that replacement give "a sufficient stimulus for recovery (meaning avoiding any over-replacement)": cover the shortfall, not the work.
- **Full support atrophies the muscle it replaces.** Under full mechanical ventilation the diaphragm atrophies within 18–69 hours, while a control muscle in the same patients does not (Jaber et al., [NOTE-1702](../notes.d/NOTE-1702.md)). Keeping the patient's own breathing efforts lessens the loss, on animal evidence. Goligher et al. ([NOTE-1704](../notes.d/NOTE-1704.md)) frame a band, not a floor: too little effort atrophies the diaphragm and too much may injure it.
- **A partial contradiction.** Full support is prescribed as rest for a fatigued muscle (Alía and Esteban, [NOTE-1701](../notes.d/NOTE-1701.md)). Whether supply erodes capacity may depend on whether the capacity is fatigued or merely unused.

No status changes.

## Note of 2026-11-05: Knack, "Aid Dependence and the Quality of Governance", read

Partial support. In Knack's estimates ([NOTE-1707](../notes.d/NOTE-1707.md)), technical assistance carries coefficients several times those of aid overall, and when entered with the rest of aid only it is significant. Technical assistance is the aid in which donors do the work. That fits supply that does the work lowering the capacity kept. The order in which supply and capacity are used is not observed, the two aid measures correlate at .87, and the evidence is cross-country. No status changes.

## Note of 2026-11-05: the readings on assistance and skill

Read to fill a gap the supplied-maintenance filing left; the works were chosen by the assistant.

- **Supported from tutoring, with three qualifications.** Koedinger and Aleven's cognitive tutors ([NOTE-1708](../notes.d/NOTE-1708.md)) withhold information at first and add it only as needed, on the stated ground that learning-by-doing rules are strengthened through use. That is this claim's capacity-first rule.
  - Help the learner controls turns into substitution: learners jump to the bottom-out hint that gives the answer.
  - Withholding has its own cost, floundering. In tutored practice, too little help is the more common error.
  - Supplied work can teach when learners explain it to themselves. Faded worked examples beat the standard tutor.
- **Supported in spirit, at industry level.** In Griffith, Redding and Van Reenen ([NOTE-1709](../notes.d/NOTE-1709.md)), industries absorb frontier technology in proportion to their own R&D. This stands in for Cohen and Levinthal's absorptive capacity ([LIT-2228](../literature.d/LIT-2228.md), Unavailable).
- **An instance in automation.** Macnamara et al. ([NOTE-1710](../notes.d/NOTE-1710.md)) report that cognitive skills decline more than procedural ones when automation does a subtask. The loss is selective by subtask.

No status changes.

## Note of 2026-11-06: Cohen and Levinthal, "Absorptive Capacity", read

Cohen and Levinthal (1990), now read ([NOTE-1712](../notes.d/NOTE-1712.md)), support the claim's mechanism directly, at the firm level the earlier stand-in could not reach. The capacity to use outside knowledge is "largely a function of the firm's level of prior related knowledge" (p. 128) and is built mostly as a byproduct of the firm's own R&D. Its critical part "is often firm-specific and therefore cannot be bought and quickly integrated", and complementary knowledge "is acquired only through experience within the firm" (p. 135). "a firm is unable to assimilate externally available knowledge passively" (p. 141). They add two reasons why recovery after substitution is slow or never tried. Rebuilding from a low base costs more, and expectations go unrevised (p. 136). Two things are left open. The evidence is argument plus one indirect cross-section (1,719 business units, 1975–1977). No firm whose R&D was replaced by outside supply is followed, and nothing is measured on how long substitution must last or how long recovery takes. No status changes.

## Note of 2026-11-12: Bisiani, Gulyas, Moore and Heravi, read

From the reading in [NOTE-1745](../notes.d/NOTE-1745.md) ([LIT-2346](../literature.d/LIT-2346.md)), the reader's assessment as
checked by the filer: and **[CLAIM-605](CLAIM-605.md)** (capacity learned by doing and
decaying with disuse; outside supply that does the work first lowers the
capacity kept): centrally supplied duplicated content filling a shrinking
edition while local origination halves is a field instance of the pattern;
the paper does not measure capacity, only output.

## Note of 2026-11-26: the exchange "Alignment consequences brainstorm" (ChatGPT, U2–A4)

<!-- pattern-ok-file: retired-citations CLAIM-1377, CLAIM-1364, ARG-263 — filed from the exchange of 2026-11-26, Open or Proposed -->

A2 §7 carried this claim to AI assistance: an assistant could be
"perfectly helpful by conventional measures while systematically
weakening the humans to whom it is supposedly aligned", and proposed as a
target "assistance that preserves the principal's capacity to remain a
principal". A2's description of the claim is accurate: substitution erodes
retained capacity, and support that "covers only its shortfall behaves
differently" is the capacity-first result.

The owner objected at U2 ([QUESTION-551](../questions.d/QUESTION-551.md)): "are we committing a
luddite fallacy here?" A4 §8 wrote this claim's equation correctly and
said a one-capacity model "cannot describe the trade-off" between an
eroded skill and those built with freed effort ([CLAIM-1456](CLAIM-1456.md)). That
marks the model's scope; it does not object to this claim, which says
nothing of net empowerment. The extension A4 proposes was carried out in
this model's dynamics ([CLAIM-1377](CLAIM-1377.md)): reinvestment leaves the substituted
capacity, and the 6.38 units of recovery after 20 units of full
substitution, unchanged, and under a finite budget the new capacity is
lost when the supply stops ([ARG-263](../arguments.d/ARG-263.md)). Whether the dependency matters
is [CLAIM-1364](CLAIM-1364.md)'s.

A bearing of scope and a corroboration of the model's numbers, recomputed;
the claim is unchanged.

## Note of 2026-12-08: Slaby (2016), read

From [NOTE-2454](../notes.d/NOTE-2454.md) ([LIT-3756](../literature.d/LIT-3756.md)). **Background, at most a contrast.**
Slaby's harm runs through habituated affect, not through capacity lost to
substituted work. His nearest passage, that devices give access that
"quickly exceeds what an individual employee can reliably process" (The
socially invaded mind II), is overload, not erosion. No relation.

## Note of 2026-12-08: Gallagher and Petracca (2022), read

From [NOTE-2462](../notes.d/NOTE-2462.md) ([LIT-3745](../literature.d/LIT-3745.md)), filed as [THEORY-2565](../theory.d/THEORY-2565.md). **A parallel,
qualitative and weaker.** The paper suspects that "a consistent practice of
automatic endorsement may cause the atrophy of cognitive capacities rather
than the extension of those capacities" (p. 17): the same direction as this
claim's erosion, stated as a suspicion ("It is easy to suspect"), without a
model, a disuse premise or the order-of-use result. It adds that
"relational capacities would become atrophic as well" (p. 17). No relation:
the passage is not evidence for the model.


## Note of 2026-12-08: the oscillation-quenching and adaptive-oscillator primaries, read

Two works from the suppression material were read in the transient-support
lead's run ([LEAD-025](../leads.d/LEAD-025.md)), and both land at the claim's boundary rather than
inside it.

- **Koseska, Volkov and Kurths (2013)** ([LIT-2234](../literature.d/LIT-2234.md), read in part;
  [THEORY-2630](../theory.d/THEORY-2630.md)): coupling quenches oscillation with no slow capacity
  variable, so the quenching is suppression, which the claim's "decays with
  disuse" leaves outside its scope. The capacity returns when the coupling
  drops below the bifurcation.
- **Righetti, Buchli and Ijspeert (2006)** ([LIT-2237](../literature.d/LIT-2237.md), read;
  [THEORY-2580](../theory.d/THEORY-2580.md)): an adaptive oscillator's learned frequency has no
  restoring or decay term, the mu = 0 boundary of the claim's model, where
  disuse costs nothing. Neither tests the claim.

No status changes.

## Note of 2026-12-14: the exchange "Wars of the Roses", A20 §5

A's (ChatGPT), at A20 §5 of the exchange "Wars of the Roses" (2026-12-14),
on the owner's U14 (family business theory), after Lansberg's "The
Succession Conspiracy" (1988, registered in this filing as [LIT-4215](../literature.d/LIT-4215.md), unread). A: "The
founder's involvement may initially enable capacities that the
organization would otherwise lack. But continuing to supply those
capacities can inhibit the development of alternative processes capable of
realizing them." Its table sets founder-supplied work against
organizationally reproduced capacity ("Founder resolves disputes" against
"Institutionally maintained conflict resolution", and four more), and: "It
concerns whether the organization can reproduce the capacities necessary
for its own continuity." This is the claim applied to a founder: supply
that does the work lowers the capacity kept. A cited [CASE-365](../cases.d/CASE-365.md) for it; this
claim, with [CLAIM-605](CLAIM-605.md) and [CLAIM-673](CLAIM-673.md), states the point.

What A adds, from Lansberg as A reports it: "The resistance is not confined
to the founder. Other stakeholders can participate in maintaining an
arrangement centered on the founder, even when its continuation threatens
the firm's future", and "This suggests that founder dependence can be a
distributed organizational achievement." The claim says the order in which
supply and capacity are used decides dependence; A adds that the order can
be held in place by those who would have to exercise the capacity, not
only by the supplier. [CLAIM-673](CLAIM-673.md) is the nearest statement (an arrangement
that does the work erodes the capacity to govern it); neither says that the
dependent party maintains the supply. Left as a note; a claim would need
Lansberg read.
