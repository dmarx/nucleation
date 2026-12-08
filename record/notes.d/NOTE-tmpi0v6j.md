---
status: Read
paper: LIT-2233
title: 'Silverman et al. (2026) — Gene-driven self-morphing microtubule-based active matter'
version: 1
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Read on 2026-12-08 in the readings run of the transient-support lead
    (LEAD-025). Copy: the publisher's open-access PDF,
    https://www.nature.com/articles/s41563-026-02767-4.pdf, licensed
    CC BY-NC-ND 4.0 (the article's own statement), Nature Materials 25,
    2046–2054 (November 2026). OpenAlex also lists a PMC copy and a
    Research Square preprint; neither was opened. Read in full: the main
    text (abstract, introduction, the five Results sections, Discussion),
    the figure captions, and the Methods' reaction recipes. Not read: the
    Supplementary Information, Supplementary Figures and Videos, Extended
    Data beyond their captions, and the supplementary equations, so
    statements the main text rests on them (the ATP account of flows
    outlasting expression, Supplementary Fig. 3 on flow and expression) are
    read as the main text reports them.
date: '2026-12-08'
summary: >-
  Cell-free gene expression inside a dense microtubule sheet makes the
  sheet's own motors, cross-linkers and regulators during the experiment,
  so that "Activity therefore becomes a dynamic variable determined by the
  underlying biochemical circuit rather than an externally prescribed
  experimental parameter". Constitutive, cross-linker and delayed
  negative-feedback circuits give steady, pulsed, arrested and ~30 min
  oscillatory flows, matched by a reaction-mechanics model. A withdrawal
  happens by itself: expression stops at ~6 h as shared resources run out,
  and flow goes on for ~4 h more on ATP regeneration. Active flow does not
  feed back on expression.
---
<!-- inactive-ok-file: CLAIM-603 — Proposed; an entry this reading bears on, cited as open -->

# NOTE-tmpi0v6j: Silverman et al. (2026) — Gene-driven self-morphing microtubule-based active matter

## Contribution

A cytoskeletal active material whose force-generating components are made
inside it by cell-free transcription and translation (CFE) from DNA,
rather than fixed at assembly. "Unlike conventional active matter, where
motor concentration is fixed at assembly, motor abundance in our system
evolves through gene expression" (p. 2047). Three gene-circuit
architectures program distinct mechanical time courses, and a coarse-
grained reaction-mechanics model reproduces them. The authors' frame:
"gene circuits as programmable control layers for active matter"
(abstract), with geometry as a second, physical layer.

## Key results

- **The material's course** (pp. 2046–2047; Fig. 1). From a 3 nM
  kinesin plasmid, the sheet is passive for t < 2 h, then aligns, buckles
  out of plane into blisters (wavelength λ ~200 μm, width w ~50 μm),
  fractures about 30 min later, and settles into active turbulence at v ≈
  0.3–0.5 μm s⁻¹. Expressing GFP alone leaves the sheet static: "gene
  expression alone does not induce mechanical activity".
- **Expression stops and flow outlasts it** (p. 2047). "GFP production
  increased for ~6 h before plateauing, indicating depletion of shared
  transcriptional and translational resources". "By contrast,
  kinesin-driven active flows persisted for more than 10 h because of
  continuous ATP regeneration, demonstrating that mechanical activity
  outlasted protein synthesis by ~4 h". "Gene expression regulates when
  distinct active-matter states emerge, whereas ATP availability
  determines how long they persist." (Earlier on the same page the
  fragmented bundles "sustained extensile flows for up to ~8 h"; the two
  durations are the paper's.)
- **No feedback from flow to expression** (p. 2047). With purified
  clustered kinesin added, "GFP-expression kinetics remained unchanged,
  indicating that active flow does not measurably enhance protein
  synthesis under our experimental conditions" (Supplementary Fig. 3).
- **Timing, not end state** (pp. 2049–2050; Fig. 2). Raising kinesin DNA
  from 0.1 to 13 nM brings the onset of motion from ~4 h to ~1 h; the
  maximal velocity saturates at ~0.5 μm s⁻¹ (~0.7 μM tetrameric
  clusters), and "All conditions reach steady-state velocity and maximal
  kinesin levels by ~6 h, independent of DNAk input". The wrinkling
  wavelength stays at λ = 136–181 μm while blister width falls fourfold.
  Onset is "not governed by a fixed critical kinesin concentration".
- **Three circuits** (pp. 2050–2052; Fig. 3).
  - Constitutive kinesin: sustained turbulence, sooner with more DNA.
  - Kinesin with the cross-linker PRC1: below 10 nM PRC1 DNA, sustained
    flow; at 10–50 nM, "buckling was followed by complete arrest"; above
    50 nM, a pulse then arrest. The model places the change in the
    mechanical coupling term S(p_PRC1), "rather than changes in protein
    production".
  - Delayed negative feedback (kinesin–σ28 activates its own repressor
    CI; both carry ssrA tags for ClpXP degradation): repressor DNA below
    0.2 nM gives sustained flow, 0.2–4 nM gives "periodic oscillations in
    kinesin concentration" and rhythmic flow with a ~30 min period, above
    4 nM a single pulse then arrest. "In the absence of protein
    degradation, kinesin accumulates monotonically, and the constitutive
    steady-flow solution is recovered."
- **The model** (p. 2050): ∂ₜmᵢ = k_TX·DNA·F(pᵢ) − mᵢ/τ_m, ∂ₜpᵢ = k_TL·mᵢ
  − pᵢ/τ_p, v = v_max Φ(p_k) S(p_PRC); circuit topology enters as F(pᵢ).
- **Geometry** (p. 2052; Fig. 4). Channels and ridges orient and lengthen
  blisters (to ~3 mm) "without altering the underlying biochemical
  program".
- **The authors' conclusion** (p. 2053): "Unlike externally supplied
  proteins, gene expression continuously regulates active stress
  production through synthetic circuits, enabling autonomous feedback
  architectures that cannot be reproduced by gradual addition of purified
  motors."

## Assumptions

- A closed batch reaction: DNA, the CFE machinery, nucleotides, amino
  acids and the 3-PGA energy system are supplied at assembly (Methods);
  nothing is added afterwards, and the well is open to air for oxygen.
- Microtubules are GMPCPP-stabilized, so the filaments are not made or
  turned over by the material; only motors, cross-linkers and regulators
  are.
- The model is coarse-grained and fitted (Supplementary Tables 2–3, not
  read); its mapping functions Φ and S are phenomenological.

## Concepts

- **Control layer**: the authors' term for what gene circuits are to the
  material: they set when mechanical states emerge, while mechanics sets
  length scales and geometry sets orientation.
- **Arrested state**: flow stopped by the material's own product (PRC1
  friction, or CI repression of kinesin), not by an outside cue.

## Bearing on the record

**The lead's question.** Does the work contain an episode in which
support was withdrawn, and what happened to the supported process? Yes,
one that the authors did not plan as a withdrawal. The batch reaction's
transcription and translation stop at ~6 h when shared resources are
depleted; the motors already made keep the flow going for about four
hours more, on ATP regenerated from what was supplied at assembly; the
main text does not follow the flow to its end, but says ATP availability
"determines how long they persist". So the production that formed the
active state is not needed for it to persist for a while, and its
persistence is spending a stock, not maintaining itself: nothing in the
material replaces the motors or the energy.

- **[CLAIM-597](../claims.d/CLAIM-597.md) (independent of founders, never of feeders).** A parallel,
  not a case: the material becomes independent of its founding
  production (the gene expression that made the motors) but not of what
  feeds it (the energy stock). Flow decays once the stock is spent, as
  the claim's e^(−dt) predicts, though no run here measures the decay.
- **[QUESTION-398](../questions.d/QUESTION-398.md) (independence of the establishing intervention).**
  Evidence: the active state becomes independent of the expression that
  established it, for a few hours, while still depending on a supplied
  flux it cannot renew. The timescale separation the paper names
  (expression sets when; ATP sets how long) is the question's
  distinction between formation and maintenance, shown in one system.
- **[QUESTION-399](../questions.d/QUESTION-399.md) (when a nucleus becomes self-maintaining).** A negative
  instance: the material never closes the loop. It makes its own motors
  but not its own energy or filaments, and the flow it generates does not
  feed back on the expression that makes the motors (Supplementary Fig.
  3). So it assembles and persists without producing the constraints that
  would regenerate it, which is [CLAIM-566](../claims.d/CLAIM-566.md)'s distinction exactly.
- **[CLAIM-566](../claims.d/CLAIM-566.md) (assembly, persistence, regeneration differ).** The clearest
  bearing. The sheet assembles, persists while a stock lasts, and does not
  regenerate: the three come apart in one experiment.
- **[CLAIM-603](../claims.d/CLAIM-603.md) (the supply, not the loss, decides dependency).** Proposed.
  A parallel only, not evidence: the supply here is one-way and set at
  assembly, and when it ends the activity ends; the material has no way to
  turn to another source. That is the one-way supply the claim contrasts
  with reciprocity. (The connection is the reader's, not the authors'.)
- **[CLAIM-478](../claims.d/CLAIM-478.md) (rate differences make structure).** The paper separates
  rates by hand: fast mechanics, slow gene expression. A's reading in the
  exchange (A20, §7) offered it as a platform where control parameters
  (motor concentration) become internal variables; the reading bears that
  out and adds that the regulatory layer (CI repression, PRC1) is a
  further slow layer.

## Limitations

The withdrawal is a side effect of a batch reaction running out, not a
designed removal: no run restores the resources to test for hysteresis or
an outage, and the main text does not plot the flow's final decay. The
energy and filament supplies are fixed at assembly, so the material is
never fully autonomous, as the authors do not claim it is: it "no closure"
in A's words. The reaction-mechanics model's parameters and the ATP
account rest on Supplementary material not read here.