---
number: 1850
status: Proposed
formerly:
- CLAIM-tmp3zm3u
title: 'The optimal histogram bin width moves with the sample size even when the target density and the loss are fixed'
statement: >-
  For a regular histogram estimating a smooth density under integrated
  squared error, the asymptotic mean integrated squared error is
  1/(nh) + h²R(f')/12, minimized at h* = (6/(nR(f')))^(1/3), so with the
  target density and the loss fixed the optimal bin width still shrinks
  as n^(−1/3) as observations accrue: the best granularity of a
  representation changes during learning without any change in what is
  represented or in how the representation is judged
version: 1
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the derivation: a smooth density with R(f') finite and
  positive whose exact MISE-optimal regular bin width does not approach
  (6/(nR(f')))^(1/3) as n grows.
tags:
- mathematical-statistics
- learning-theory
date: '2026-12-05'
line:
- formal-apparatus
- learned-structure
complements:
- CLAIM-825
bears_on:
- QUESTION-374
- QUESTION-583
grounds:
- LIT-3590
- THEORY-2515
summary: >-
  A8 §1 of the exchange "Universal Memory Schema Argument" (ChatGPT,
  2026-12-05), after Scott (1979): the AMISE of a regular histogram and
  its minimizer, which A calls "a classical statistical precedent for our
  developmental argument". The assistant checked the formula against the
  exact MISE for the standard normal. The wording is A's (ChatGPT, at A8
  of the exchange "Universal Memory Schema Argument"); adopting it is the
  owner's call.
---
<!-- inactive-ok-file: CLAIM-825 CLAIM-1639 — Proposed; the record's parallel for effective dimension, and the claim this one does not reach -->

# CLAIM-1850: The optimal histogram bin width moves with the sample size even when the target density and the loss are fixed

## The result

A8 §1:
AMISE(h) = 1/(nh) + (h²/12) R(f'), with R(f') = ∫ f'(x)² dx,
and minimizing gives h* = (6/(nR(f')))^(1/3). "The optimal bin width
depends on both the amount of available data and the roughness of the
underlying density." A draws three consequences: the optimal granularity
depends on the structure represented, on the resources available to
estimate it, and "It changes as additional observations become
available". So "Even with a fixed target distribution and fixed
evaluative objective, the optimal organization can change during
learning."

## The check

The exact MISE of a regular histogram with bin probabilities p_k is
Σ p_k(1 − p_k)/(nh) + ∫f² − Σ p_k²/h. For f = N(0, 1),
R(f') = 1/(4√π). Minimized over h on a grid. Run with python3 -I on
2026-12-05:

```python
import numpy as np
from math import erf, sqrt, pi
Phi = np.vectorize(lambda x: 0.5*(1+erf(x/sqrt(2))))
Rf2 = 1/(4*sqrt(pi)); intf2 = 1/(2*sqrt(pi))
def mise(h, n):
    edges = np.arange(-12, 12+h, h)
    p = np.diff(Phi(edges))
    return np.sum(p*(1-p))/(n*h) + intf2 - np.sum(p**2)/h
hs = np.linspace(0.02, 1.5, 3000)
for n in (100, 1000, 10000, 100000):
    hstar = hs[int(np.argmin([mise(h, n) for h in hs]))]
    print(n, hstar, (6/(n*Rf2))**(1/3))
```

| n | exact argmin h | (6/(nR(f')))^(1/3) |
|---|---|---|
| 100 | 0.7642 | 0.7521 |
| 1,000 | 0.3502 | 0.3491 |
| 10,000 | 0.1621 | 0.1620 |
| 100,000 | 0.0753 | 0.0752 |

The formula is right, and the optimum moves by a factor of about ten
over three decades of n, as n^(−1/3) says.

## Where it stands

- [CLAIM-825](CLAIM-825.md) holds the same pattern for effective dimension: more data
  resolve more Fisher directions. This is the histogram's instance, a
  different mechanism with the same direction.
- **What it does not reach.** A calls it a precedent for the
  developmental argument. In this result, though, the optimum moves
  because the sample grows. The target and the objective stay fixed. In
  [CLAIM-1639](CLAIM-1639.md) a schema becomes inadequate because its use brings about
  demands that were not there before, so the objective itself moves. The
  histogram shows that adequacy can be indexed by resources. It does not
  show that it can be indexed by demands that arise through use. That
  needs a separate argument, and A does not give one.
