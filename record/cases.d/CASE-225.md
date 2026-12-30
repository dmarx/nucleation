---
number: 225
status: Active
formerly:
- CASE-tmpecdgv
title: 'Forced Stuart–Landau oscillator'
short_label: "Stuart–Landau oscillator"
statement: >-
  A forced Stuart–Landau oscillator: a self-sustained and a damped one give
  the same drive-locked output; an inhibitory control above μ holds the
  self-sustained one at rest while it still answers the drive with amplitude
  about F/√((u − μ)² + (Ω − ω)²); withdrawing the drive alone lets the
  output die, withdrawing drive and control restores the limit cycle of
  radius √μ, so dependence for timing, dependence for performance and
  suppression of a latent capacity are three things
version: 4
history:
- version: 3
  date: '2026-12-02'
  note: >-
    At the line hygiene of 2026-12-02 (ADR-162, after the pilot of
    #918): bears on QUESTION-398, as proposed in the black-sheep
    sections of the line summaries, rechecked and checked against
    ADR-085. No other change.
- version: 4
  date: '2026-12-07'
  note: status
standing: fictional
kind: construction
tags:
- complex-systems
- control-theory
- self-governance
date: '2026-11-07'
line:
- realizability
- distributed-agency
- transient-support
illustrates:
- CLAIM-414
- CLAIM-522
- CLAIM-616
bears_on:
- QUESTION-398
summary: >-
  A's, from A9 §2 and A12 §4–4.1 of the exchange "Individuation,
  Possibility, and Disposition" (2026-11-06 to 07). The forced
  Stuart–Landau oscillator, with and without an inhibitory control,
  separates dependence for timing, dependence for performance and
  suppression of a capacity that is not destroyed. The reader reran the
  numbers. A's caveat is kept: none of this says whether the control is
  coercive. The wording is A's; adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations THEORY-2630, THEORY-2580 — Proposed; the readings filed by the lead's run of 2026-12-08, cited in its dated note -->

# CASE-225: Forced Stuart–Landau oscillator

## The case

From A9 §2 and A12 §4.1 of the exchange "Individuation, Possibility, and
Disposition" (https://chatgpt.com/share/6aee7a9b-f13c-83e9-a865-6a29c2c3ff7e).
The model is ż = (μ − u + iω − |z|²)z + Fe^{iΩt}.

- **Without control (u = 0).** A self-sustained oscillator (μ > 0) and a
  damped one (μ < 0) both answer the drive. A9: "Both systems can exhibit a
  periodic response locked to an external signal, yet one possesses an
  endogenous oscillatory capacity and the other does not."
- **With control u > μ > 0.** The unforced system rests. With F > 0 it still
  gives a driven output, of small-amplitude size
  F/√((u − μ)² + (Ω − ω)²). A12: "The distinction cannot be recovered from
  the output alone."
- **Two withdrawals.** Remove F and keep u: the output decays to rest. Remove
  F and u: the limit cycle returns. A12: the capacity "is prevented from
  becoming expressed while \(u\) is active", not destroyed.

The reader reran it with μ = 0.5, u = 1, ω = 1, F = 0.02, Ω = 1.3. The
simulated amplitude is 0.03428 against the predicted 0.03430. Removing F
with u kept gives |z| ≈ 4 × 10⁻³⁶. Removing both gives |z| = 0.7075,
against √μ ≈ 0.7071.

## What it can show

**It separates dependences.** A12 §4 lists five: timing, performance,
maintenance, formation and governance. Maintenance and formation are
[TERM-100](../terms.d/TERM-100.md)'s senses of provenance, and governance from outside is [CLAIM-404](../claims.d/CLAIM-404.md)'s.
The case adds two that come apart. A self-sustained oscillator under drive
depends on the drive for its phase, not for its capacity. A damped one
depends on it for its performance. A suppressed one has a capacity that is
latent, not lost.

**It is [CLAIM-414](../claims.d/CLAIM-414.md)'s and [CLAIM-522](../claims.d/CLAIM-522.md)'s point in an oscillator.** The output
under drive does not tell the three apart; only the withdrawals do.

**Suppression is not atrophy.** A12: "If the suppressive intervention also
changes a slow capacity variable, however, temporary inhibition could become
a lasting loss of capability." "That would move from **suppression** to
**atrophy**." That is [CLAIM-602](../claims.d/CLAIM-602.md)'s and [CLAIM-605](../claims.d/CLAIM-605.md)'s disuse decay, which this
model, with no slow variable, lacks.

## What it cannot show

It is fictional by construction: it shows what is coherent, not what is
common. It does not say whether a control is coercive. A12 §4.3: "The
dynamics alone do not establish the normative relationship." Whether control
is legitimate is [CLAIM-545](../claims.d/CLAIM-545.md)'s question of domination, not the model's. The
literature A cites for oscillation quenching is a 2013 *Physics Reports*
review, doi:10.1016/j.physrep.2013.06.001, which A attributes to Saxena,
Prasad and Ramaswamy. Crossref gives that DOI to Koseska, Volkov and
Kurths, "Oscillation quenching mechanisms", registered unread as
[LIT-2234](../literature.d/LIT-2234.md).

## Note of 2026-11-25: rerun by a session other than the filer's

Rerun on 2026-11-25 by the assistant, a session other than the filer's, in the recomputation pass of [LEAD-252](../leads.d/LEAD-252.md), at the owner's go-ahead of 2026-11-25 ("go ahead with the reruns"). The reader's rerun was not kept, so it was rebuilt from the case's text as `scratch/formal/forced_stuart_landau_check.py` (numpy and scipy), run with python3 -I, at μ = 0.5, u = 1, ω = 1, F = 0.02, Ω = 1.3. The driven amplitude under control is 0.03424 (mean over the last 50 time units of 400), against the predicted 0.03430 and the case's 0.03428. With the drive removed and the control kept, |z| falls to 1.6 × 10⁻¹⁴, the integrator's tolerance (the case's 4 × 10⁻³⁶ is the same decay taken further). With both removed, |z| = 0.7071 = √μ (the case's 0.7075 is short of convergence). And with u = 0 and a drive large enough to lock (F = 0.3), a self-sustained (μ = 0.5) and a damped (μ = −0.5) oscillator both run at the drive's frequency 1.3000, and only the drive's withdrawal parts them (0.7071 against 0). Everything reproduces. No status change: a construction, A's, whose adoption is the owner's call. The note is the assistant's (Claude, in this session).


## Note of 2026-12-08: the oscillation-quenching and adaptive-oscillator primaries, read

Two works this case named were read in the transient-support lead's run
([LEAD-025](../leads.d/LEAD-025.md)).

- **Koseska, Volkov and Kurths (2013), the oscillation-quenching review
  the case cites** ([LIT-2234](../literature.d/LIT-2234.md), read in part; [THEORY-2630](../theory.d/THEORY-2630.md)). The DOI the
  case attributes to Saxena, Prasad and Ramaswamy is confirmed as Koseska,
  Volkov and Kurths. The review separates amplitude death (a homogeneous
  steady state, no oscillation left) from oscillation death (an
  inhomogeneous steady state coexisting with oscillation), and its models
  carry no slow capacity variable, so the quenching is suppression, not
  atrophy, as the case says. Both are held by the coupling: at zero
  coupling each unit is on its own limit cycle.
- **Righetti, Buchli and Ijspeert (2006)** ([LIT-2237](../literature.d/LIT-2237.md), read;
  [THEORY-2580](../theory.d/THEORY-2580.md)) is the complement the case lacks: an adaptive
  oscillator whose drive moves a slow frequency variable, so that
  withdrawing the drive leaves a lasting change behind, where this case's
  withdrawal of the drive alone leaves nothing but the unit's own capacity.

No status changes.
