---
number: 1771
status: Proposed
formerly:
- CLAIM-tmpkaexo
title: 'An important contribution of intelligence is anticipating where developmental returns increase, so that a locally attractive acquisition is worse than an investment in enabling organization'
short_label: "Foresee rising returns"
statement: >-
  Because acquiring one capability can raise the marginal value of
  acquiring another, contrary to the diminishing returns under which
  greedy acquisition performs well, intellectual development is full of
  complementarities (notation, instruments, libraries, distinctions,
  infrastructure), and an important contribution of intelligence is
  anticipating regions of increasing developmental returns, where
  acquisitions that pay little now are better than ones that pay more
role: thesis
warrant: interpretive
defeated_if: >-
  Evidence that in the developmental settings at issue acquisition values
  are close to adaptive submodular, so that greedy one-step valuation is
  near-optimal and anticipation adds little; or learners judged
  intelligent who do no better than greedy acquirers on complementary
  acquisition tasks.
version: 1
tags:
- learning-theory
- cognition
date: '2026-12-04'
line:
- learning-and-inquiry
rests_on:
- CLAIM-1370
- CLAIM-756
bears_on:
- QUESTION-558
summary: >-
  A's, from §4 of the second turn of the exchange on developmental active
  learning the owner pasted on 2026-12-04, which "extends the logic
  already present in [CLAIM-572](CLAIM-572.md) and [CLAIM-756](CLAIM-756.md)". A's example is a notation
  that pays only with a method. The assistant's [CLAIM-1758](CLAIM-1758.md) gives it a
  bound: where returns diminish, foresight adds at most a factor of about
  1.58 over one-step valuation. A cites adaptive submodularity (THEORY-2455) as giving "precise conditions under which developmental
  complementarities defeat greedy acquisition". It gives sufficient
  conditions for greedy to succeed and worst-case hardness without them,
  not that. The wording is A's; adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations THEORY-2045, THEORY-2455 — Proposed, Rejected or new; entries this filing cites as open -->
<!-- pattern-ok-file: retired-citations CLAIM-1758 — Proposed, Unfetched or new; entries this one is set against or built from -->

# CLAIM-1771: An important contribution of intelligence is anticipating where developmental returns increase, so that a locally attractive acquisition is worse than an investment in enabling organization

## The claim

For a set utility F with F({B}) − F(∅) = 1 and F({A, B}) − F({A}) = 1 + s,
any s > 0 violates diminishing returns. Development is full of such
complementarities, and intelligence is anticipating them.

## Where the record holds it

- [CLAIM-1370](CLAIM-1370.md): an optimizer adding one capacity at a time by its marginal
  effect neglects capacities needed together.
- [CLAIM-756](CLAIM-756.md): an acquisition valued by what it does to later ones.
- [THEORY-2045](../theory.d/THEORY-2045.md): greedy guarantees hold only for submodular objectives.
- [CASE-295](../cases.d/CASE-295.md): a two-step acquisition with this shape.

The claim's new step is to locate intelligence's contribution there. [CLAIM-1758](CLAIM-1758.md)
gives that step a bound.

## A correction

A writes that adaptive submodularity gives "precise conditions under which
developmental complementarities defeat greedy acquisition". The reading
([THEORY-2455](../theory.d/THEORY-2455.md)) gives sufficient conditions for greedy to succeed, and
worst-case hardness without them. It does not characterize when a given
complementarity defeats greedy. Its own synergies are informational, with
linear objectives.
