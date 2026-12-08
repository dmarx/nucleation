---
status: Read
paper: LIT-2237
title: 'Righetti, Buchli and Ijspeert (2006) — Dynamic Hebbian learning in adaptive frequency oscillators'
version: 1
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Read on 2026-12-08 in the readings run of the transient-support lead
    (LEAD-025). Copy: SciSpace (typeset.io), the published version,
    https://scispace.com/pdf/dynamic-hebbian-learning-in-adaptive-frequency-oscillators-1nnwrz7qpp.pdf,
    13 pages with the Physica D header and pagination 269–281 (a scholarly
    third-party copy, lawful under ADR-074). Read: abstract, §1, §2.1 (the
    model and the learning rule), the statement and conclusion of §2.2's
    proof, §3 (the simulations), §4's Van der Pol case and the other
    oscillators of Fig. 10, and §5 Discussion. The perturbation algebra of
    §2.2 (Eqs. (9)–(35)) was followed, not checked. EPFL Infoscience, which
    OpenAlex lists as the open copy
    (https://infoscience.epfl.ch/bitstreams/5b1fe518-a0f8-44b2-bc8b-639bfeb881fa/download),
    and its DSpace API both answered an AWS WAF "Human Verification" page on
    2026-12-08; the Max Planck publication page,
    https://is.mpg.de/publications/righetti_dynamic_2006, redirected to a
    challenge. Neither was retried.
date: '2026-12-08'
summary: >-
  An adaptive Hopf oscillator whose frequency ω is itself a slow variable,
  ω̇ = −εF sin φ, learns the frequency of a periodic or pseudo-periodic
  input without signal processing, with convergence proved for the Hopf
  oscillator and shown numerically for Van der Pol, Rayleigh,
  FitzHugh–Nagumo and Rössler systems. "After learning the oscillator
  continues to oscillate at the learned frequency, even if the input
  signal disappears" (p. 270). That is asserted in the introduction and
  follows from the rule, since with F = 0 nothing changes ω; no simulation
  in the paper removes the input.
---
<!-- inactive-ok-file: CLAIM-616 CLAIM-606 — Proposed; entries this reading bears on, cited as open -->

# NOTE-tmpz0h7w: Righetti, Buchli and Ijspeert (2006) — Dynamic Hebbian learning in adaptive frequency oscillators

## Contribution

A learning rule that makes an oscillator's frequency parameter a state
variable driven by its input, so that the oscillator goes "beyond
phase-locking": "We add plasticity to the system, in the sense that the
system can change its own parameters in order to learn the frequencies of
the periodic input signals" (p. 270). Learning is "part of the dynamical
system and not an offline process" (abstract). Convergence is proved for
the Hopf oscillator by perturbation methods and shown numerically for
others.

## Key results

- **The model** (§2.1, pp. 270–271). ẋ = (µ − r²)x − ωy + εF, ẏ = (µ −
  r²)y + ωx, with the rule ω̇ = −εF y/√(x² + y²), that is ω̇ = −εF sin φ
  (Eqs. (7)–(8)). "When the force is zero, the system has an
  asymptotically stable harmonic limit cycle, with radius √µ and
  frequency ω" (p. 270).
- **Entrainment against learning** (pp. 270–271). Without the rule, an
  oscillator near an input frequency phase-locks, within an "entrainment
  basin" whose width grows with the coupling; outside it, "the oscillator
  is still influenced by the coupling but does not synchronize". With the
  rule, ω moves to the input's frequency component, so the range "is not
  limited".
- **Retention** (p. 270): "after learning the oscillator continues to
  oscillate at the learned frequency, even if the input signal
  disappears."
- **The input is needed while learning** (p. 271): "it is required to
  keep the oscillator coupled with the input, because it is the evolution
  of φ(t), i.e. change of frequency correlated with ω̇, that enables
  adaptation".
- **Convergence** (§2.2, §3.2). For an input F = Σ Aₙ e^{inω_F t}, ω
  converges to one of its frequency components, which one set by basins
  whose boundaries the analysis predicts (Fig. 4); ε sets the learning
  rate ("the higher ε is, the faster the learning", p. 274). The second-
  order approximation's maximum error is 4.25 × 10⁻⁴ at 10 s (Table 1, p.
  275).
- **Pseudo-periodic input** (p. 276). Coupled to the Lorenz z variable,
  centred, ⟨ω⟩ ≃ 8.13 rad s⁻¹ (~1.29 Hz); ω keeps oscillating "following
  the constantly changing pseudo-frequency". Uncentred, "ω converges to 0
  and the oscillations disappear", because the zero-frequency component
  dominates.
- **Other oscillators** (§4, pp. 276–279). Van der Pol, with ω entering
  nonlinearly, converges to ω ≃ 49.4 for a 40 rad s⁻¹ input of four
  shapes (Fig. 9); Rayleigh, FitzHugh–Nagumo and Rössler adapt as well
  (Fig. 10).

## Assumptions

- The unit is a structurally stable oscillator on its own (µ > 0): it
  oscillates without the input, which only shifts its phase and, through
  the rule, its frequency.
- Weak coupling, ε < 1, for the perturbation proof; the proof is for the
  Hopf oscillator only (p. 279).
- The learned parameter has no restoring or decay term: ω̇ is
  proportional to F.

## Concepts

- **Adaptive frequency oscillator**: an oscillator whose frequency
  parameter follows ω̇ = ±εF y/√(x² + y²).
- **Dynamic Hebbian learning**: the authors' name for the rule, since ω
  changes with the correlation between the input and the oscillator's
  phase (p. 277).
- **Entrainment basin**: the range of initial frequencies from which an
  oscillator locks to, or with learning converges to, a given input
  component.

## Bearing on the record

**The lead's question.** Does the paper contain an episode in which
support was withdrawn, and what happened to the supported process? Not as
a run. The paper states that the learned frequency survives the input's
removal (p. 270), and the rule makes it so: with F = 0, ω̇ = 0, and the
oscillator runs on its own limit cycle at the frequency it reached. But
every simulation keeps the input on. What a withdrawal would show is
therefore known from the equations, not observed. Three features of that
withdrawal matter to the record:

1. **The capacity was the unit's throughout.** The oscillator oscillates
   with or without input; the input only moved a parameter. That is
   [CLAIM-600](../claims.d/CLAIM-600.md)'s condition that the support "left the work to the party",
   in the cleanest form a model can give.
2. **The learned frequency is held by indifference, not maintenance.**
   Nothing restores ω and nothing decays it. That is [CLAIM-602](../claims.d/CLAIM-602.md)'s model at
   μ = 0, where disuse costs nothing; any later input, noise included,
   moves ω again, which the paper shows only for the chaotic case, where
   the input "kicked" ω out of a narrow basin (p. 276). (The point about
   noise is the assistant's, from the rule; the paper does not test it.)
3. **Entrainment alone does not persist.** Without the rule an oscillator
   locked to an input returns to its own frequency when the input goes,
   since its ω never moved. The paper's contrast between phase-locking and
   plasticity (pp. 270–271) is the contrast A drew in the exchange
   "Individuation, Possibility, and Disposition" (A12) between transient
   entrainment and a lasting change. A's description of the work holds.

- **[QUESTION-398](../questions.d/QUESTION-398.md)** (independence of the intervention that established
  it). Evidence of a limit case: a partial organization (the learned
  frequency) is independent of its establishing input at once, because
  the unit already ran on its own and the input set only a parameter with
  no decay.
- **[CLAIM-600](../claims.d/CLAIM-600.md).** Consistent with its conditions, and no test of them:
  persistence after withdrawal is assured by construction, so the case
  cannot tell a self-sustaining process from slow reversion; there is no
  reversion at all.
- **[CLAIM-602](../claims.d/CLAIM-602.md).** The μ = 0 boundary, which the claim's scope ("decays
  with disuse") excludes.
- **[CLAIM-616](../claims.d/CLAIM-616.md)** (synchronization as a laboratory), Proposed: a parallel.
  Forcing for support, entrainment for dependence, and learning as the
  route by which the forcing leaves something behind.
- **[CLAIM-606](../claims.d/CLAIM-606.md)** (three ways a localized structure persists), Proposed: a
  parallel. The oscillation persists by an internal balance needing no
  supply, and the frequency by neutral stability, a route the claim does
  not list.
- **[CASE-225](../cases.d/CASE-225.md)** (the forced Stuart–Landau oscillator): a complement. Its
  withdrawal of the drive alone ends a damped unit's output and leaves a
  self-sustained unit's capacity; this paper adds a slow variable that the
  drive moves, so withdrawal can leave a change behind.

## Limitations

A modelling and engineering paper, written for adaptive central pattern
generators in robots; "the possible relevance to biology has to be
investigated in further research" (p. 277). The proof covers only the
Hopf oscillator. Retention after the input stops is asserted, not shown
by a run, and the model has no forgetting, so it cannot speak to how long
a learned change lasts when anything perturbs it.
