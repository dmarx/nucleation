---
number: 506
status: Open
formerly:
- QUESTION-tmp2b8au
title: 'Does cumulative advantage shape the upper tail of the city-size distribution even where relative city sizes return to their prior paths after a large temporary shock?'
short_label: "Rich-get-richer cities?"
version: 1
tags:
- network-science
- social-science
- complex-systems
date: '2026-11-21'
line:
- formal-apparatus
summary: >-
  The question [ARG-127](../arguments.d/ARG-127.md)'s third critical question raised and left
  open. [ARG-127](../arguments.d/ARG-127.md) rejected the cities example of the exchange "Rich
  Get Richer Power Laws" as evidence for [CLAIM-817](../claims.d/CLAIM-817.md), because in Davis
  and Weinstein ([THEORY-1499](../theory.d/THEORY-1499.md)) Japanese cities returned to their prewar
  relative sizes after the bombing, which growth that depends only on
  current size would not do. That settles the ranking of cities, not the
  shape of the distribution's upper tail: cumulative advantage could still
  shape the tail while relative sizes stay anchored, and the argument and
  the reading's note of 2026-11-21 both record that neither the exchange
  nor the record takes it up. Filed on the owner's prompt of 2026-11-21 ("has me curious if
  maybe any of those other 32 ARGs merited an undocumented QUESTION").
  The wording is the assistant's (Claude, in this session); adopting it is
  the owner's call.
---
<!-- pattern-ok-file: retired-citations THEORY-2173, THEORY-2169 — Proposed; the readings of 2026-11-22 cited in the note -->
<!-- pattern-ok-file: retired-citations ARG-127, CLAIM-817, CLAIM-830, CLAIM-803, CLAIM-824 — Rejected, Proposed or new; the argument this question comes from and the candidate mechanisms -->

# QUESTION-506: Does cumulative advantage shape the upper tail of the city-size distribution even where relative city sizes return to their prior paths after a large temporary shock?

## Why it is a question

Two things are kept apart in [ARG-127](../arguments.d/ARG-127.md). One is relative city size after a
shock. Davis and Weinstein measure it ([THEORY-1499](../theory.d/THEORY-1499.md), [THEORY-1503](../theory.d/THEORY-1503.md)), and on that
the record's evidence favours a stable attractor over path-dependent growth.
The other is the shape of the size distribution's upper tail. The rejection
does not bear on it: an account in which locational fundamentals fix each
city's rank while proportional growth with the entry of new cities spreads
the sizes ([CLAIM-817](../claims.d/CLAIM-817.md), [CLAIM-830](../claims.d/CLAIM-830.md)) would predict both the Japanese
return and a heavy tail. Nor does the record's other reading on city
persistence settle it: Bleakley and Lin ([THEORY-1505](../theory.d/THEORY-1505.md)) read the lasting density
of portage cities as path dependence under local increasing returns, which is
a claim about levels at particular sites, not about the tail. [CLAIM-803](../claims.d/CLAIM-803.md)
holds that a fitted power law cannot itself name the mechanism. So whether
cumulative advantage contributes to the tail, rather than the distribution of
fundamentals or multiplicative growth with a floor ([CLAIM-824](../claims.d/CLAIM-824.md)), is open.

## What would answer it

- **Yes.** A data set of cities over time in which growth rates scale with
  current size and new cities keep entering, with the tail exponent the
  entry rate predicts, and in which the tail is fitted against a lognormal
  first, by [CLAIM-803](../claims.d/CLAIM-803.md); or a model calibrated to the Japanese data in
  which ranks return after the shock while the tail is set by attachment.
- **No.** A tail reproduced by the distribution of locational fundamentals
  alone, with growth that does not depend on size, or by multiplicative
  growth with a floor and no entry.
- **What would not.** More evidence on relative size after shocks, which
  bears on the ranking and not on the tail.

The wording is the assistant's (Claude, in this session); adopting it is the owner's call.

## Note of 2026-11-22: Clauset, Shalizi and Newman, read

Their paper ([LIT-2987](../literature.d/LIT-2987.md), read in [NOTE-2262](../notes.d/NOTE-2262.md); the reading is
[THEORY-2173](../theory.d/THEORY-2173.md)) gives the record's first fitted city tail, and **leaves
the question open while sharpening it**.

- **The datum.** Data set (m), "The human populations of US cities in the
  2000 US Census" (p. 23). Table 6.1 (p. 27): n = 19,447, x̂_min = 52.46 ±
  11.88 thousand, α̂ = 2.37(8), n_tail = 580 ± 177, goodness-of-fit
  p = 0.76. Table 6.2 (p. 28): normalized log-likelihood ratio against the
  lognormal −0.090 (p = 0.93), against the exponential 3.65 (p = 0.00),
  against the stretched exponential 0.204 (p = 0.84), against the power
  law with cutoff −0.123 (p = 0.62); support rated "moderate". Rechecked
  by the filer against the downloaded tables.
- **What it means for "What would answer it".** The lognormal cannot be
  told apart from the power law in this cross-section (p = 0.93), and the
  authors expect no test to separate them "unless we have an extremely
  large data set" (p. 26). So the "Yes" branch's requirement that the
  tail be "fitted against a lognormal first" cannot be met from the
  cross-section: the fit leaves Gibrat growth without a floor (a
  lognormal, [CLAIM-824](../claims.d/CLAIM-824.md)) and attachment with entry or growth with a floor
  (a power law, [CLAIM-817](../claims.d/CLAIM-817.md), [CLAIM-830](../claims.d/CLAIM-830.md), [CLAIM-824](../claims.d/CLAIM-824.md)) equally standing.
  Separating them needs dynamics: growth rates against size, entry over
  time, a floor. That is the question's own point that a cross-section
  cannot decide it, now with a number.
- **Its limits.** One census, no time dimension and no shock; the tail is
  580 of 19,447 cities (3.0%), and it does not bear on Japan or on the
  return to prior paths.

[THEORY-2173](../theory.d/THEORY-2173.md) `bears_on` this question. Newman's review
([THEORY-2169](../theory.d/THEORY-2169.md)) calls the Yule process "the most widely accepted theory"
for city populations (p. 19), a judgement from fit and plausibility which
this datum does not support over the lognormal.
