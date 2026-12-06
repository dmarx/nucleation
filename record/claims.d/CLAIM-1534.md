---
number: 1534
status: Proposed
formerly:
- CLAIM-tmpkkn1e
title: 'Under a fixed review budget, more submissions let through more inadequate work, by volume, quality and congestion together'
version: 1
role: thesis
warrant: demonstrated
defeated_if: >-
  An error in the derivation or the check; or a showing that review
  effort per artifact does not fall with volume under a fixed budget
  (review time is not the binding resource, or detection does not rise
  with effort), which is the model's premise and not its result.
tags:
- software-engineering
- operations-research
- epistemology
date: '2026-11-28'
line:
- scholarly-publishing
- readiness
rests_on:
- CLAIM-1530
complements:
- CLAIM-705
statement: >-
  With λ artifacts per period, a review budget B shared equally, a share q
  already adequate and a detection probability d(e) rising in effort e,
  the number of inadequate artifacts that escape review is
  L = λ(1 − q)[1 − d(B/λ)], so more production raises it by three
  mechanisms that multiply, more artifacts, a lower share adequate and
  less scrutiny each, and reliability can fall with no change in the
  reviewers' competence or diligence; and since the capacity to produce
  candidates is not the capacity to produce warranted realizations, a
  rise in the first can lower the second
summary: >-
  A5 §§1 and 3 of the exchange "Explain Questions Answer Game" (ChatGPT,
  2026-11-28), on the owner's U3 ([CLAIM-1530](CLAIM-1530.md)): "assurance saturation".
  A5 calls quality assurance "itself productive", realizing "warranted
  confidence in an artifact". Checked with python3 -I
  (scratch/formal/s2a_assurance_saturation.py), with A5's
  d(e) = 1 − exp(−0.75e): at λ = 100, B = 400, q = 0.8 about 1.0
  inadequate artifacts escape (1.2% of those accepted); doubling λ gives
  8.9 (5.3%), the product of 2.0 from volume and 4.48 from halved effort,
  so A5's "compound rather than merely add" holds; with q = 0.6 as well,
  17.9 (12.9%). The record's [CLAIM-705](CLAIM-705.md) bounds timely review under overload
  at μ/λ; this claim is about what passes, not what is late. The wording is A's (ChatGPT, in the exchange "Explain Questions Answer Game"); adopting it is the owner's call.
---

<!-- inactive-ok-file: CLAIM-tmpmrmfy CLAIM-tmpt3kjd — new; CLAIM-1528 — Proposed -->

<!-- inactive-ok-file: CLAIM-1530 — filed from the same exchange, Proposed, Open or Deferred -->
<!-- inactive-ok-file: CLAIM-705 — Proposed, Deferred or Skimmed; the held entries it names -->

# CLAIM-1534: Under a fixed review budget, more submissions let through more inadequate work, by volume, quality and congestion together

## The claim

A5 §1: "An increase in the capacity to produce candidates is not
necessarily an increase in the capacity to produce trustworthy
realizations. Indeed, under certain conditions, it could cause the latter
to decline." The distinction is "between producing a candidate
realization and establishing its adequacy as a realization".

A5 §3's model: e = B/λ, and L = λ(1 − q)[1 − d(B/λ)]. "An increase in
production can therefore affect the system through three distinct
mechanisms": volume, quality, congestion, which "compound rather than
merely add". "The important result is that reliability can deteriorate
even without any change in the competence or diligence of individual
reviewers." Otherwise "the capacity imbalance has to be absorbed
somewhere: delay, rejection, additional assurance resources or increased
risk."

## The check

With d(e) = 1 − exp(−0.75e), A5's widget:

| λ | B | q | e | d | escaped | share of accepted |
|---|---|---|---|---|---|---|
| 100 | 400 | 0.8 | 4.0 | 0.950 | 1.0 | 1.2% |
| 200 | 400 | 0.8 | 2.0 | 0.777 | 8.9 | 5.3% |
| 200 | 400 | 0.6 | 2.0 | 0.777 | 17.9 | 12.9% |
| 400 | 400 | 0.8 | 1.0 | 0.528 | 37.8 | 10.6% |

Doubling volume with effort per artifact held fixed doubles L; halving
effort with volume held fixed multiplies it by 4.48; both together by
8.96, the product. The mechanisms multiply because L is a product of
volume, the inadequate share and the miss rate.

## What it does not say

That LLMs caused any rise in submissions; A5 §2: its NeurIPS figures
"[do] not establish that LLMs caused the submission growth". The model
is A's construction, and its functional form for d is stipulated.

## Note of 2026-12-06: the exchange "Contemporary Advertising Ecosystem", A35 §§III, 9-10

A35 applies this claim's mechanism to ad review, without citing it: "This
is precisely the mechanism we've discussed in relation to LLM-generated
pull requests and scientific peer review. A deceptive advertiser can
generate multiple candidate advertising artifacts. Each candidate creates
a demand on the platform's evaluative infrastructure. The cost of
generating an additional candidate need not equal the cost of adequately
investigating it" (exchange l.11397-11401). Before it, from Google's own
April 2026 Ads Safety Report as A gives it: over 8.3 billion ads blocked
or removed in 2025, 24.9 million advertiser accounts suspended, 602
million scam-associated ads removed; and A's caveat that the figures
"describe enforcement activity, not an independent estimate of the
prevalence of scam impressions": "enforcement volume and ecosystem safety
are distinct measurements" (l.11357-11389).

Two additions beyond this claim. The budget is not only throughput: "It
also concerns the distribution of relevant knowledge. A platform may lack
the specialized medical, linguistic, cultural or technical competence that
a particular creator or community possesses" (l.11420-11424), with a
February 2025 Documented investigation of misleading supplement ads aimed
at Vietnamese-speaking consumers; "Centralized screening and distributed
community evaluation need not be alternatives" (l.11430), which is
[CLAIM-tmpt3kjd](CLAIM-tmpt3kjd.md)'s ground. And the inadequate submissions can pay more to
be seen, [CLAIM-tmpmrmfy](CLAIM-tmpmrmfy.md). A35 §10 carries the cost on to [CLAIM-1528](CLAIM-1528.md). No
change proposed. The note is the assistant's (Claude, in this session),
reporting A's (ChatGPT's) text; adopting what it reports is the owner's
call.
