---
number: 1624
status: Active
formerly:
- CLAIM-tmp94qd8
title: 'Raising recognition can lower timely correction at fixed review capacity, depending on the order of review'
statement: >-
  At a fixed capacity to review, raising the rate at which an organization
  recognizes discrepancies can lower the share of all discrepancies
  corrected before they become irreversible, so legibility is not monotone
  in end-to-end corrective efficacy; in a queueing construction it does so
  under first-come review, where timely correction rises, peaks and then
  collapses as findings approach and pass capacity, and does not under
  review that passes over findings it can no longer finish in time, where
  timely correction keeps rising toward the bound set by capacity
version: 4
history:
- version: 2
  date: '2026-12-04'
  note: >-
    Joins the work rightful-power (ADR-169) at its filing, under
    ADR-104's rule: the prospectus in ChatGPT's factorization of the
    research program, pasted 2026-12-04, states its proposition (for
    rightful-power, §6, the throughput of rights). No other change.
- version: 3
  date: '2026-12-05'
  note: >-
    Flagged at the owner's direction of 2026-12-05 (ADR-171):
    novelty-unchecked: proposed for publication, and no one has
    checked whether others have written it. No other change.
- version: 4
  date: '2026-12-07'
  note: >-
    Active in the promotion review of 2026-12-07 (ADR-tmp0ao99; the
    curation entry of 2026-12-07 08:56), at the owner's word: "promote the
    652". A manuscript's argument works it in, so its wording is adopted,
    and the review found nothing on the record against holding it.
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the construction: a recomputation of the model as specified
  (Poisson discrepancies, independent recognition, one reviewer with fixed
  service time, a fixed window to irreversibility) in which the share
  corrected in time under first-come review does not fall as recognition
  rises past its peak, or in which it falls under the review that passes
  over findings it cannot finish. Evidence that real review processes are
  not first-come, or that their capacity grows with their load, would bound
  the claim's application, not defeat it.
tags:
- operations-research
- society-and-governance
- probabilistic-modeling
- novelty-unchecked
date: '2026-12-02'
line:
- distributed-agency
- rightful-power
works:
- organizational-origins-of-misalignment
- rightful-power
rests_on:
- CLAIM-523
- CLAIM-705
- CLAIM-704
corroborates:
- CLAIM-732
summary: >-
  A69 §§12.5.4 and 12.5.5 of the exchange "Branch · Branch · Propose
  Executive Summaries" (ChatGPT, 2026-11-30 to 2026-12-01): "Recognition
  can be improved while total efficacy deteriorates", with the overload
  step asserted. The thesis is A's; the queueing run, and the finding
  that the effect depends on the order of review, are the assistant's
  (Claude, in this session). The wording of the thesis is A's (ChatGPT, at
  A69 of the exchange "Branch · Branch · Propose Executive Summaries");
  adopting it is the owner's call.
---
<!-- inactive-ok-file: CLAIM-705 CLAIM-704 CLAIM-732 CASE-316 — Proposed; the overload and scheduling results it rests on, the six-stage claim it gives an instance to, and the speed run beside it -->

# CLAIM-1624: Raising recognition can lower timely correction at fixed review capacity, depending on the order of review

## The claim

A69 §12.5.4 decomposes the efficacy of a correction pathway, with L the
recognition of a discrepancy, V the uptake of its warrant and C the
realization of the correction: Pr(L ∩ V ∩ C) = Pr(L) Pr(V | L)
Pr(C | L, V). "This is a probability decomposition, not an assumption that
the stages are independent." §12.5.5:

> Suppose an organization doubles its ability to identify valid objections.
>
> The resulting findings exceed the capacity of its review mechanism.
>
> The time required for adjudication increases.
>
> More disputed operations become irreversible before review concludes.
>
> The organization can improve one component of efficacy while worsening
> another.

The overload step is asserted. It is [CLAIM-705](CLAIM-705.md)'s: if valid challenges
arrive at rate λ and are resolved at rate μ < λ, at most μ/λ can be resolved
in time, and under first-come review none filed after a finite time is.
Raising Pr(L) raises λ; Pr(C | L, V) falls. Whether the product falls
depends on how fast, and [CLAIM-704](CLAIM-704.md) says that turns on the order of review.

## The run

Discrepancies arrive at rate D = 1; each is recognized with probability p,
so findings arrive at λ = pD; one reviewer takes s = 1/μ = 2 per finding;
a finding is irreversible F = 5 after it arrives. V is taken as 1. The
measure is the share of all discrepancies corrected in time, over a horizon
T = 20,000, mean of ten seeds. Run with python3 -I on 2026-12-02:

```python
import random, statistics

def run(p, D, mu, F, T, order, seed):
    rng = random.Random(seed); s = 1.0 / mu; t = 0.0; arrivals = []
    while True:
        t += rng.expovariate(D)
        if t > T: break
        arrivals.append(t)
    findings = [a for a in arrivals if rng.random() < p]
    free = 0.0; timely = 0
    for a in findings:
        start = max(free, a)
        if order == "skip" and start + s > a + F:
            continue          # pass over a finding that cannot finish in time
        free = start + s
        if free <= a + F:
            timely += 1
    return timely / max(1, len(arrivals))

for p in [0.2, 0.3, 0.4, 0.45, 0.5, 0.55, 0.6, 0.8, 1.0]:
    print(p, *(round(statistics.mean(run(p, 1.0, 0.5, 5.0, 20000.0, o, sd)
                                     for sd in range(10)), 4)
               for o in ("fcfs", "skip")))
```

| p (= λ) | first-come | pass over late | bound min(p, μ/D) |
|---|---|---|---|
| 0.2 | 0.1897 | 0.1939 | 0.2000 |
| 0.3 | 0.2470 | 0.2764 | 0.3000 |
| 0.4 | 0.2191 | 0.3429 | 0.4000 |
| 0.45 | 0.1431 | 0.3692 | 0.4500 |
| 0.5 | 0.0109 | 0.3923 | 0.5000 |
| 0.55 | 0.0008 | 0.4119 | 0.5000 |
| 0.6 | 0.0006 | 0.4277 | 0.5000 |
| 0.8 | 0.0002 | 0.4674 | 0.5000 |
| 1.0 | 0.0002 | 0.4855 | 0.5000 |

Under first-come review at p = 0.8, the share falls with the horizon:
0.0217 at T = 200, 0.0029 at T = 2,000, 0.0002 at T = 20,000, as
[CLAIM-705](CLAIM-705.md)'s "none filed after a finite time" requires.

What it shows:
- **Under first-come review, raising recognition lowers timely
  correction.** The share peaks near p = 0.3 (0.247) and falls *before*
  capacity is reached: 0.219 at p = 0.4 and 0.143 at p = 0.45, where
  λ < μ. With a tight window, queueing delay alone makes findings late.
  Past capacity (p ≥ 0.5) it collapses toward zero. Doubling recognition
  from 0.3 to 0.6 takes the share corrected in time from 0.247 to 0.0006.
  So the number corrected falls, not only the share of findings.
- **Under review that passes over findings it can no longer finish,
  raising recognition does not lower it** in this run: 0.194 to 0.486,
  rising toward μ/D = 0.5. That is [CLAIM-704](CLAIM-704.md)'s order. The share of
  *findings* corrected still falls, as μ/λ, but no discrepancy that would
  have been corrected is lost by recognizing more.

So A's thesis holds as a possibility, and the run names its condition: the
deterioration is a property of the review order at fixed capacity, not of
recognition. Legibility is not monotone in efficacy where review is
first-come; a deadline-aware order removes the reversal and leaves only the
cap.

## How it sits with the record

- [CLAIM-523](CLAIM-523.md) (Active): legibility, volitional efficacy and correctability are
  separate achievements; this is the first raising load on the third.
- [CLAIM-732](CLAIM-732.md) says the six stages of an objection compose by the chain rule
  and "a reform that raises one stage's success can lower the whole". Its
  note of 2026-11-18 says the record holds no instance. This run is a
  constructed one, with a mechanism, not an observed reform.
- [CASE-316](../cases.d/CASE-316.md) is the neighbour: oversight held, the acting institution's speed
  raised, the share stopped in time fell from 0.99 to 0.40. There the
  volume to review rose with speed; here it rises with recognition.

## What it does not say

That recognition should be held down. The remedy the run points to is the
order of review, or capacity, or class repair (a rule fix that resolves
several findings at once, which raises the cap; [CLAIM-1638](CLAIM-1638.md)).
