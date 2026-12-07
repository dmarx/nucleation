---
number: 1660
status: Active
formerly:
- CLAIM-tmpygbwd
title: 'Joint realizability of demands that include rights over choices is a question about policies, not histories'
statement: >-
  Where an organization's demands include rights that protect choices,
  which of them it can meet together is a question about its admissible
  policies, not its histories: the complex of demand sets some admissible
  policy meets, with a right met by a policy only if it responds
  permissibly to every protected exercise, is CLAIM-347's robust form with
  the holder's choices in place of insiders' behaviour, and it can differ
  from the complex over realized histories in both its faces and its
  relief, a history complex counting as compatible demands no admissible
  policy meets together and showing no change when a reorganization makes
  them compatible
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
  An error in the construction: a representation of the right of refusal
  by requirements on realized histories under which the history complex
  and the policy complex of the body's two-demand example agree at both
  budgets; or a showing that CLAIM-347's complex was always meant over
  policies, so that nothing joins. Not defeated by rights that are
  outcome requirements, where the two complexes coincide (CLAIM-741's
  exclusion), nor by the tier of governing powers and game forms, which
  the claim does not cover.
tags:
- ethics
- game-theory
- agency
date: '2026-12-02'
line:
- rightful-power
- organizational-normativity
- distributed-agency
works:
- organizational-origins-of-misalignment
rests_on:
- CLAIM-347
- CLAIM-741
grounds:
- CASE-283
complements:
- CLAIM-361
- CLAIM-523
summary: >-
  A77 §4.3 of the exchange "Branch · Branch · Propose Executive
  Summaries" (ChatGPT, 2026-11-30 to 2026-12-01): "Extend the
  compatibility framework from histories to policies", a policy-relative
  complex 𝒦_π(O) over the policies Π(O; B, H), "a manuscript-level
  extension of [CLAIM-347](CLAIM-347.md) using the distinction supplied by [CLAIM-741](CLAIM-741.md)". It
  is well formed; [CLAIM-347](CLAIM-347.md)'s body already holds the robust ∃∀ form, and
  [CLAIM-741](CLAIM-741.md) says the configuration complex cannot hold rights. The join,
  and the construction showing the complexes differ in faces and relief,
  are the assistant's (run with python3 -I). The wording is A's (ChatGPT,
  at A77 of the exchange "Branch · Branch · Propose Executive
  Summaries"); adopting it is the owner's call.
---
<!-- inactive-ok-file: CLAIM-741 CASE-283 — Proposed; the held separation of policy from history and its checked construction -->

# CLAIM-1660: Joint realizability of demands that include rights over choices is a question about policies, not histories

## The claim

A77 §4.3: "Our original compatibility complex concerns collections of
demands jointly realizable through a history. That remains useful.
However, the normative construction motivates a stronger object." With
Π(O; B, H) the policies available and 𝒫_i the policies satisfying
requirement i,

    𝒦_π(O) = { J ⊆ D : Π(O; B, H) ∩ ⋂_{i∈J} 𝒫_i ≠ ∅ }.

"It asks whether several requirements can become jointly realized through
a policy respecting the relevant protected choices and authority
relationships." "A history can realize several people's preferred
outcomes. A policy can preserve their rightful authority across the
relevant alternative exercises of that authority. The first does not
independently establish the second."

## The join

- [CLAIM-347](CLAIM-347.md)'s body indexes the complex by organization, horizon and budget,
  and holds a robust form, 𝒦_f^rob, "the sets S for which one admissible
  policy meets every demand in S against every allowed insider behaviour.
  It is the same complex with a ∃∀ condition in place of ∃."
- [CLAIM-741](CLAIM-741.md): respecting a right that protects a choice is a property of a
  policy over the protected choices; A's test is
  ∀ e ∈ E_r(s): Outcome(s, e, π) ∈ Resp_N(r, e).

Put the holder's protected exercises where [CLAIM-347](CLAIM-347.md)'s robust form has
insiders' behaviour, and A77's 𝒦_π is that form: ∃ an admissible policy,
∀ protected exercises, the responses are permitted. So the object A calls
a manuscript-level extension is already constructible on the record; what
was not held is that it is the complex rights need, and that it differs
from the history complex.

## The construction

[CLAIM-741](CLAIM-741.md)'s patient ([CASE-283](../cases.d/CASE-283.md)): c = 1 consent, c = 0 refusal; a = 1 treat,
a = 0 refrain. Demands: d1, treatment when the patient consents
(π(1) = 1); d2, the right of refusal (π(0) = 0, any response to consent
permitted). Policies: π_A(c) = c, π_B(c) = 1, π_0(c) = 0. At a low budget
the organization can run only π_B and π_0; at a higher one it can also
build π_A. The history complex reads d2 on the realized history, in which
the patient consents. Run with `python3 -I` on 2026-12-02:

```python
pol = {"A": lambda c: c, "B": lambda c: 1, "0": lambda c: 0}
d1 = lambda p: p(1) == 1
d2 = lambda p: p(0) == 0                       # every protected exercise
d2_hist = lambda c, a: not (c == 0 and a == 1) # only the realized one
for avail in (["B", "0"], ["A", "B", "0"]):
    hist = any(d1(pol[p]) and d2_hist(1, pol[p](1)) for p in avail)
    poli = any(d1(pol[p]) and d2(pol[p]) for p in avail)
    print(avail, "history {d1,d2}:", hist, " policy {d1,d2}:", poli)
# ['B', '0'] history {d1,d2}: True  policy {d1,d2}: False
# ['A', 'B', '0'] history {d1,d2}: True  policy {d1,d2}: True
```

Both singletons are faces of both complexes at both budgets. So:

- **Faces differ.** At the low budget the history complex has {d1, d2} as
  a face and the policy complex does not: no admissible policy both
  treats on consent and respects refusal, though the realized history
  shows no refusal overridden.
- **Relief differs.** Adding π_A strictly enlarges the policy complex,
  relief in [CLAIM-347](CLAIM-347.md)'s sense for the same demands ([CLAIM-361](CLAIM-361.md)), and leaves
  the history complex unchanged. A reorganization that secures the right
  is invisible to the history complex.

## What it does not say

- Not A77's further tier, "Compatibility of the governing powers through
  which policies become established and revised", which "can require
  representing a constitutional game form". The record holds no
  construction for it, and the claim does not reach it.
- Not that the history complex is wrong for outcome demands: for those
  the two coincide.
- Not which rights there are; d2 is stipulated.
