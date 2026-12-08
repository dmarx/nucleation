---
status: Skimmed
paper: LIT-2234
title: 'Koseska, Volkov and Kurths (2013) — Oscillation quenching mechanisms: Amplitude vs. oscillation death'
version: 1
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Read on 2026-12-08 in the readings run of the transient-support lead
    (LEAD-025). Copy: the authors' personal copy on Jürgen Kurths's
    publications page at the Potsdam Institute for Climate Impact Research,
    https://www.pik-potsdam.de/members/kurths/publikationen/2013/koseska_phys_rep_531.pdf
    (an author's own upload, lawful under ADR-074), a 27-page scan of the
    published article stamped "Author's personal copy", with no text layer.
    It was read as page images. Read: the abstract and contents (pp.
    173–174), §1 Introduction (pp. 174–175), §2 on the paradigm of two
    coupled Landau–Stuart oscillators (pp. 176–178), the opening of §3
    (p. 178), §3.1.2 on coupled repressilators (pp. 183–184), the opening of
    §3.2 on chemical oscillators (p. 184), §4 on oscillation death
    dominance (p. 187), §6 opening, §6.1–6.2 (p. 190), §6.3–6.4 (pp.
    192–193) and §7 Summary (pp. 193–194). Skipped: §3.1.1 on relaxation
    oscillators, §3.2.1's droplets, §3.3 chaotic and §3.4 neuronal
    oscillators, §5 on OD-related regimes, the Appendix's models and the
    references. Hence Skimmed. arXiv's export API answered HTTP 429 to a
    title search on 2026-12-08 and was not retried; no arXiv version is
    known.
date: '2026-12-08'
summary: >-
  A review that separates two ways coupling quenches oscillation.
  Amplitude death: the oscillators "pull each other off their limit cycles
  and collapse into a fix point", a homogeneous steady state reached
  through a Hopf bifurcation, with no limit cycle left. Oscillation death:
  a symmetry-breaking pitchfork gives an inhomogeneous steady state that
  "coexists" with stable limit cycles, a Turing-type transition. Both are
  states of the coupled system: at zero coupling each oscillator is on its
  own limit cycle. No episode in the review withdraws the coupling.
---
<!-- inactive-ok-file: CLAIM-616 CLAIM-606 — Proposed; entries this reading bears on, cited as open -->

# NOTE-tmpcg4ae: Koseska, Volkov and Kurths (2013) — Oscillation quenching mechanisms: Amplitude vs. oscillation death

## Contribution

A review whose aim is "to set clear boundaries between these two very
different oscillation quenching manifestations" (abstract, p. 173):
amplitude death (AD) and oscillation death (OD). It collects the
bifurcation analyses, mostly the authors' own and mostly numerical (with
Xppaut, p. 176), across biological, chemical, chaotic and neuronal
oscillators, and the experiments that have shown each.

## Key results

- **The paradigm** (§2, pp. 176–177). Two diffusively coupled Landau–Stuart
  oscillators, ż = (1 + iω − |z|²)z, coupling strength d. "For d = 0, each
  oscillator has a stable limit cycle at |z₁,₂| = 1 on which it moves at
  its natural frequency ω₁,₂, rendering the equilibrium solution of system
  (3), z₁,₂ = 0, linearly unstable" (p. 176).
- **Oscillation death.** With identical frequencies (ω₁ = ω₂ = 2), a
  pitchfork bifurcation of the steady state at d = (ω² + 1)/2 = 2.5 gives a
  stable inhomogeneous steady state (IHSS), the OD regime (p. 176). "When
  the oscillation quenching mechanism belongs to the OD type, the phase
  space is "shared" between the limit cycles and the steady states which
  coexist" (p. 176). "OD in the investigated systems is always accompanied
  (coexists) in parameter space with stable limit cycle oscillations" (p.
  178).
- **Amplitude death.** With a frequency mismatch Δ = ω₁/ω₂ (Δ ~ 3.1, d ~
  2.91), "the limit cycles collapse into the origin via an inverse Hopf
  bifurcation" and "the system evolves towards the homogeneous
  equilibrium" (p. 177). In contrast to OD, "the phase space is not shared
  here—either a limit cycle or a fix point exists" (p. 175).
- **The transition** from AD to OD as Δ grows is a "classical
  Turing-type bifurcation" (§2.3, p. 177).
- **Two uses** (p. 175): OD is "a well-known phenomenon in neurons, the
  "winner-take-all" situation", and has been related to cellular
  differentiation, "whereas AD is mainly used as a stabilization control in
  physical or chemical systems".
- **Oscillation death dominance** (§4, p. 187): a small detuning between
  units ("even a 4% difference") destabilizes the coexisting limit cycles,
  so that OD can take over a large part of parameter space.
- **AD's conditions** (§6.1, p. 190): following Yamaguchi and Shimizu,
  "sufficiently strong coupling" and "a critical width of the natural
  frequency distribution"; time delay can also produce it (§6.2).
- **The summary** (§7, p. 194): "oscillation quenching can induce either
  stabilization (AD) or variability (OD) in a given oscillatory system";
  and an inverse effect, Smale's 1974 "produce oscillations due to linear
  coupling of two different kind of processes, each processes in itself
  stationary", is left as "a motivation for new investigations".

## Assumptions

- Units that each have a stable limit cycle when uncoupled (Eq. (1), p.
  175); the quenching is an effect of the coupling term alone.
- Mostly two or a few coupled units; N-unit results are cited, not derived.
- Results are bifurcation diagrams in a coupling parameter, not time
  courses in which the coupling is switched on or off.

## Concepts

- **Amplitude death (AD)**: quenching to a homogeneous steady state, the
  same for every unit, usually the unstable equilibrium of the uncoupled
  units stabilized by the coupling.
- **Oscillation death (OD)**: quenching to an inhomogeneous steady state,
  units at different levels, born by symmetry breaking; it coexists with
  oscillation.
- **Oscillation death dominance (ODD)**: detuning that removes the
  coexisting oscillation, leaving OD alone over a range of coupling.

## Bearing on the record

**The lead's question.** Does the review contain an episode in which
support was withdrawn, and what happened to the supported process? It
does not. Nothing in the parts read switches the coupling off and follows
the units. What it does establish bears on what such an episode would
show: at d = 0 each unit is on its own stable limit cycle and the quenched
state is unstable (p. 176). So in these models the quenched state is
held by the coupling, and lowering the coupling below the bifurcation
returns the capacity to oscillate. For OD the return is not guaranteed by
the parameter alone, since limit cycles and OD coexist over a range:
which one the units sit in depends on where they are.

- **[CASE-225](../cases.d/CASE-225.md) and [CLAIM-602](../claims.d/CLAIM-602.md) (suppression against disuse decay).** The
  review confirms A's gloss in the exchange "Individuation, Possibility,
  and Disposition", A12, that AD and OD are distinct mechanisms, and its
  models carry no slow capacity variable: quenching here is suppression,
  not atrophy. That matches [CASE-225](../cases.d/CASE-225.md)'s withdrawal of drive and control,
  and leaves [CLAIM-602](../claims.d/CLAIM-602.md)'s disuse decay outside these models.
- **[CLAIM-616](../claims.d/CLAIM-616.md) (synchronization as an organizational laboratory).**
  Proposed. A parallel: coupling that quenches is a control held by the
  relation, not by either unit, which fits the claim's "driven and
  suppressed oscillator". The review frames AD as "stabilization control"
  and OD as a source of differentiation; it says nothing of legitimacy.
- **[CLAIM-606](../claims.d/CLAIM-606.md) (three ways a localized structure persists).** Proposed.
  A contrast only: OD's coexistence of a steady state and a limit cycle
  is a bistability whose history decides the state, which is the kind of
  case in which only an intervention tells the routes apart.
- **The attribution.** The exchange attributed this DOI to Saxena, Prasad
  and Ramaswamy; the scan's title page confirms Koseska, Volkov and
  Kurths, *Physics Reports* 531 (2013) 173–199, accepted 20 June 2013,
  available online 3 July 2013, edited by I. Procaccia.

## Limitations

A review: most results are the authors' own numerical bifurcation
analyses of model systems, summarized; experimental realizations are
cited (chemical reactors, BZ droplets, electrochemical oscillators,
lasers), not re-analysed. Physiological readings (Parkinsonian tremor,
basal ganglia) are offered as speculation ("could be possibly related",
p. 192). The sections skipped may hold a coupling switched off in time;
the parts read do not.
