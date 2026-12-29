---
number: 1571
status: Proposed
formerly:
- CLAIM-tmpofbt1
title: Problem-monitor silence confounds three states
short_label: "Silence is ambiguous"
statement: >-
  An organization that learns of its state only through reports of problems
  receives the same silence when nothing is wrong, when problems go
  unreported and when things are going well, so its silence is evidence of
  none of the three; telling them apart takes two remedies that neither
  substitutes for the other: a channel for positive appraisal, which
  separates going well from not, and an estimate of the reporting rate that
  does not come from the reports, which separates nothing wrong from
  unreported
version: 1
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the derivation; or a problem-only monitor whose output
  depends on something besides the number of problems and the rate at
  which they are reported, so that silence does carry information about
  positive states or about reporting; or a showing that a held entry
  already states the two-remedy result, so that this restates it.
tags:
- epistemology
- self-governance
- emotion-and-affect
date: '2026-11-28'
line:
- self-correction
- organizational-affect
- distributed-agency
works:
- organizational-origins-of-misalignment
rests_on:
- CLAIM-1489
- CLAIM-1544
complements:
- CLAIM-897
summary: >-
  The assistant's, offered at the close of the filing of the exchanges
  "Hyper Palatable Foods Explained" and "Explain Questions Answer Game"
  and filed at the owner's request on 2026-11-28 (read-and-file step 12).
  It joins the owner's E2 U8 claim that only some processes can register
  pleasantness ([CLAIM-1489](CLAIM-1489.md)) to A's E1 A16 identity that a count of
  reports cannot tell fewer problems from less reporting ([CLAIM-1544](CLAIM-1544.md)).
  Neither entry states that the two confounds are separate, or that each
  needs its own remedy. The wording is the assistant's (Claude, in this
  session); adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1489, CLAIM-897, SYNTHESIS-132, SYNTHESIS-129 — Proposed or new; the premises, a neighbour, and the accounts this joins, filed or noted in the filing of 2026-11-28 -->

# CLAIM-1571: Problem-monitor silence confounds three states

## The derivation

Take an organization whose monitor receives only reports of problems. Its
constituents detect D problems and report each with probability p, so the
monitor's expected reading is R = pD ([CLAIM-1544](CLAIM-1544.md)). By the owner's
E2 U8 ([CLAIM-1489](CLAIM-1489.md)), the monitor has no channel for a positive appraisal
P: every process can signal that something is wrong, but registering that
an encounter went well needs a process of another class, which a
problem-only monitor lacks. So R is a function of D and p alone, and P is
not an argument of it.

Silence is R = 0. That holds when D = 0, whatever p and P are, and when
p = 0, whatever D and P are. So the following give one reading:

- nothing is wrong, and nothing is going especially well (D = 0, P = 0);
- nothing is wrong, and things are going well (D = 0, P = 1);
- problems go unreported (p = 0, D > 0), whatever P is.

**Two remedies, not one.** Give the monitor a positive channel, so that it
reads (R, P). Going well now separates from not going well, but at R = 0,
D = 0 and p = 0 still give the same reading. Give it instead an estimate of
p that does not come from R (an audit, a seeded report, a measured
willingness to speak). Nothing wrong now separates from unreported, but
going well still does not separate from merely not going badly. Each remedy
removes one confound and leaves the other. Checked by enumerating the four
states with `python3 -I`: all read R = 0, and adding P leaves two classes,
not four.

## Admission

By derivation ([ADR-075](../decisions.d/ADR-075.md), step 5). The inference is valid and short, and no
held claim states its conclusion. [CLAIM-1489](CLAIM-1489.md) says a problem-only monitor
cannot characterize a pleasant stimulus. [CLAIM-1544](CLAIM-1544.md) says reports cannot
separate a change in D from a change in p. Neither says that silence is
compatible with all three states at once, or that the two confounds are
independent, so that fixing one leaves the other.

## Where it meets the record

- [CLAIM-897](CLAIM-897.md) holds the evaluative-space neutral point, both channels low,
  as "valence undefined, not neutral". This is its organizational analogue
  for the monitor. Low output on a problem-only channel is undefined as to
  the positive side, which the monitor does not have.
- A9 §7 of the exchange "Hyper Palatable Foods Explained" says "affective
  silence is not evidence of satisfaction". That filing mapped it to
  [CLAIM-361](CLAIM-361.md) and to the inverse problem of [QUESTION-063](../questions.d/QUESTION-063.md). This claim gives
  the sentence its conditions.
- It is a component for [SYNTHESIS-132](../syntheses.d/SYNTHESIS-132.md) (self-correction) and
  [SYNTHESIS-129](../syntheses.d/SYNTHESIS-129.md) (pleasantness), neither of which yet integrates it.

## What it does not say

- Not that problem-only monitoring is useless. It detects problems when
  they are reported.
- Not that positive appraisal is the only thing silence hides.
- Not which estimate of p is available in a given organization.

## Note of 2026-12-02: the exchange "Propose Executive Summaries", A16 §2

A16 §2 of the exchange "Propose Executive Summaries" (ChatGPT,
2026-11-30), drafting the line's synthesis, qualifies the second remedy.
A: "The demonstrated non-identifiability of a problem-only monitoring
channel stands. The remedy concerning an independently estimated
reporting probability needs narrowing. For exact expected reports R = pD,
a known p identifies D only where p is strictly positive. At p = 0, every
D produces the same R, and knowledge of p does not distinguish absent
problems from completely suppressed reports." And: "For finite observed
reports, a positive reporting probability does not eliminate sampling
uncertainty." Its remedy for the suppressed case: "Independent
observation of the conditions reported, or an intervention restoring a
positive reporting channel."

The assistant (Claude, in this session) checks it against the derivation
above. The derivation's states are D = 0 and (p = 0, D > 0); an estimate
of p tells them apart only in the sense that a positive estimate makes
silence mean D = 0 and a zero estimate makes silence uninformative. At
p = 0 it does not tell D = 0 from D > 0, which is what "separates nothing
wrong from unreported" was read to promise. A is right, and the point
falls under none of the claim's "What it does not say".

Proposed change, waiting on the owner: a version 2 whose statement ends
"… and an estimate of the reporting rate that does not come from the
reports, which, where that rate is positive, separates nothing wrong
from unreported, and where it is zero shows only that silence carries no
information about problems", with A's two remedies for complete
suppression added to the body. The title's result is unchanged. The line
synthesis of self-correction ([SYNTHESIS-134](../syntheses.d/SYNTHESIS-134.md)) names the qualification
under "Not stated on the record" until then.
