---
number: 46
status: Active
formerly:
- CLAIM-tmpd81nk
title: 'Define fidelity on observable responses'
short_label: "Fidelity without latents"
statement: >-
  Different hidden-state models can produce identical observations, so
  pragmatic identity and fidelity should be defined on observable responses
  before any equivalence of internal states is assumed
version: 3
history:
- version: 2
  date: '2026-10-27'
  note: >-
    Held by the owner's ruling of 2026-10-27 on the first status
    review (ADR-057), carrying out the promotion audit's decision of
    2026-10-19 (record/promotion-audit/decisions/CLAIM-046.yaml). It
    is the pragmatic-transport line's adopted method. No objection is
    filed, its defeater is unmet, and two Active claims, CLAIM-247 and
    CLAIM-253, already rested on it.
- version: 3
  date: '2026-12-02'
  note: >-
    At the line hygiene of 2026-12-02 (ADR-162, version 5, which
    applies a summary's proposals to held entries as to Proposed ones):
    uses TERM-037, as proposed in the black-sheep sections of the line
    summaries, rechecked and checked against ADR-085. No other change.
role: thesis
warrant: interpretive
defeated_if: >-
  Internal interpretive states prove identifiable from the responses
  used, and fidelity defined on them predicts judgements of
  communicative fidelity better than fidelity defined on observations
  alone.
tags:
- philosophy-of-language
- probabilistic-modeling
date: '2026-10-08'
line: pragmatic-transport
works:
- what-survives-translation
uses:
- TERM-033
- TERM-037
summary: >-
  The reason for the A39 restructure, made under U16: put "observational
  equivalence at the center of the formal theory". The manuscript is
  built on it: observables are operational, no latent coordinate is
  primitive, and latents are validated by prediction (§2–3).
complements:
- CLAIM-217
---
<!-- ref::uses-file: TERM-033 — stated in "fidelity, as observational equivalence over response trajectories"; the body names the term only inside quotations of its source, which are not altered (ADR-038) -->
<!-- pattern-ok-file: retired-citations CLAIM-008 — Superseded; replaced, and cited as the history this entry answers or replaces -->

# CLAIM-046: Define fidelity on observable responses

## The claim

A39 §4.4: "different hidden-state models may produce identical observations";
"Distinguish predictive or operational equivalence from equivalence of internal
representations." A39's preamble: the revision "prevents us from prematurely
defining faithful translation as preservation of internal cognitive states we
cannot observe or uniquely identify". A39 §3.3 accordingly demoted the
interpretive state: its dimensions "do not define a unique natural coordinate
system", and states are "model-dependent and potentially latent".

Manuscript §2: "We use 'observable' in an operational rather than narrowly
physical sense ... Neither a high-level latent coordinate nor a fixed hierarchy
of levels is assumed primitive. Latent variables may be learned as compressed
summaries of recurring observational patterns, but their significance must be
validated by predictive consequences." §3: "An observational equivalence class
identifies realizations indistinguishable by the chosen procedures."

The owner's U27 request to "use higher order latents to characterize the more
abstract similarity" ([CLAIM-008](CLAIM-008.md)) tested this. A73 answered with latents
identified "through independently testable communicative contrasts". After U28
([CLAIM-042](CLAIM-042.md)), A75 demoted them to "compressed representations of recurring
patterns across these observational constraints. They are not the ontological
foundation", which is the manuscript's §2 wording in substance.

## What it does not say

That meaning is nothing but behaviour ([CLAIM-112](CLAIM-112.md)). Nor that states are useless: the
manuscript's §8–9 still transports state representations, which [CLAIM-011](CLAIM-011.md) bears on.
