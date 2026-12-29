---
number: 1569
status: Proposed
formerly:
- CLAIM-tmpsjgyu
title: 'In the regulation model of the exchange, rising distress is stipulated drift, and only the burden term makes the activity produce its own demand'
short_label: "Widget distress is drift"
version: 1
role: thesis
warrant: demonstrated
defeated_if: >-
  A mistranscription of A22's update rules, shown against the widget's
  code in the exchange, or a run of the rules as transcribed that does not
  give the values reported here.
tags:
- psychopathology-and-treatment
- complex-systems
date: '2026-11-28'
line:
- will-organization
- formal-apparatus
bears_on:
- QUESTION-045
statement: >-
  In A22's widget "Recursive affective regulation" (distress d, learned
  bias w, alternative capacity k, activity probability p), distress rises
  by a fixed 0.04 a step whatever the activity does, so it reaches its
  ceiling even when the activity almost never occurs (relief 0: p ≈ 0.06,
  d = 1 at step 40); the activity's own production of the demand it
  relieves is carried only by the burden term, without which the activity
  holds distress near (0.04)/(0.12·relief), 0.44 at the default relief,
  instead of letting it reach 1; and the learned motivational bias w tends
  to the relief parameter itself, so it measures relief and is not a
  separate learned quantity
summary: >-
  The assistant's check of A22 §10 of the exchange "Hyper Palatable Foods
  Explained" (ChatGPT, 2026-11-28), which offers the widget "to
  distinguish increasing motivational strength from increasing
  dependence". The numbers A's presets give are right. What its curves
  show needs reading: the distress curve rising to 1 is mostly the
  stipulated drift, so the model supports [CLAIM-1567](CLAIM-1567.md)'s self-production
  only through the burden parameter, and it has no hedonic variable, so it
  cannot show dependence without pleasure, only dependence by relief.
  Computed with scratch/formal/addiction_regulation_model_check.py under
  python3 -I. The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1555, CLAIM-1566 — Proposed; filed from the same exchange -->

# CLAIM-1569: In the regulation model of the exchange, rising distress is stipulated drift, and only the burden term makes the activity produce its own demand

## The model, as A22 codes it

Start d = 0.45, w = 0.3, k = 0.5. Each step, with sliders relief r, burden
b and alternative a,

- p = σ(5(w + r·d − a·k − 0.25));
- d ← clip(d + 0.04 + 0.11·b·p − 0.12·r·p·d − 0.14·a·(1 − p)·k·d);
- w ← clip(w + 0.12·p·(r − w) − 0.04·(1 − p)·w);
- k ← clip(k + 0.09·(1 − p)·(1 − k) − 0.05·p·k).

A's caption: "All quantities are arbitrary and dimensionless. The equations
stipulate reinforcement and capacity-maintenance effects to explore their
interaction; this is not a clinically validated model."

## The check

Run for 40 steps (scratch/formal/addiction_regulation_model_check.py,
python3 -I), the values at step 40 as (d, w, k, p):

| Setting (r, b, a) | d | w | k | p |
|---|---|---|---|---|
| default (0.75, 0.55, 0.35) | 1.00 | 0.75 | 0.08 | 1.00 |
| A's "self-reinforcing dependence" (0.85, 0.85, 0.2) | 1.00 | 0.85 | 0.07 | 1.00 |
| A's "strong alternatives" (0.55, 0.1, 0.95) | 0.33 | 0.11 | 0.97 | 0.01 |
| default with burden 0 | 0.45 | 0.74 | 0.11 | 0.98 |
| default with relief 0 | 1.00 | 0.04 | 0.94 | 0.06 |

At the default, distress reaches 1 at step 19.

## What the numbers mean

1. **The rise in distress is mostly drift.** The term +0.04 is added every
   step whatever p is. With relief 0 the activity almost never occurs and
   distress still reaches the ceiling, so a rising distress curve is not
   by itself the activity producing its own demand.
2. **The burden term carries the self-production.** With p at 1 the
   distress equilibrium is d* = (0.04 + 0.11b)/(0.12r): 1.117 at the
   default, clipped to 1, and 0.444 with b = 0. Without burden the activity
   is purely regulatory and holds distress well below its ceiling; with it,
   regulatory and dysregulatory at once, which is [CLAIM-1567](CLAIM-1567.md)'s claim.
   The model shows that claim only as far as b is set above 0; it
   stipulates the effect and does not derive it.
3. **The learned bias is the relief parameter.** w moves toward r at rate
   0.12·p, so whenever the activity occurs w tends to r: 0.26, 0.49 and
   0.90 at relief 0.3, 0.5 and 0.9. "Learned motivational bias" in the
   widget is a lagged copy of relief, not a quantity learned apart from it.
4. **No pleasure in the model.** It has no hedonic variable, only relief.
   It can show dependence growing with relief and falling alternatives
   (k falls as 0.05·p·k, which is [CLAIM-1555](CLAIM-1555.md) stipulated), not
   dependence growing while hedonic reward stays flat, which is the
   wanting–liking point [CLAIM-1566](CLAIM-1566.md) rests on.

A22's stated purpose, to separate three routes to dependence, "because one
activity becomes more effective, because alternatives become less
effective, or because the regulatory demand itself increases", is met by
the sliders as stipulations: each route is a parameter, and the model
shows how they combine, not that any of them occurs.
