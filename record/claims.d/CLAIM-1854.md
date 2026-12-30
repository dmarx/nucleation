---
number: 1854
status: Proposed
formerly:
- CLAIM-tmpmgmr0
title: 'With the data and the estimator fixed, changing the estimand changes the order of the optimal kernel bandwidth'
short_label: "Estimand sets bandwidth"
statement: >-
  For a kernel estimate with a second-order kernel under integrated
  squared error, the optimal bandwidth for the density is of order
  n^(−1/5) and for its r-th derivative of order n^(−1/(2r+5)), so on the
  same observations, with the same kernel family, the best smoothing
  for one question is too fine for another; no bandwidth is best for
  every estimand, and the ordering of bandwidths by quality is relative
  to the question asked
version: 1
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the asymptotics: a smooth density and a second-order
  kernel for which the MISE-optimal bandwidth for the r-th derivative is
  not of order n^(−1/(2r+5)); or one bandwidth sequence that is
  rate-optimal at once for the density and its first derivative.
tags:
- mathematical-statistics
- representation-learning
date: '2026-12-05'
line:
- formal-apparatus
- learned-structure
corroborates:
- CLAIM-455
bears_on:
- QUESTION-217
summary: >-
  A8 §2 of the exchange "Universal Memory Schema Argument" (ChatGPT,
  2026-12-05): the AMISE-optimal bandwidth, and its order for derivative
  estimation, which A calls "an especially clean mathematical analogue of
  task-relative tokenization". The assistant checked the orders by
  exact MISE for a Gaussian kernel and a normal density. The wording is
  A's (ChatGPT, at A8 of the exchange "Universal Memory Schema
  Argument"); adopting it is the owner's call.
---

# CLAIM-1854: With the data and the estimator fixed, changing the estimand changes the order of the optimal kernel bandwidth

## The result

A8 §2: for a second-order kernel,
AMISE(h) = R(K)/(nh) + (h⁴/4) μ₂(K)² R(f''), so
h* = [R(K)/(nμ₂(K)²R(f''))]^(1/5). This bandwidth is optimal "for
**estimating the density itself under a particular loss function**". For
the r-th derivative, "the usual asymptotic bandwidth scales as
h_r* ≍ n^(−1/(2r+5))": n^(−1/5), n^(−1/7) and n^(−1/9) for the density
and its first and second derivatives. "**The underlying observations
remain unchanged. The computational consumer can remain unchanged.
Merely changing the question changes the asymptotically optimal
representational resolution.**"

## The check

The exact MISE of a Gaussian-kernel estimate of f^(r), for f = N(0, 1),
by Parseval:
MISE_r(h) = (1/2π) ∫ ω^(2r) [ (1/n) K̂_h(ω)² (1 − φ̂(ω)²) + (K̂_h(ω) − 1)² φ̂(ω)² ] dω,
with φ̂(ω) = e^(−ω²/2) and K̂_h(ω) = e^(−h²ω²/2). Minimized over h at
n = 10³ … 10⁷. Run with python3 -I on 2026-12-05:

```python
import numpy as np
w = np.linspace(-60, 60, 120001); dw = w[1]-w[0]
phi = np.exp(-w**2/2)
def mise(h, n, r):
    K = np.exp(-h**2*w**2/2)
    return (w**(2*r)*((K**2)*(1-phi**2)/n + (K-1)**2*phi**2)).sum()*dw/(2*np.pi)
hs = np.exp(np.linspace(np.log(0.005), np.log(2.0), 1500))
ns = [1e3, 1e4, 1e5, 1e6, 1e7]
for r in (0, 1, 2):
    hstar = [hs[int(np.argmin([mise(h, n, r) for h in hs]))] for n in ns]
    print(r, hstar, np.polyfit(np.log(ns), np.log(hstar), 1)[0], -1/(2*r+5))
```

| estimand | h* at n = 10³, 10⁴, 10⁵, 10⁶, 10⁷ | fitted slope | −1/(2r+5) |
|---|---|---|---|
| f | 0.272, 0.170, 0.106, 0.067, 0.042 | −0.203 | −0.200 |
| f' | 0.379, 0.267, 0.189, 0.136, 0.097 | −0.148 | −0.143 |
| f'' | 0.471, 0.353, 0.269, 0.206, 0.158 | −0.118 | −0.111 |

The fitted slopes approach the asymptotic orders from slightly
steeper. At n = 10⁵ the best bandwidth for the first derivative is
about 1.8 times the best for the density, and for the second derivative
about 2.5 times.

## Where it stands

- It is independent evidence for [CLAIM-455](CLAIM-455.md), that legibility regimes are
  ordered only per task: here the regimes are bandwidths, and the order
  of their quality turns with the estimand, for an observer with nothing
  bounded but its sample.
- It bears on [QUESTION-217](../questions.d/QUESTION-217.md). With a Gaussian kernel the coarser estimate
  is the finer one smoothed further, since Gaussian smoothing is a
  semigroup, so bandwidths are ordered by refinement. Their order of
  relevance is not monotone in that order and turns with the estimand.
  For other kernels the coarser estimate is not a function of the finer,
  and the refinement order fails. That condition is the assistant's
  addition.
