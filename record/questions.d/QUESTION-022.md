---
number: 22
status: Open
formerly:
- QUESTION-tmpuc1dc
title: 'Beyond restriction-compatible kernels and kernels induced by one global kernel, which stochastic transports carry compatible empirical models to compatible ones and preserve global extendability: which conditions are necessary, and what does a transport that changes the cover do?'
short_label: "Which transports cohere?"
version: 3
history:
- version: 2
  date: '2026-10-21'
  note: >-
    Split under ADR-049. Whether restriction-compatible kernels preserve
    overlap consistency, and kernels from one global kernel preserve
    global extendability, is QUESTION-240, Answered by CLAIM-121 and
    CLAIM-070. This question is reworded to what is left: necessary
    conditions, and transports that change the cover. Version 1's title
    was 'Which stochastic transports carry compatible empirical models to
    compatible ones, and which preserve global extendability?'
- version: 3
  date: '2026-11-11'
  note: >-
    "Where it stands" called CLAIM-125 Proposed; it was promoted on
    2026-10-29. No other change.
tags:
- contextuality
- mathematics
date: '2026-10-08'
line: pragmatic-transport
refines:
- QUESTION-002
summary: >-
  The first of the crystallized argument's five central mathematical
  questions (A110 §IX). Propositions 1 and 2 give sufficient conditions,
  and that part is [QUESTION-240](QUESTION-240.md), Answered. Necessary conditions, and
  transports that change the cover, are open.
---
<!-- pattern-ok-file: retired-citations CLAIM-100 — Superseded; open, and cited as open: the claim, argument or reading is under test, not settled -->

# QUESTION-022: Beyond restriction-compatible kernels and kernels induced by one global kernel, which stochastic transports carry compatible empirical models to compatible ones and preserve global extendability: which conditions are necessary, and what does a transport that changes the cover do?

## Why it is a question

A110 §IX, "Five central mathematical questions", the first: characterize the
stochastic maps that carry compatible models to compatible ones. "A starting
result is that restriction-compatible stochastic maps preserve overlap
consistency. When the local maps arise from a common global stochastic kernel,
they also preserve global extendability under the appropriate correspondence
conditions."

## Where it stands

Those starting results are the manuscript's Propositions 1 and 2 ([CLAIM-121](../claims.d/CLAIM-121.md),
[CLAIM-070](../claims.d/CLAIM-070.md)), both sufficient conditions. C7's Appendix A: "The theorem therefore
identifies a sufficient preservation class and a clear empirical target: measure
departures from this class rather than treating arbitrary changes of measurement
cover as intrinsic contextuality." The cover-changing case was posed as [CLAIM-100](../claims.d/CLAIM-100.md), now
superseded by [CLAIM-125](../claims.d/CLAIM-125.md) (Active since 2026-10-29). None of the
five questions appears in the manuscript, which has no section of open
problems.

**Split, 2026-10-21 ([ADR-049](../decisions.d/ADR-049.md)).** Propositions 1 and 2 answer whether
their two classes preserve, and that is [QUESTION-240](QUESTION-240.md), Answered. This
question keeps what they leave: whether either condition is necessary,
whether other classes preserve, and transports that change the cover.
