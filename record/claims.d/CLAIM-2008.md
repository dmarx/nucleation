---
number: 2008
status: Active
formerly:
- CLAIM-tmp5mirj
title: 'Sampling organizations conditional on survival over-represents persistence-compatible configurations, so compatibility is no evidence of self-maintenance'
short_label: "Survival isn't upkeep"
statement: >-
  Among organizations observed because they have persisted, configurations
  more compatible with persistence are over-represented in proportion to
  how much they raise the chance of persisting, P(x | E) = P(E | x) P(x) /
  P(E), whether or not any organization produces or maintains them; so
  finding a surviving organization's configuration compatible with its
  survival does not show that it maintains that configuration, and only
  an intervention that displaces the configuration and watches for its
  restoration tells selection from maintenance
version: 1
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the conditional-probability step; or a population in which
  survival depends on a configuration, the configuration is not maintained
  by any organization, and the survivors are nonetheless not enriched in
  it relative to the founding population.
tags:
- probabilistic-modeling
- philosophy-of-science
- individuation
date: '2026-12-14'
line:
- transient-support
- realizability
complements:
- CLAIM-1838
- CLAIM-566
summary: >-
  A26 §3 of the exchange "Wars of the Roses" (ChatGPT, 2026-12-14),
  answering the owner's U20, which likened enactive precariousness to the
  anthropic principle: "The fact that a structure is necessary for an
  organization's existence does not establish that the organization
  produces or maintains that structure." [CLAIM-1838](CLAIM-1838.md) holds the converse
  caution (self-reproduction is no evidence that the conditions of
  reproduction are maintained) and [CLAIM-566](CLAIM-566.md) that assembly, persistence and
  regeneration differ; neither states the survivorship form. The model in
  the body, its script and numbers, and the intervention clause are the
  assistant's (Claude, in this session). The wording is A's (ChatGPT, at
  A26 of the exchange "Wars of the Roses").
---
<!-- pattern-ok-file: retired-citations CLAIM-1838 — Proposed; the complementary caution -->

# CLAIM-2008: Sampling organizations conditional on survival over-represents persistence-compatible configurations, so compatibility is no evidence of self-maintenance

## The claim

A26 §3: "Suppose \(E\) denotes the continued existence of a particular
organization, and \(x\) denotes some configuration of its constituents.
An observer sampling the organization conditional on its persistence
encounters:" P(x|E) = P(E|x)P(x)/P(E). "Configurations more compatible
with persistence are correspondingly overrepresented. But this does not
establish that the organization actively favors those configurations."

A's three family businesses that "have survived for five generations":
A, "Favorable market conditions"; B, "Selective survival among thousands
of similar enterprises"; C, "Organizational capacities for succession,
learning and transformation". "All three satisfy the observation that
their histories were compatible with continued existence. Only the third
explanation identifies an endogenous regulatory capacity."

The Bayes step is standard and holds. What the claim adds is its use on
organizational explanation, beside [CLAIM-1838](CLAIM-1838.md) and [CLAIM-566](CLAIM-566.md).

## Run (the assistant's)

Script `survival.py`, run with `python3 -I`, seed 1:

```python
import random
random.seed(1)
prior = {"compatible": 0.2, "incompatible": 0.8}
p_E = {"compatible": 0.9**5, "incompatible": 0.5**5}   # survive 5 generations
pE = sum(prior[x]*p_E[x] for x in prior)
post = {x: prior[x]*p_E[x]/pE for x in prior}

# Firms with trait x in [0,1]; per-generation survival 0.5 + 0.45 x (+ market).
# A: luck (market +0.4, x drifts); B: selection (x drifts); C: maintenance
# (each generation x moves toward 1 by m = 0.4).
def run(kind, n=20000, gens=5, m=0.4, market=0.0):
    out = []
    for _ in range(n):
        x = random.random(); alive = True
        for g in range(gens):
            if random.random() > min(1.0, 0.5 + 0.45*x + market): alive = False; break
            x = min(1, max(0, x + random.gauss(0, 0.1)))
            if kind == "C": x = x + m*(1 - x)
        if alive: out.append(x)
    return out
# Intervention: set each survivor's x to 0.2, run one generation, read x.
```

| | Result |
|---|---|
| Bayes step | P(E\|compatible) = 0.590, P(E\|incompatible) = 0.031; prior 0.20 compatible, posterior 0.825 |
| A, luck | 18,897 of 20,000 survive; survivors' mean x 0.524 (founding 0.500) |
| B, selection only | 5,305 survive; mean x 0.713 |
| C, maintenance | 8,734 survive; mean x 0.949 |
| Intervention, x set to 0.2 | A 0.203, B 0.200, C 0.520 after one generation |

What it shows. B's survivors are enriched in the persistence-compatible
trait (0.713 against 0.500) with no organization maintaining anything:
compatibility among survivors is produced by selection alone. A's luck
weakens selection, so its survivors are barely enriched; survival there
says little about x at all. C is enriched most, but its enrichment
differs from B's only in degree, and the degree cannot be read without
the founding population. The intervention separates them cleanly: only C
restores the trait. So the statement's last clause: displacement and
restoration, not the survivors' profile, tells maintenance from
selection. This is [DISTINCTION-037](../distinctions.d/DISTINCTION-037.md)'s tells_apart.
