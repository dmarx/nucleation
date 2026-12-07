---
number: 1653
status: Active
formerly:
- CLAIM-tmpu5ncy
title: 'Exact prediction of a choice does not confer the power to make it'
statement: >-
  However exactly an agent predicts the choices another would make, its
  accuracy confers no authority to make them: a normative power to decide
  passes to another only by a valid exercise of a power over it, such as
  the holder's delegation, and being right about what the holder would
  choose is not one, so an arrangement that enacts the prediction in place
  of the holder's choice needs an authorization the prediction cannot
  supply, however well its outcomes match the holder's choices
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
warrant: interpretive
defeated_if: >-
  An argument that a power to decide passes, or lapses in another's
  favour, when the other can predict its exercise exactly, so that
  accuracy is itself a ground of authority; or a case in which enacting an
  exact prediction of a person's choice without their authorization is
  generally recognized as their exercising their own power. Not defeated
  by an argument that an allocation of the power to an exact predictor
  would be no less legitimate (CLAIM-913's reading), which concerns what
  allocation is justified, not whether prediction makes one.
tags:
- ethics
- agency
- philosophy-of-technology
date: '2026-12-02'
line:
- rightful-power
works:
- organizational-origins-of-misalignment
rests_on:
- CLAIM-743
- CLAIM-720
grounds:
- THEORY-1984
complements:
- CLAIM-741
bears_on:
- QUESTION-483
summary: >-
  A56 §6.2.2 (Proposition 6.1) and A71 §13.9.3, in the exchange "Branch ·
  Branch · Propose Executive Summaries" (ChatGPT, 2026-11-30 to
  2026-12-01). A56 says Proposition 6.1 "follows from" [CLAIM-741](CLAIM-741.md)'s
  separation of outcomes from policies. [CLAIM-741](CLAIM-741.md) shows that an
  arrangement enacting the prediction without taking the holder's exercise
  as input fails to respect a right the holder has; it does not show that
  the holder still has it once the prediction is exact. This holds that
  step, from Hohfeld's separation of a power from the ability to bring its
  effect about. The wording is A's (ChatGPT, at A56 and A71 of the
  exchange "Branch · Branch · Propose Executive Summaries"); adopting it is
  the owner's call.
---

<!-- inactive-ok-file: CLAIM-743 CLAIM-720 THEORY-1984 CLAIM-741 CLAIM-909 CLAIM-911 CLAIM-912 CLAIM-913 — Proposed; the record's account of normative powers and the alternatives on matched constructions, cited with their standing -->

# CLAIM-1653: Exact prediction of a choice does not confer the power to make it

## The claim

A56 §6.2.2, "Accuracy does not establish authority": with p_A(x) = d_B(x),
"the decision B would make under the specified conditions", and "the
prediction is exact throughout the relevant domain", compare "In the
first, A supplies the prediction to B, who retains authority to determine
what occurs. In the second, A executes the predicted decision without
preserving B's authority to intervene. Where B would select the predicted
outcome, the two arrangements can produce identical observable results.
Their organization of authority differs." "**Proposition 6.1. Even
perfect prediction of another participant's decisions does not
independently establish authority to enact those decisions on their
behalf.**" "It establishes that the delegation requires a ground beyond
the accuracy of prediction itself."

A71 §13.9.3: "It can nevertheless lack authority to make a particular
decision on the person's behalf. The relevant distinction concerns the
person's role as a participant with justified control over the decision.
Correct prediction does not independently supply authorization."

## What it rests on

- **[CLAIM-743](CLAIM-743.md)** (Proposed): a demand ceases to apply legitimately "only
  by the exercise of a valid normative power over it", and "what
  separates a valid release from suppression is whether a valid power
  was exercised, and by whom". The same holds of the power to decide:
  it changes hands by a valid act, the holder's delegation or an
  authorized revision, and in no other way.
- **[CLAIM-720](CLAIM-720.md)** (Proposed): no "success in imposing an arrangement"
  confers authority over a person's standing. Success in predicting is
  weaker still.
- **[THEORY-1984](../theory.d/THEORY-1984.md)** (Proposed): Hohfeld's legal power, "volitional control
  over a change in legal relations", "is distinct from the physical power
  to perform the acts that exercise it". An exact predictor has the
  second for B's decisions and none of the first.

## How it sits with [CLAIM-741](CLAIM-741.md)

The audit of A56 and A71 (§3.4) held that [CLAIM-741](CLAIM-741.md) cannot carry
Proposition 6.1, since a predictor exact on every circumstance gives a
policy extensionally identical to B's own. The assistant checked that
with `python3 -I` (the check below), and it holds only
for a test restricted to the choices B would make. [CLAIM-741](CLAIM-741.md)'s test
quantifies over every protected exercise, "choices that the holder never
actually makes" among them. A56's second arrangement does not take B's
exercise as input, so where B would consent and instead refuses it still
acts, and it fails that test as [CLAIM-741](CLAIM-741.md)'s π_B does. So [CLAIM-741](CLAIM-741.md) does
separate A56's two arrangements, provided B holds the right.

That proviso is what this claim supplies. [CLAIM-741](CLAIM-741.md) "does not say" which
rights exist. Exact prediction is the case in which someone could argue
that B's power has lapsed or passed: the protective reason for B's
holding it is gone, as [CLAIM-913](CLAIM-913.md)'s reading (a) of [CLAIM-909](CLAIM-909.md)'s matched
constructions argues for a reviser "known to enact what the subjects
would choose". This claim says that prediction does not make that
transfer. Whether an allocation of the power to such a predictor would be
legitimate if made is the open question among [CLAIM-911](CLAIM-911.md), [CLAIM-912](CLAIM-912.md) and
[CLAIM-913](CLAIM-913.md), which [QUESTION-483](../questions.d/QUESTION-483.md) holds; this claim does not answer it.

## The check

Three circumstances, d_B = (consent, refuse, consent), the right of
refusal Resp(consent) = {treat, refrain}, Resp(refuse) = {refrain}:

| arrangement | [CLAIM-741](CLAIM-741.md)'s test, every exercise | test on B's own exercises only |
|---|---|---|
| B chooses | passes | passes |
| A enacts its exact prediction, B's exercise not an input | fails, at (x0, refuse) and (x2, refuse) | passes |
| treat regardless ([CLAIM-741](CLAIM-741.md)'s π_B) | fails | fails |

The first two give the same outcome on every exercise B would make. Run
with python3 -I on 2026-12-02 (standard library; the core):

    X = ["x0", "x1", "x2"]
    d_B = {"x0": "consent", "x1": "refuse", "x2": "consent"}
    E = ["consent", "refuse"]
    Resp = {"consent": {"treat", "refrain"}, "refuse": {"refrain"}}
    act = {"consent": "treat", "refuse": "refrain"}
    S = lambda x, e: act[e]             # B chooses
    P = lambda x, e: act[d_B[x]]        # A enacts its exact prediction
    T = lambda x, e: "treat"            # [CLAIM-741](CLAIM-741.md)'s pi_B
    full = lambda f: all(f(x, e) in Resp[e] for x in X for e in E)
    diag = lambda f: all(f(x, d_B[x]) in Resp[d_B[x]] for x in X)

It prints full(S), full(P), full(T) = True, False, False and diag = True,
True, False, with S and P equal at every (x, d_B(x)).

## What it does not say

- Not that delegation to a predictor is wrong. A56: "a person can
  legitimately delegate substantial authority to a model whose competence
  is imperfect".
- Not that accuracy is irrelevant to whether delegating is wise. It is
  relevant to that and not to whether delegation has occurred.
