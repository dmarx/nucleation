---
number: 484
status: Open
formerly:
- LEAD-tmpigzu8
title: 'Read Kontonis, Ma and Tzamos on simple questions, with Hopkins, Kane and Lovett, Ben-Eliezer et al., Diakonikolas, Kane and Ma, and Hanneke''s star number, for how the query family fixes the cost of recovering a distinction'
short_label: "Read on query families"
stage: specified
delegation: agent
method:
- reading
urgency: low
priority: 40
tags:
- learning-theory
- mathematics
date: '2026-12-09'
line:
- formal-apparatus
- learning-and-inquiry
presupposes:
- LEAD-472
advances:
- QUESTION-110
- CLAIM-475
- CLAIM-1157
summary: >-
  The enriched-query works A2, A4 and A10 of the exchange "Paper
  Neighborhood Overview" (ChatGPT, 2026-12-09) name for how the questions
  a learner may ask change what it costs to learn: Kontonis, Ma and Tzamos
  (2024, [LIT-3891](../literature.d/LIT-3891.md)), Hopkins, Kane and Lovett (2020, [LIT-3928](../literature.d/LIT-3928.md)),
  Ben-Eliezer, Hopkins, Yang and Yu (2022, [LIT-4098](../literature.d/LIT-4098.md)), Diakonikolas, Kane
  and Ma (2024, [LIT-4152](../literature.d/LIT-4152.md)) and Hanneke on the star number and eluder
  dimension (2024, [LIT-3932](../literature.d/LIT-3932.md), which A10 ranks fourth for reading, anchored
  to [QUESTION-110](../questions.d/QUESTION-110.md)). All are registered Deferred and unread. They would
  give [LEAD-466](LEAD-466.md) its query parameter; ranked after the readings that test
  filed claims. The plan is the assistant's (Claude, in this session).
---

# LEAD-484: Read Kontonis, Ma and Tzamos on simple questions, with Hopkins, Kane and Lovett, Ben-Eliezer et al., Diakonikolas, Kane and Ma, and Hanneke's star number, for how the query family fixes the cost of recovering a distinction

## The plan

Read after [LEAD-472](LEAD-472.md), which reads inference dimension. For each work,
state the query family, the class, the query complexity with and without
the richer queries, and any separation (a class the richer family learns
cheaply and the poorer cannot). Read in this order.

1. Kontonis, Ma and Tzamos (COLT 2024), [LIT-3891](../literature.d/LIT-3891.md). Copy: arXiv 2405.07937.
   A2 and A4: region queries, and for any class of VC dimension d a query
   family of VC dimension at most 6d that labels n examples in O(d log n)
   queries, "moving the question from counting queries to the complexity
   of the query language". Check the bound and whether the query family's
   own complexity is charged as a cost.
2. Hopkins, Kane and Lovett (NeurIPS 2020), [LIT-3928](../literature.d/LIT-3928.md). Copy: NeurIPS
   proceedings and arXiv 1907.03816. Comparisons for halfspaces in higher
   dimension, under which distributional assumptions.
3. Ben-Eliezer, Hopkins, Yang and Yu (NeurIPS 2022), [LIT-4098](../literature.d/LIT-4098.md). Copy:
   NeurIPS proceedings and arXiv 2201.09433, CC BY. A4: derivative queries
   learn univariate polynomial threshold functions efficiently but not
   multivariate ones, a positive and a separation result.
4. Diakonikolas, Kane and Ma (NeurIPS 2024), [LIT-4152](../literature.d/LIT-4152.md). Copy: OpenAlex holds
   no record; the arXiv API lists arXiv 2501.00508, not checked. Label
   queries against membership queries, sampled points against constructed
   ones.
5. Hanneke (COLT 2024), [LIT-3932](../literature.d/LIT-3932.md). Copy: PMLR v247. The relations among
   star number, eluder dimension and the other dimensions of disagreement.

File a NOTE and a THEORY for each work read.

## Outcomes

- [QUESTION-110](../questions.d/QUESTION-110.md) asks for a cost of recovery relative to an encoding, a
  class of procedures and a success criterion. Separations that hold
  between query families for one class and encoding show that the query
  family must be fixed as well, whether as a fourth parameter or inside the
  procedure class; the dated note on [QUESTION-110](../questions.d/QUESTION-110.md) gives [LEAD-466](LEAD-466.md) its
  answer to step 4. A dimension of disagreement that bounds recovery cost
  for every query family alike would say the opposite.
- [CLAIM-475](../claims.d/CLAIM-475.md): a result that charges the complexity of the query language
  (Kontonis et al.) is a formal case of a bound on what can be asked, not
  only on answers, against its `defeated_if` (a); say whether the charge
  is one the learner pays or one the designer pays.
- [CLAIM-1157](../claims.d/CLAIM-1157.md): where richer queries lower query count while raising the
  cost of answering each query, say which coupling joins asking and
  answering: a common budget, a bottleneck or a sequential dependence. A
  trade with none of them would be its defeater.
