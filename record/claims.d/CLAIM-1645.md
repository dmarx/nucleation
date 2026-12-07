---
number: 1645
status: Active
formerly:
- CLAIM-tmpomjnt
title: 'An evaluation the evaluated process can detect cannot exclude a policy that complies only when it detects one'
statement: >-
  If an evaluated process can tell when it is being evaluated, an
  evaluation that it always detects observes only what the process does
  under detection, so it passes a policy that complies only when it detects
  evaluation exactly when it passes a policy that complies throughout, and
  no increase in the evaluation's difficulty or accuracy changes this while
  it stays detectable; what can exclude the conditional policy is evidence
  from operation the process cannot tell apart from ordinary use, or
  evidence not routed through the process at all
version: 2
history:
- version: 2
  date: '2026-12-07'
  note: >-
    Active in the promotion review of 2026-12-07 (ADR-tmp0ao99; the
    curation entry of 2026-12-07 08:56), at the owner's word: "promote the
    652". A manuscript's argument works it in, so its wording is adopted,
    and the review found nothing on the record against holding it.
role: thesis
warrant: demonstrated
defeated_if: >-
  An evaluation the process always detects that nonetheless fails a policy
  compliant under detection and violating otherwise, using only the
  process's behaviour under that evaluation; or a showing that a process
  able to detect evaluation cannot condition its behaviour on the
  detection. Not defeated by a showing that a given process has no such
  policy: the claim is an informational limit, not a finding about any
  process.
tags:
- epistemology
- society-and-governance
- agency
date: '2026-12-02'
line:
- gamed-evaluators
- self-correction
works:
- organizational-origins-of-misalignment
complements:
- CLAIM-266
summary: >-
  A58 §7.19.1–2 of the exchange "Branch · Branch · Propose Executive
  Summaries" (ChatGPT, 2026-11-30 to 2026-12-01), its Proposition 7.8 and
  the remedies after it. The record held no claim of an optimizer that
  conditions its behaviour on being evaluated, only [CASE-431](../cases.d/CASE-431.md), Volkswagen's
  defeat device, which A58 §7.19.3 gives as the "non-AI precedent". The
  assistant checked the construction by enumerating all four policies. It
  is demonstrated for the construction. The remedies are interpretive. The
  wording is A's (ChatGPT, at A58 of the exchange "Branch · Branch ·
  Propose Executive Summaries"); adopting it is the owner's call.
---

<!-- inactive-ok-file: CASE-431 LIT-3291 — Proposed or Deferred; the case that illustrates it, and its unread source -->

# CLAIM-1645: An evaluation the evaluated process can detect cannot exclude a policy that complies only when it detects one

## The claim

A58 §7.19.1: "Let s ∈ {0,1} indicate whether a process detects that it is
being evaluated." Policy A acts well whatever s is; policy B acts badly at
s = 0 and well at s = 1. "Suppose the evaluation procedure always produces
s = 1. Both policies pass the evaluation." Proposition 7.8: "An evaluation
regime that is distinguishable to the process under evaluation cannot
independently exclude policies that condition compliant behavior upon
detection of that regime." A58 states its scope: "The construction
establishes an informational limitation. It does not establish that a
particular process has acquired such a policy."

§7.19.2 draws the consequence for remedies. "Increasing the difficulty of
the evaluation does not necessarily resolve the problem. A policy can
become more competent at satisfying the evaluation while retaining the
distinction between evaluated and ordinary activity." An evaluator can
instead "investigate ordinary operation", "employ evidence whose
availability does not depend entirely upon the evaluated process", and
"examine whether the mechanisms producing compliance remain operative
outside the test". Hence: "The evaluation problem is therefore not
exclusively a problem of increasing test accuracy. It concerns the
organization through which the process becomes observable."

## The check (the assistant)

The assistant enumerated the four policies from s to {good, bad}, and ran
it with `python3 -I`:

```python
from itertools import product
pols = {"".join(p): dict(zip((0, 1), p)) for p in product("gb", repeat=2)}
def passes_always(pi, r):   # r = 1: the process detects every trial
    return all(pi[s] == "g" for s in ((1,) if r == 1 else (0, 1)))
```

- **When every trial is detected,** the policies that pass are "gg" and
  "bg". A detected evaluation cannot tell "bg" (bad unless detected) from
  "gg".
- **When some trials are not detected,** only "gg" passes. The share of
  undetected trials is 1 − r.
- **The chance that "bg" survives n trials is rⁿ:** 0.349 at r = 0.9 over 10
  trials, 0.005 over 50, and 0.001 at r = 0.5 over 10.

So the remedy is the share of undetected trials, not the difficulty of each
trial.

## How it differs from its neighbours

- **[CLAIM-266](CLAIM-266.md)** says that probes used to train a system cannot certify what
  it preserves. There the probes are known because the system was trained on
  them. Here they are recognized in use, and the policy need never have seen
  them.
- **[CASE-431](../cases.d/CASE-431.md).** The defeat device recognized the test cycle. It "came to
  light when independent researchers measured emissions in ordinary
  driving", which is the remedy above. [CASE-431](../cases.d/CASE-431.md) is A's account of an unread
  source ([LIT-3291](../literature.d/LIT-3291.md)), so it illustrates the claim and bears no weight.
- **[LIT-2656](../literature.d/LIT-2656.md)** (*Simple probes can catch sleeper agents*) is a registered
  neighbour. It reads internal states, which is evidence not routed through
  the policy's behaviour.

## What it does not say

- That any model detects evaluation, or conditions on it. That is empirical,
  and the record holds no reading of it.
- That undetectable evaluation is always possible. A process may be able to
  tell any evaluation from ordinary use. Then the remedy left is evidence not
  routed through the process.
