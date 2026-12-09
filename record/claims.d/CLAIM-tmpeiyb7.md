---
status: Proposed
title: 'Against same-size member sets the block test picks out both closed modes'
statement: >-
  Read with a threshold relative to the form's alternatives, the upper
  tail of the block ratio over member sets of the form's size, the block
  test on members picks out the locked Kuramoto cluster on realized
  interaction, above every one of 2000 random sets of 156, and picks out
  the phi4 kink at every lattice spacing, by a margin over vacuum segments
  of the same length that does not shrink as the spacing goes to zero; it
  does not pick out the cluster on coupling constants
version: 1
role: thesis
warrant: demonstrated
defeated_if: >-
  A correct rerun of the computation in which random member sets of the
  cluster's size reach its ratio on the realized signed or absolute
  Jacobian in more than one draw in a hundred, or in which the ratio of
  the kink's best segment to the best vacuum segment of the same length,
  at 6 units or more, falls toward 1 as the lattice spacing halves. Not
  defeated by choosing an absolute Occam threshold, which is the other
  alternative filed with this one.
tags:
- individuation
- complex-systems
- model-comparison
date: '2026-12-09'
line:
- distributed-agency
bears_on:
- QUESTION-218
grounds:
- CASE-tmpcoxc6
- CASE-334
complements:
- CLAIM-904
summary: >-
  Alternative B of two for the threshold that [LEAD-083](../leads.d/LEAD-083.md)'s note of
  2026-11-22 left unset. Here "single out" in [CLAIM-157](CLAIM-157.md)'s `defeated_if` is
  read against the other groupings of the same size. On realized
  interaction the cluster scores 0.81 on the signed reading and 1.46 on the
  absolute one. Random sets of its size score at most 0.33 and 1.33
  (p = 0.0005 for each). Swapping even one member for a drifting
  oscillator drops the signed ratio to a median of 0.05. The kink's best
  segment beats the vacuum's of the same length by 2.4 to 2.8 at 6 units
  and 8.8 to 9.2 at 12, at every spacing. The h² fall is common to all
  segments. On this reading the test does not miss either mode, and these
  cases do not meet [CLAIM-157](CLAIM-157.md)'s `defeated_if`, except on coupling
  constants. Alternative A is [CLAIM-tmpe4geg](CLAIM-tmpe4geg.md). Which is right is the owner's
  choice. The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---
<!-- inactive-ok-file: CASE-tmpcoxc6 CLAIM-tmpe4geg — new; the study and the other alternative filed with this claim -->
<!-- inactive-ok-file: CASE-334 CLAIM-904 CLAIM-157 — Proposed; the first run, its claim, and the criterion tested -->

# CLAIM-tmpeiyb7: Against same-size member sets the block test picks out both closed modes

*Alternative B of two. Alternative A is [CLAIM-tmpe4geg](CLAIM-tmpe4geg.md).*

## The claim

[CLAIM-157](CLAIM-157.md)'s `defeated_if` names "forms that do compensate and entrain but
never clear it". Where the record's τ cannot be computed, a form can be
taken to clear the test when it scores above the groupings it competes
with: member sets of its size, or segments of its length. In
[CASE-tmpcoxc6](../cases.d/CASE-tmpcoxc6.md):

1. **The cluster** scores 0.81 on the realized signed Jacobian against
   2000 random sets of 156 (median 0.25, 99th percentile 0.31, max 0.33).
   On the absolute reading it scores 1.46 against 1.23, 1.30 and 1.33.
   Both give p = 0.0005, the smallest 2000 draws can give. It is a sharp
   local maximum: with one member swapped for a drifting oscillator the
   signed ratio has a median of 0.05, and with five, 0.09.
2. **The kink**'s best segment, over the best vacuum segment of the same
   length, scores 2.84, 2.56 and 2.39 at 6 units, and 9.15, 9.07 and 8.77
   at 12, for h = 1, 0.5 and 0.25. Every segment's ratio falls as h²,
   since ε = 1/h² for all of them. The kink's advantage over the vacuum
   does not fall.
3. **The control** scores 40 and more against random maxima of 0.66 to
   0.68.

So on realized interaction, read relative to its alternatives, the test
singles out both modes. On coupling constants it still cannot single out
the cluster, since every set of 156 scores 1.88.

## What it does not say

- **That this is [CLAIM-154](CLAIM-154.md)'s threshold.** It is a significance reading,
  not an Occam factor. It says which grouping the test prefers, not
  whether the preferred grouping earns a name.
- **That a relative threshold names a unit wherever it is applied.**
  Every system has some best grouping of each size. Under this reading
  the test always picks out something, and the reading drops the question
  of whether the gap is big enough to name it, which is what
  [CLAIM-157](CLAIM-157.md)'s point 2 asks.
- **That the cluster's membership is found without the dynamics.** The
  realized Jacobian is read off the trajectory, so the test is told about
  the locked state before it is run.
