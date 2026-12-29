---
number: 437
status: Proposed
formerly:
- CASE-tmpwq77a
title: 'A recursive voice model with learned risk and impact'
short_label: "Recursive voice model"
statement: >-
  A constituent with unresolved discrepancy d speaks up with probability
  p = σ(6(d − 0.4 − r + 0.65e)), where r is the risk and e the impact it
  expects from speaking; after each opportunity r and e move toward the
  risk and impact the organization's response realizes, by a step of
  learning rate times p, and d grows by 0.035 and is reduced by 0.16·p·impact·d,
  clipped to [0, 1]; the general form is CLAIM-550's activation threshold
  with θ_ij = θ_i⁰ + λ_i r_ij − μ_i e_ij
version: 1
standing: stipulated
kind: construction
tags:
- self-governance
- complex-systems
- mathematics
date: '2026-11-28'
line:
- self-correction
- formal-apparatus
illustrates:
- CLAIM-1549
summary: >-
  A16 §15 of the exchange "Hyper Palatable Foods Explained" (ChatGPT,
  2026-11-28), "Toward a computational account", on the owner's U10: a
  "minimal recursive system", built on [CLAIM-550](../claims.d/CLAIM-550.md)'s activation threshold,
  with an interactive widget whose code fixes the parameters stated here
  and offers three presets, responsive, punitive, and safe but ineffectual.
  A labels it "Illustrative dynamical model, not calibrated to empirical
  data". The model is A's; what it shows when run is [CLAIM-1549](../claims.d/CLAIM-1549.md).
---

<!-- pattern-ok-file: retired-citations ARG-275 — Proposed, Deferred, Unfetched or new; filed or cited in the filing of 2026-11-28 from the exchange "Hyper Palatable Foods Explained" -->

# CASE-437: A recursive voice model with learned risk and impact

## The construction

A16 §15 in general form: readiness z_i(t) = b_i(c_t) + α_i(c_t)d_i(t),
"This follows the form of [CLAIM-550](../claims.d/CLAIM-550.md)"; threshold
θ_ij(t) = θ_i⁰ + λ_i r_ij(t) − μ_i e_ij(t), "where r_ij represents
anticipated risk and e_ij represents expected impact"; probability
p_ij(t) = σ(κ_i[z_i(t) − θ_ij(t)]); and exponential updating of r and e
toward "information acquired about the realized risk and impact of
communicating".

The widget fixes κ = 6, b − θ⁰ = −0.4, α = λ = 1, μ = 0.65, starts at
r = 0.45, e = 0.55, d = 0.55, and steps r and e by the learning rate times
p, "risk and impact expectations update in proportion to communication
probability". Its presets: responsive (realized risk 0.1, impact 0.85),
punitive (0.9, 0.1), and safe but ineffectual (0.1, 0.05).

## What A reads from it

"As communication becomes less likely, constituents acquire fewer
opportunities to discover whether communicating has become safer or more
effective. This can slow recovery from an established regime of silence.
It also suggests that accumulated frustration may sometimes eventually
overcome communication thresholds. Organizations that appear stable can
then experience sudden episodes of intense dissent. Whether these dynamics
exhibit genuine hysteresis, multiple attractors or discontinuous
transitions would need to be established through a more complete model
rather than assumed from this demonstration."

What the widget's model does show, run, is [CLAIM-1549](../claims.d/CLAIM-1549.md); the inference
from it to slow recovery is [ARG-275](../arguments.d/ARG-275.md).
