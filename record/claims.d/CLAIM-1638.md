---
number: 1638
status: Active
formerly:
- CLAIM-tmpj6rbi
title: 'Class repair lifts the overload ceiling from μ/λ to min(1, kμ/λ)'
statement: >-
  Where valid challenges arrive at rate λ, review resolves them at rate μ <
  λ, and a review of a challenge that stems from a defective rule can
  correct that rule and resolve up to k pending challenges of its class,
  the share of challenges that can be resolved in time rises from μ/λ to
  min(1, kμ/λ) when every challenge is of the class, and to at most
  min(1, q + μ/λ − q/k) (or kμ/λ, if qλ/k > μ) when a share q is; the
  ceiling is reached only if class reviews wait for full batches, so
  identifying the class pays as a change of corrective organization, and
  it pays in proportion to the share of challenges the class generates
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
  An error in the bound or the run: an order of review, in the model as
  stated, under which the long-run share of challenges resolved within
  their window exceeds the ceiling by more than sampling error; or, for
  q = 1 and kμ < λ, a share resolved in time materially below kμ/λ under
  newest-first review, so that the ceiling is not attained. A model in
  which a rule fix also stops future challenges from arising is not a
  defeater; it is outside the claim, and stronger.
tags:
- operations-research
- society-and-governance
- individuation
date: '2026-12-02'
line:
- distributed-agency
- rightful-power
works:
- organizational-origins-of-misalignment
rests_on:
- CLAIM-705
complements:
- CLAIM-704
corroborates:
- CLAIM-1600
grounds:
- LIT-2719
summary: >-
  A56 §6.12.6 of the exchange "Branch · Branch · Propose Executive
  Summaries" (ChatGPT, 2026-11-30 to 2026-12-01) sketches it in words:
  "An appropriately authorized correction to the governing rule can
  prevent or remedy a much larger collection of errors." The audit of
  that turn derived min(1, kμ/λ) from [CLAIM-705](CLAIM-705.md)'s ceiling; the run here
  checks it and finds that it holds as stated only when every challenge
  is of the class, and gives the ceiling for a share q and the order that
  attains it. It is the first instance for [LEAD-342](../leads.d/LEAD-342.md). The wording is
  the assistant's (Claude, in this session); adopting it is the owner's
  call.
---
<!-- inactive-ok-file: CLAIM-705 CLAIM-704 — Proposed; the overload ceiling and its scheduling result, cited with their standing -->

# CLAIM-1638: Class repair lifts the overload ceiling from μ/λ to min(1, kμ/λ)

## The claim

A56 §6.12.6 (ChatGPT): "Suppose an automated eligibility system
incorrectly classifies members of a particular category because of one
defective rule. Individual review can correct one decision at a time. An
appropriately authorized correction to the governing rule can prevent or
remedy a much larger collection of errors." And: "The individuation of the
persistent obstruction changes the organization of corrective work. It can
create a new corrective capability rather than merely increasing the
resources devoted to an existing procedure." A cites Citron ([LIT-2719](../literature.d/LIT-2719.md)),
whom [CLAIM-705](CLAIM-705.md)'s note of 2026-11-16 already reads as its limit for
rule-level errors: "one discovered distortion, once fixed, 'would avoid
errors in thousands of other cases'". A gives no model.

**The bound.** [CLAIM-705](CLAIM-705.md)'s setting: challenges arrive at rate λ, review
resolves them at rate μ < λ, each must be resolved within a window F. A
share q of challenges stems from one defective rule (the class). Reviewing
a class challenge corrects the rule and resolves up to k pending class
challenges; any other review resolves one. Over a long horizon, with x_c
and x_i the rates of class and other resolutions, review capacity gives
x_c/k + x_i ≤ μ, and arrivals give x_c ≤ qλ, x_i ≤ (1 − q)λ. Maximizing
x_c + x_i spends capacity on full class batches first, so the share
resolved, and hence the share resolved in time, is at most

- min(1, q + μ/λ − q/k) if qλ/k ≤ μ, and kμ/λ otherwise;
- min(1, kμ/λ) when q = 1, the audit's form;
- μ/λ when k = 1 or q = 0, [CLAIM-705](CLAIM-705.md)'s ceiling.

## The run

Run with python3 -I on 2026-12-02 (the assistant's, in this session).
Poisson arrivals, one reviewer with fixed review time 1/μ, λ = 10, μ = 4,
F = 5, horizon 4000, coverage counted over filings in the middle 80% of
the horizon. Four orders: class-blind newest-first (dropping cases whose
window can no longer be met); class-first (always the newest class case
if any); full-batch (a class review only once k class cases are pending,
else the newest other case); first-come.

```
lam=10.0, mu=4.0, F=5.0; coverage = share of mid-horizon filings resolved within F
 q    k   ceiling  class-blind  class-first  full-batch  first-come
 1    1   0.400    0.405        0.405        0.405       0.000
 1    2   0.800    0.805        0.805        0.805       0.000
 1    3   1.000    0.996        0.996        0.996       1.000
 1    5   1.000    1.000        1.000        1.000       1.000
 0.5  3   0.733    0.690        0.612        0.737       0.000
 0.5  10  0.850    0.713        0.617        0.845       0.000
 0.2  5   0.560    0.521        0.448        0.563       0.000
 0    5   0.400    0.405        0.405        0.405       0.000
seeds 2-4, q=1, k=2 class-first: [0.8, 0.793, 0.806]
```

- **q = 1 (every challenge of the class):** coverage meets min(1, kμ/λ):
  0.405 at k = 1, 0.805 at k = 2, about 1 from k = 3 (kμ ≥ λ). Seeds 2 to 4
  at k = 2 give 0.800, 0.793, 0.806. The excess over the ceiling (0.005) is
  sampling.
- **0 < q < 1:** min(1, kμ/λ) overstates the gain. At q = 0.5, k = 10 it
  would be 1; the ceiling is 0.850, and full-batch review reaches 0.845.
  Class-blind review gets 0.713; serving any class case first gets less
  still (0.617), since it spends reviews on batches of one or two.
- **The controls.** k = 1 and q = 0 return [CLAIM-705](CLAIM-705.md)'s μ/λ = 0.4. First-come
  review under overload resolves none in time, which is [CLAIM-704](CLAIM-704.md)'s result
  carried over to batches; with kμ ≥ λ the queue is stable and first-come
  is as good as any.

The script:

```python
# F12: class repair under overload. Valid challenges arrive (Poisson, rate lam); a fraction q
# share one defective rule (the class); one reviewer, deterministic review time s = 1/mu.
# Per-instance review resolves one case per review. A class repair resolves, per review of a
# class case, up to k pending same-class cases. A case counts as timely if resolved within F
# of filing. Ceiling (an LP: maximize x_c + x_i s.t. x_c/k + x_i <= mu, x_c <= q lam,
# x_i <= (1-q) lam, divided by lam): if q lam/k <= mu, min(1, q + mu/lam - q/k); else k mu/lam.
# q = 1 gives min(1, k mu/lam); k = 1 or q = 0 gives CLAIM-705's mu/lam. Attaining it with
# 0 < q < 1 needs class reviews kept to full batches of k; serving any class case first, or a
# class-blind order, gets less.
import random, collections

def sim(lam, mu, F, k, q, order, T=4000.0, seed=1):
    rng = random.Random(seed)
    s = 1.0/mu
    arr = []; t = 0.0
    while True:
        t += rng.expovariate(lam)
        if t > T: break
        arr.append((t, rng.random() < q))
    pend = collections.deque(); i = 0; now = 0.0; timely = 0
    filed_in = lambda a: 0.1*T <= a <= 0.9*T  # count only mid-horizon filings
    denom = sum(1 for a, _ in arr if filed_in(a))
    while now < T:
        while i < len(arr) and arr[i][0] <= now:
            pend.append(arr[i]); i += 1
        if order == 'newest':  # drop cases that can no longer be met, serve newest
            pend = collections.deque(p for p in pend if p[0] + F >= now + s)
        if not pend:
            now = arr[i][0] if i < len(arr) else T; continue
        if order in ('classfirst', 'fullbatch'):
            pend = collections.deque(p for p in pend if p[0] + F >= now + s)
            if not pend:
                now = arr[i][0] if i < len(arr) else T; continue
            cls = [p for p in pend if p[1]]
            idio = [p for p in pend if not p[1]]
            if order == 'fullbatch' and len(cls) < k and idio:
                head = idio[-1]   # wait for a full batch of k class cases
            else:
                head = cls[-1] if cls else pend[-1]
            pend.remove(head)
        else:
            head = pend.pop() if order == 'newest' else pend.popleft()
        done = now + s
        batch = [head]
        if head[1] and k > 1:  # class repair: resolve up to k-1 further pending class cases
            others = [p for p in pend if p[1]]
            if order in ('newest','classfirst','fullbatch'): others = others[::-1]
            take = others[:k-1]
            for p in take: pend.remove(p)
            batch += take
        for a, _ in batch:
            if filed_in(a) and done - a <= F: timely += 1
        now = done
    return timely/denom

def ceiling(lam, mu, k, q):
    return min(1.0, q + mu/lam - q/k) if q*lam/k <= mu else k*mu/lam

lam, mu, F = 10.0, 4.0, 5.0
print(f"lam={lam}, mu={mu}, F={F}; coverage = share of mid-horizon filings resolved within F")
print(" q    k   ceiling  class-blind  class-first  full-batch  first-come")
for q, k in [(1,1),(1,2),(1,3),(1,5),(0.5,3),(0.5,10),(0.2,5),(0,5)]:
    c = ceiling(lam, mu, k, q)
    n = sim(lam, mu, F, k, q, 'newest'); cf = sim(lam, mu, F, k, q, 'classfirst'); fb = sim(lam, mu, F, k, q, 'fullbatch'); f = sim(lam, mu, F, k, q, 'fifo')
    print(f" {q:<4} {k:<3} {c:.3f}    {n:.3f}        {cf:.3f}        {fb:.3f}       {f:.3f}")
print("seeds 2-4, q=1, k=2 class-first:", [round(sim(lam, mu, F, 2, 1, 'classfirst', seed=sd), 3) for sd in (2,3,4)])
```

## Where it sits

- **[CLAIM-705](CLAIM-705.md)** (Proposed) bounds a corrective process that resolves one
  challenge per review. This claim rests on it and lifts its "whatever the
  order of review" ceiling for the case Citron raises. [CLAIM-704](CLAIM-704.md)'s
  assumptions exclude it in words ("no correction to a rule or to code
  resolves many at once"); this is that case modelled.
- **[CLAIM-1600](CLAIM-1600.md)**, clause 3: identifying the generating relation
  "supports predictions, explanations or interventions that treating each
  manifestation independently would obscure". Here the gain is exact, and
  it has two conditions the clause does not state: the gain scales with
  the share q the relation generates, and it is reached only if review is
  reorganized around the class (full batches). Knowing the class and
  still reviewing class-blind gets part of it.
- **[LEAD-342](../leads.d/LEAD-342.md)** asks for this comparison in general; this is its first
  instance, at no inference cost (the class is known).

## What it does not say

- **Not the cost of finding the class.** The run assumes the class is
  known. [LEAD-342](../leads.d/LEAD-342.md)'s caution holds: the cost of inferring the
  generating relation must be charged against the same budget.
- **Not that a rule fix only clears a backlog.** A says the correction
  "can prevent or remedy". A fix that stops the defective rule from
  producing further errors removes arrivals as well, which is stronger
  and outside this model.
- **Not that the rule fix is authorized.** A's "appropriately authorized"
  matters: a reviewer who may decide a case may not have the authority to
  change the rule, and that is a question of jurisdiction, not
  throughput.
