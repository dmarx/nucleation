---
status: Read
paper: 'LIT-tmpnfcqf'
title: 'Barnett & Crutchfield — the ε-transducer: causal states of a channel'
version: 1
history:
- version: 1
  date: '2026-12-03'
  note: >-
    Read by a delegated reader from arXiv 1412.2690v3 (26 January 2016,
    "Updated to conform to published version plus additional
    corrections"), 44 pp., fetched 2026-12-03 with no obstacle; text by
    pdftotext, which drops the ε glyph. In full: §§I, III, IV.A–D and H,
    V–XI (all proofs of §IX followed), XIV, XV, Appendix A's definitions
    and Prop. 7. Skimmed: §§II, IV.E–G and I, XII, XIII. Skipped: Prop. 2's
    detailed proof, Appendix A's induction. Page numbers are v3's. The
    filer rechecked every quotation below against the extracted text.
date: '2026-12-03'
summary: >-
  Joint input–output pasts of a stationary, ergodic, causal channel are
  grouped by the law of future outputs given the future input, for every
  future; the classes are as predictive as the past, jointly unifilar,
  minimal and unique, with input-dependent complexity. Inputs are
  exogenous throughout: fixing each input sequence is what makes the
  states the channel's own, and the closed loop, where outputs choose
  inputs, is one undeveloped paragraph.
---
<!-- inactive-ok-file: CLAIM-tmp80rky CLAIM-tmpix6ba CLAIM-tmpwvyl8 CLAIM-tmpx0l08 TERM-146 THEORY-2205 — Proposed, Rejected or new; entries of the filing of 2026-12-03 and held entries cited as open -->

# NOTE-tmpq3ewe: Barnett & Crutchfield — the ε-transducer: causal states of a channel

## Contribution

Generalizes "the ε-machine presentation of a given process to a
presentation of a controlled process—that is, to input-output (I/O)
processes" (§III, pp. 5–6), and proves for it the optimality theorems the
ε-machine has ([LIT-1126](../literature.d/LIT-1126.md), [LIT-1260](../literature.d/LIT-1260.md)).

## Key results

- **Channels (§III, p. 6).** They are "total (defined for every possible
  input sequence)", and assumed stationary, ergodic and causal (no
  anticipation of inputs).
- **Causal equivalence (§VI, pp. 12–13, Eq. 9).** Pasts are equivalent
  when the laws of future outputs given the future input agree: "we
  condition on the input future X, as a channel is defined by its output
  behavior given input". The relation quantifies over every future: "Since
  causal equivalence applies for any joint future" (Prop. 5's proof,
  p. 15).
- **Joint unifilarity (Prop. 5, p. 15).** The current causal state and
  the current input–output pair fix the next state.
- **Prescience, refinement, minimality, uniqueness (Thm 1, Lemma 1,
  Thms 2–3, pp. 16–17).** "Among all rival partitions R of joint pasts,
  the causal states have maximal prescience"; every equally prescient
  rival refines them almost everywhere; they have least conditional
  complexity "For any given input process X"; uniqueness holds when
  complexities agree for every input process.
- **Input-dependent complexity (§§VI–VII).** "each stationary input to a
  channel can drive its causal states into a different stationary state
  distribution"; C_X = H[π_X], and the channel complexity is its
  supremum over inputs.
- **Feedback (§IV.C, p. 9).** "A channel can depend, however, on past
  outputs as well as inputs": the paper's feedback is the channel's own
  output history, not inputs chosen by outputs.
- **Closed loop (§XIV.C.4, p. 26).** Proposed only: "the perception-action
  cycle is two cross-coupled ε-transducers".
- **Recovering a channel from a joint process (§X, p. 18).** Possible
  "provided that the input process satisfies certain requirements", not
  stated.

## Assumptions

Discrete alphabets; stationary, ergodic, causal, total channels;
exogenous inputs; the joint law known; infinite pasts and futures handled
informally.

## Concepts

Channel; causal channel; causal equivalence for channels; ε-transducer;
global ε-machine; joint unifilarity; prescience; input-dependent
statistical complexity; channel complexity; feedforward and feedback
Markov orders.

## Bearing on the record

- **[TERM-062](../terms.d/TERM-062.md).** A third instance beside the ε-machine and the υ-machine:
  pasts are joint input–output pasts, and the target is a family of laws
  indexed by input futures. The term fits with "target" read as that
  family.
- **[CLAIM-152](../claims.d/CLAIM-152.md).** Corroborated twice: the choice of target (output given
  input, against output or joint future) changes what the states keep;
  and §XIV.C.3 makes the input/output split itself a choice of
  "driver-drivee decomposition".
- **[THEORY-756](../theory.d/THEORY-756.md), [LIT-1126](../literature.d/LIT-1126.md).** The proofs parallel those for processes, and
  Theorem 1 holds at every finite length, as [THEORY-756](../theory.d/THEORY-756.md)'s repair needs.
- **[LIT-1240](../literature.d/LIT-1240.md), [THEORY-743](../theory.d/THEORY-743.md).** A different partition: those group present
  inputs; the transducer groups pasts.
- **[CLAIM-tmp80rky](../claims.d/CLAIM-tmp80rky.md), [CLAIM-tmpx0l08](../claims.d/CLAIM-tmpx0l08.md).** With interventions as inputs,
  outcomes as outputs and every finite test in the family, the
  synthesis's developmental predictive state is the ε-transducer, and
  joint unifilarity makes it a state. For a smaller family none of the
  theorems apply.
- **[CLAIM-tmpix6ba](../claims.d/CLAIM-tmpix6ba.md), [CLAIM-tmpwvyl8](../claims.d/CLAIM-tmpwvyl8.md).** The reader's analysis, not the
  paper's: when inputs depend on past outputs, the conditional computed
  from observed data is not the channel's, since future inputs carry
  information about future outputs. The construction then holds only if
  the tests set the input from outside. When the input is the learner's
  own development, there is no outside input, and the closed loop is an
  autonomous joint process (the global ε-machine of §V), with no
  interventions in it.
- **Held entries the recheck found.** [NOTE-032](NOTE-032.md) ([LIT-041](../literature.d/LIT-041.md)) uses the
  transducer's sufficiency and unifilarity. [NOTE-1091](NOTE-1091.md) names "predictive
  state representations and the ε-transducer" together as precedents.
  [NOTE-945](NOTE-945.md) and [NOTE-844](NOTE-844.md) cite it. [THEORY-820](../theory.d/THEORY-820.md), [THEORY-2205](../theory.d/THEORY-2205.md) and [TERM-146](../terms.d/TERM-146.md) are
  the same construction with other targets.

## Limitations

- Exact theory only: no estimation, no approximation.
- The states are called input-independent, but Lemma 1 and Theorems 2–3
  hold almost everywhere under a given input process, and the paper does
  not say which pasts are covered when an input process gives some zero
  weight.
- The §X conditions are never given; there is no closed loop;
  stationarity and ergodicity are assumed throughout, and development is
  in general neither.
