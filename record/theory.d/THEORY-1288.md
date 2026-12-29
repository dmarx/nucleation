---
number: 1288
status: Active
formerly:
- THEORY-tmp3pqnm
title: 'Mutual manipulability is unsatisfiable'
short_label: "Manipulability fails"
statement: >-
  If a mechanism's behaviour supervenes on its constituents' behaviours and
  constitution is not causal, every cause of that behaviour is also a cause
  of some constituent along another path, so no intervention can change the
  whole without separately changing a part; mutual manipulability by ideal
  interventions is then unsatisfiable, and once interventions are relaxed to
  admit these common causes, every model with constitutive dependence has a
  model without it that implies the same correlations under every
  manipulation, even in ideal experimental conditions
version: 1
tags:
- philosophy-of-science
- causality
- mereology
date: '2026-11-01'
source:
- LIT-1934
- LIT-1939
- LIT-1924
answers:
- QUESTION-598
summary: >-
  Baumgartner & Gebharter (2016), [LIT-1934](../literature.d/LIT-1934.md), pp. 10–13, 18–20, and
  Baumgartner & Casini (2017), [LIT-1939](../literature.d/LIT-1939.md), pp. 6–11; restated by
  Baumgartner, Casini & Krickel (2020) as Systematic Fat-Handedness. Read
  in [NOTE-1493](../notes.d/NOTE-1493.md) and [NOTE-1490](../notes.d/NOTE-1490.md). Active as a conditional: valid on
  supervenience and non-causal constitution, and checked step by step. It
  does not say that constitution cannot be known, only that no finite set
  of manipulations of whole and part shows it; and it is about
  simultaneous whole–part dependence, not about a diachronic cause inside
  a system, which can be intervened on surgically.
---
<!-- pattern-ok-file: retired-citations THEORY-1294 — Open, Proposed or Unfetched; cited as open -->

# THEORY-1288: Mutual manipulability is unsatisfiable

## Source

Baumgartner and Gebharter (2016), [LIT-1934](../literature.d/LIT-1934.md), §§3–5, pp. 10–20 of the
penultimate draft ([NOTE-1493](../notes.d/NOTE-1493.md)); Baumgartner and Casini (2017),
[LIT-1939](../literature.d/LIT-1939.md), §§2–3, pp. 6–11 ([NOTE-1490](../notes.d/NOTE-1490.md)); Baumgartner, Casini and
Krickel (2020), [LIT-1924](../literature.d/LIT-1924.md), §2, p. 6 ([NOTE-1494](../notes.d/NOTE-1494.md)). Romero 2015
([LIT-1933](../literature.d/LIT-1933.md), unread) is cited by all three for the same result.

## What was actually shown

**The premises.** (Sup): every change in a mechanism's macro behaviour Ψ
is necessarily accompanied by a change in some constituent behaviour Φᵢ.
(NC): Ψ and the Φᵢ are not causally related; Baumgartner and Casini derive
this from spatiotemporal overlap, and Baumgartner, Casini and Krickel from
Simultaneity ("Simultaneous changes cannot be causally related").

**Every cause of the whole is a common cause.** Let I change Ψ. By (Sup),
I's change in Ψ comes with a change in some Φⱼ, so on a difference-making
account I causes Φⱼ as well. One variable causing two can do so along one
path or two; (NC) rules out the single path I → Ψ → Φⱼ. So I is a common
cause of Ψ and Φⱼ (B&G pp. 11–12; B&C pp. 7–8; BCK p. 6).

**Mutual manipulability is unsatisfiable.** Craver's MM needs, for each
constituent, a possible ideal intervention on Ψ that changes Φᵢ. An ideal
intervention's paths to Φᵢ must all pass through Ψ (Woodward's IV.iii).
A common cause violates that. So no such intervention exists, and MM
entails that nothing constitutes anything (B&G's INEX, p. 13). Dropping
(NC) instead makes constitution an instantaneous, bidirectional causal
loop (Leuridan's conclusion, granted on p. 14).

**Relaxing interventions leaves the data uninformative.** Woodward's later
definitions let a common cause count as an intervention if its other path
runs through a supervenience base. MM is then satisfiable. But each
mutual manipulation is a common cause, and "For every model featuring
constitution there exists a pure common-cause model that entails the very
same correlations under manipulations" (B&C p. 10; B&G Fig. 5, p. 19).
The confounding is introduced by the manipulation itself, so it survives
an ideal experiment, which in causal discovery would remove it (B&C pp.
10–11).

**What could have failed.** A whole could have had a cause that left
every part unchanged. (Sup) rules that out by definition. Or the single
path through Ψ could have been allowed, which (NC) forbids. Each step is
deductive. I checked them against the definitions as the papers state
them.

**The asymmetry that survives.** The micro level can be changed without
changing the macro level, since several micro states may realize one
macro state. So bottom-up interventions that leave the whole fixed can be
surgical (B&G footnote 8, p. 13; B&C p. 12). What cannot exist is a cause
of the whole that leaves all parts alone.

## What this does not say

- **That constitution cannot be known.** It says first-order intervention
  data cannot show it. B&G and B&C each propose a second-order, abductive
  route ([THEORY-1294](THEORY-1294.md)), and BCK a sufficient condition under further
  principles ([THEORY-1293](THEORY-1293.md)).
- **That interventions inside a mechanism are uninformative.** The result
  concerns a whole and its parts changing together. A diachronic cause
  inside a system, such as a production pathway whose knockout changes a
  maintained quantity only over time, is a cause, and can be intervened
  on surgically. By B&G's own temporal clause (M**) (p. 17), it is not a
  constituent of what it later changes.
- **That the premises are agreed.** Leuridan rejects (NC); Krickel 2018
  ([LIT-1925](../literature.d/LIT-1925.md), unread) proposes reading mutual manipulability causally,
  between a component and temporal parts of the phenomenon. The result
  is conditional on (Sup) and (NC).
- **Anything about where a system's boundary lies.** All three papers take
  parthood as given (B&G p. 6; B&C footnote 1; BCK p. 5).
- **That simultaneity is sharp.** (NC) via Simultaneity draws the line
  between causation and constitution at zero delay. In a dynamical model a
  part's response takes time, and whether it counts as simultaneous
  depends on the time scale of the description ([CLAIM-528](../claims.d/CLAIM-528.md)).

## Connections

- **[CLAIM-522](../claims.d/CLAIM-522.md)** is left standing: its separating interventions act on
  production pathways whose effects on the capacities are delayed, and its
  question is where a producer sits relative to a declared boundary, not
  what constitutes the organization ([ARG-050](../arguments.d/ARG-050.md)).
- **[CLAIM-515](../claims.d/CLAIM-515.md)**'s third question, "which mechanisms realize those
  capabilities, shown by interventions that discriminate implementations",
  is answerable by intervention only where "realize" is read
  diachronically ([CLAIM-528](../claims.d/CLAIM-528.md)).
- **[QUESTION-284](../questions.d/QUESTION-284.md)** asks whether any evidence tells constitution from
  causal modification. For part–whole constitution, no finite set of
  manipulations does; a second-order pattern may.
- **[CLAIM-150](../claims.d/CLAIM-150.md)** says identification underdetermines constitution for
  communicative acts. This is a proved instance of that form for
  mechanisms.
- **[CLAIM-388](../claims.d/CLAIM-388.md), [CLAIM-386](../claims.d/CLAIM-386.md).** Tests of a collective variable's closure use
  micro changes that leave the aggregate fixed, the surgical bottom-up
  interventions the asymmetry above allows.

## Note of 2026-12-08: Baumgartner and Wilutzky (2017), read

Read in full in [NOTE-2463](../notes.d/NOTE-2463.md) ([LIT-3803](../literature.d/LIT-3803.md)), filed as [THEORY-2566](THEORY-2566.md).
**Supports; the same result, by the same first author, applied to
cognition.** "every cause of a cognitive phenomenon necessarily is a
common cause of that phenomenon and at least one of its constituents.
Hence, (ideal) top-down interventions on cognitive mechanisms are
downright impossible (cf. Baumgartner and Gebharter 2015)" (draft p. 10);
with Woodward's 2015 interventions, "To every model featuring
constitutive dependencies there exists an experimentally equivalent pure
common-cause model" (p. 14). It is not independent of this account's
sources, so no relation is written. Its target is Kaplan's criterion
([LIT-3737](../literature.d/LIT-3737.md)), as Baumgartner and Wilutzky reconstruct it; Gillett
et al. 2022 ([LIT-3740](../literature.d/LIT-3740.md), read separately) reply to it. The wording is the reader's (Claude, in this session).

## Note of 2026-12-08: Gillett, Whyte, Hewitson and Kaplan (2022), read

Qualifies its reach; does not contradict it. [LIT-3740](../literature.d/LIT-3740.md) ([NOTE-2452](../notes.d/NOTE-2452.md))
grants the premise, "one cannot intervene to change the phenomenon (the
whole) without necessarily changing at least something about the
components" ("Challenges to mutual manipulability"), and answers by
redefining the top-down experiment as an intervention on the phenomenon's
input that does "not involve a direct intervention into the phenomenon as a
whole" ("Mutual manipulability reformulated"; [THEORY-2564](THEORY-2564.md)). This
result therefore still holds of mutual manipulability as Kaplan stated it, an
intervention that sets Ψ. The paper answers Baumgartner and Gebharter 2016
and Baumgartner and Wilutzky 2017 ([LIT-3803](../literature.d/LIT-3803.md)) only; it does not cite
[LIT-1939](../literature.d/LIT-1939.md) or [LIT-1924](../literature.d/LIT-1924.md) and does not meet the common-cause underdetermination
result. It is a third route beside Leuridan's and Krickel's: keep the
premises, change the criterion. The two accounts can both be right, so no
`rivals` is written. No status change.

## Note of 2026-12-08: Kirchhoff and Kiverstein (2020), read

[LIT-3729](../literature.d/LIT-3729.md), read in [NOTE-2516](../notes.d/NOTE-2516.md), account [THEORY-2585](THEORY-2585.md). Background,
outside this account's scope. The paper rejects for processes the premise
this result turns on, non-causal synchronic constitution, quoting Bennett
(2011) and Shapiro (2011) as statements of the standard view (pp. 7-8), and
puts constitution among causes (p. 8). It does not discuss mutual
manipulability. This account's summary already limits it to simultaneous
whole–part dependence; the paper's relation falls outside it. No relation
written.
