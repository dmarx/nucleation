---
number: 1513
status: Active
formerly:
- CLAIM-tmprmqsf
title: 'A reinforcement model holds an addictive regime past unfavourable appraisal only when reinforcement outruns decay fourfold, and does not tell addiction from passion'
short_label: "Addiction model's limits"
statement: >-
  In A31's model, z = b + αc + βh + g with activity probability P =
  σ(κ(z − θ)) and motivational advantage g' = (1 − δ)g + ηP, a
  disposition outlasts, at the map's fixed points, a turn of the
  consummatory appraisal h to unfavourable only where the map has two stable states, which needs ηκ >
  4δ and holds only for a window of the other terms; below that bound
  the advantage tracks h down, and past the window it collapses; and since
  the same fold gives any self-reinforcing interest its hysteresis, the
  model shows how a regime can maintain its own motivational conditions
  but not what makes the regime an addiction rather than a passion
version: 2
history:
- version: 2
  date: '2026-11-29'
  note: >-
    Set Active at the status review's ruling; the owner asked for this
    audit on 2026-11-29 and assents by merging. The fixed-point analysis
    and the computation were re-run and check. Narrowed so that
    persistence is at the map's fixed points, since g lags h transiently
    at any parameters. Old statement clause: "a disposition outlasts a
    turn of the consummatory appraisal h to unfavourable only where the
    map has two stable states"; old defeated_if clause: "keeps a high
    motivational advantage after the appraisal turns unfavourable when
    ηκ ≤ 4δ".
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the fixed-point analysis or the computation; or a showing
  that A31's model, as stated, keeps a high motivational advantage at a
  stable fixed point after the appraisal turns unfavourable when ηκ ≤ 4δ.
tags:
- mathematics
- motivation
- psychopathology-and-treatment
date: '2026-11-28'
line:
- organizational-affect
- transient-support
complements:
- CLAIM-1496
- CLAIM-1566
rests_on:
- CLAIM-1310
summary: >-
  Gap fill on A31 §3 of the exchange "Explain Questions Answer Game"
  (ChatGPT, 2026-11-28), a model's reading: "Under sufficiently strong
  reinforcement, the motivational disposition can persist even when the
  original consummatory feedback becomes unfavorable. The activity has
  begun to maintain its own motivational conditions." A gives no condition
  for "sufficiently strong". It also cites [CLAIM-1454](CLAIM-1454.md), which A
  describes as showing "self-maintaining interest is not inherently
  pathological"; that claim says rather that linear coupling leaves
  support no role, and the fold it points to is [CLAIM-1310](CLAIM-1310.md)'s, which is
   what this model is. A itself says "We need something beyond positive
  feedback to distinguish addiction"; the fill shows the model has no such
  term. Checked with python3 -I. The wording is the assistant's (Claude, in this session); adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1454 — Proposed, Deferred or new; held and new entries cited from the exchange "Explain Questions Answer Game" -->

# CLAIM-1513: A reinforcement model holds an addictive regime past unfavourable appraisal only when reinforcement outruns decay fourfold, and does not tell addiction from passion

## The model

A31 §3 (https://chatgpt.com/share/6b0b4302-d914-83ea-a591-77a10c9f6ff2), "a phenomenological model of reinforcement, not a neural model":
z_t = b + αc_t + βh_t + g_t, P_t = σ(κ(z_t − θ)), g_{t+1} = (1 − δ)g_t + ηP_t.

## The condition

Write s = b + αc + βh − θ for the terms other than g. A fixed point satisfies
δg = ησ(κ(s + g)). The right side's slope in g is at most ηκ/4 (the logistic's
greatest slope is 1/4), so if ηκ/4 ≤ δ the line δg crosses the curve once and
there is one fixed point for every s: g falls smoothly as h, and so s, falls.
Two stable states, and with them persistence of a high g after h turns
unfavourable, need ηκ > 4δ, and then only for s in a window. Check (python3
-I): η = 1, δ = 0.2, κ = 2 (ηκ/4δ = 2.5): three fixed points for s from −3.4
to −1.6; starting high at s = 0 and lowering s to −3, g stays at 4.89, while
starting low at s = −3 it stays at 0.01; lowering s to −6 collapses it to 0.
With κ = 0.6 (ratio 0.75) the state after lowering s to −3 is 1.36 from either
side. Bistability appears between κ = 0.79 and 0.81 at these η and δ, at
ηκ/4δ = 1.

## So

A's verbal conclusion holds with two conditions it leaves out: reinforcement
must outrun decay by the logistic factor (ηκ > 4δ), and the fall in appraisal
must stay inside the window; a large enough fall ends the regime. This is
[CLAIM-1310](CLAIM-1310.md)'s fold with g as the state and the appraisal as the slow parameter.
The fold is the same for any self-maintaining interest, so the model has no
term that marks addiction: A31 §8's candidate marks (impaired responsiveness
to competing concerns, constrained capacity to suspend pursuit) are not in it,
and a model that tells addiction from passion needs a second, competing
activity whose access g's growth reduces.
