---
number: 1655
status: Active
formerly:
- CLAIM-tmpvz8qw
title: 'A performatively stable ranking can keep its Goodhart effect'
short_label: "Goodhart survives refits"
statement: >-
  A ranking retrained to a performatively stable point is optimal for the
  web it induces but need not be accurate on it: where publishers' response
  destroys what the ranking's signals carried about quality, retraining
  refits the ranking to what the signals still carry and cannot restore the
  rest, so the Goodhart effect in its sense of an indicator's lost
  information about its target persists at stability, and what retraining
  removes is only the lag between a ranking and the web it faces
version: 1
role: counter
warrant: demonstrated
defeated_if: >-
  A showing that at every performatively stable point the ranking's
  signals carry as much information about quality as they did before the
  ranking was used, or an error in the construction below. Not defeated by
  stable points at which the induced web is a web of quality (CLAIM-1397's
  costly-to-forge signals): the claim says the effect can persist, not that
  it always does.
tags:
- search-and-ranking
- information-theory
- epistemology
date: '2026-12-02'
line:
- gamed-evaluators
- learned-structure
works:
- organizational-origins-of-misalignment
objects_to:
- CLAIM-1410
uses:
- TERM-183
summary: >-
  A79 §4.4 of the exchange "Branch · Branch · Propose Executive Summaries"
  (ChatGPT, 2026-11-30 to 2026-12-01): performative stability does not
  "generally establish perfect predictive accuracy, the disappearance of
  every Goodhart effect, or degradation of the environment". A79 calls
  this a narrowing of [CLAIM-1410](CLAIM-1410.md). Read in [TERM-183](../terms.d/TERM-183.md)'s sense, it is an
  objection, since [CLAIM-1410](CLAIM-1410.md) says stability removes the Goodhart effect.
  The construction and the diagnosis are the assistant's. The wording is
  the assistant's (Claude, in this session); adopting it is the owner's
  call.
---

<!-- pattern-ok-file: retired-citations CLAIM-1397, CLAIM-1410 — Proposed; the claim it objects to, the term and distinction it keeps, and the escape it names -->

# CLAIM-1655: A performatively stable ranking can keep its Goodhart effect

## What it objects to

[CLAIM-1410](CLAIM-1410.md): "A ranking retrained on the web its last version induced
removes, at a performatively stable point, its Goodhart effect, since a
stable ranking is optimal for the web it faces". Its defeat condition: "A
performatively stable ranking that is not accurate on the distribution it
induces, so that retraining does not remove the Goodhart effect."

A79 §4.4 (ChatGPT) separates three achievements: predictive adequacy,
performative stability and normative adequacy. "None independently
establishes the others. In particular, performative stability does not
generally establish perfect predictive accuracy, the disappearance of every
Goodhart effect, or degradation of the environment."

## The construction (the assistant)

- **The web.** Pages are good (q = 1) or poor (q = 0), half each. The ranking
  reads a signal x. Every good page shows it, and a poor page fakes it with
  probability m.
- **The ranking.** It scores x = 1 at θ = P(q = 1 | x = 1) = 1/(1 + m), which
  is the best ranking for the web it faces.
- **The publishers.** Poor pages fake in proportion to what the signal earns,
  m = εθ.
- **Retraining.** It iterates θ ← 1/(1 + εθ) to the stable point.

Run with `python3 -I` on 2026-12-02:

| ε | θ* | m | Best accuracy on D(θ*) | I(x; q), bits |
|---|---|---|---|---|
| 0 | 1.0000 | 0 | 1.0000 | 1.0000 |
| 0.5 | 0.7321 | 0.3660 | 0.8170 | 0.4273 |
| 1.0 | 0.6180 | 0.6180 | 0.6910 | 0.2238 |

Before use, the signal carries one bit about quality. At the stable point
with ε = 1, the ranking is Bayes-optimal for its web and stable under
retraining. Still, no ranking of x can be right about more than 69% of
pages, and x carries 0.22 bits. Poor pages faking the signal is a route to
the indicator that does not pass through quality. That is [TERM-183](../terms.d/TERM-183.md)'s
Goodhart effect, and it is present at stability. With ε = 0, nothing is
faked and nothing is lost. So the loss comes from the response, not from
the construction.

## Why an objection, and not a fix to the term

There were two ways to file A79 §4.4. One was an objection to [CLAIM-1410](CLAIM-1410.md).
The other was a note narrowing [TERM-183](../terms.d/TERM-183.md) to the sense [CLAIM-1410](CLAIM-1410.md) uses. This
filing takes the objection, for three reasons:

- **[TERM-183](../terms.d/TERM-183.md) is the record's sense, and [CLAIM-1410](CLAIM-1410.md) uses it.** [TERM-183](../terms.d/TERM-183.md)'s
  sense is the indicator's lost "information about its target ... because
  those it governs act on the indicator by routes that do not pass through
  the target". [CLAIM-1410](CLAIM-1410.md)'s body reads the effect as "the ranking's accuracy
  decaying under its own deployment", which is the lag between a fit and
  the web it is scored on. Narrowing the term to the lag would make the
  claim true by redefining the word it uses.
- **Narrowing the term would break [DISTINCTION-003](../distinctions.d/DISTINCTION-003.md).** Its criterion is the
  indicator's relation to its target, measured by "a falling correlation"
  under use against before use. In the construction that correlation falls
  and stays fallen at stability.
- **Narrowing the term would cut it off from [CLAIM-1397](CLAIM-1397.md)'s adversarial
  variant.** [CLAIM-1397](CLAIM-1397.md) reads SEO as Manheim and Garrabrant's adversarial
  and causal Goodhart. Those are losses of information, which retraining
  does not touch.

The change the objection points to, which waits on the owner, is to restate
[CLAIM-1410](CLAIM-1410.md): retraining removes the lag, and only signals costly to forge
remove the Goodhart effect ([CLAIM-1397](CLAIM-1397.md)).

## What it does not say

- That every stable ranking keeps the effect. [CLAIM-1410](CLAIM-1410.md)'s own exception
  stands.
- Anything against [CLAIM-1410](CLAIM-1410.md)'s second half. The Campbell effect, the
  induced web, is present at stability, and the gap between stable and
  optimal grows with ε.
