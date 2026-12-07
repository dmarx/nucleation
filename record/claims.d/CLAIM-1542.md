---
number: 1542
status: Proposed
formerly:
- CLAIM-tmpxxoox
title: 'Displaced quality assurance crowds out the higher-order curation the same reviewers were to do'
version: 1
role: thesis
warrant: interpretive
defeated_if: >-
  Evidence that reviewers' comparative and architectural judgement, the
  ranking of adequate papers by significance or the review of design and
  maintainability, does not fall as the share of their time spent finding
  elementary errors rises, their total time held fixed; or that the two
  draw on separate budgets.
tags:
- software-engineering
- epistemology
- society-and-governance
date: '2026-11-28'
line:
- scholarly-publishing
- readiness
works:
- political-economy-of-alignment
- organizational-origins-of-misalignment
rests_on:
- CLAIM-1530
complements:
- CLAIM-1288
- CLAIM-1393
- CLAIM-1485
uses:
- TERM-202
- TERM-200
statement: >-
  Peer review and code review combine quality assurance, whether a
  contribution is adequately warranted, with curation, allocating
  recognition and attention among adequate contributions or judging
  architecture and maintainability; when producers displace assurance onto
  the reviewer, the reviewer's time goes to establishing elementary
  adequacy and the higher-order curation is crowded out; and beside this
  generative saturation stands generative favouritism, production
  optimizing for the signals that win curatorial favour, which can occur
  even when every artifact passes quality assurance
summary: >-
  A9 §9 of the exchange "Explain Questions Answer Game" (ChatGPT,
  2026-11-28), "curatorial crowding out" in A9 §12, joining the owner's U3
  ([CLAIM-1530](CLAIM-1530.md)) and the owner's split between quality assurance and
  curation ([DISTINCTION-009](../distinctions.d/DISTINCTION-009.md)): "The producer has displaced QA costs
  onto a consumer who was also supposed to perform curation." The
  crowding is [CLAIM-1288](CLAIM-1288.md)'s structure, reactive work consuming a shared
  budget's transformative share; generative favouritism is the record's
  gamed-evaluator structure with the producer as optimizer
  ([CLAIM-1393](CLAIM-1393.md)). The wording is A's (ChatGPT, in the exchange "Explain Questions Answer Game"); adopting it is the owner's call.
---

<!-- inactive-ok-file: CLAIM-1497 — Proposed; the compounding A23 §VII.3 joins to it -->

<!-- inactive-ok-file: CLAIM-1530 DISTINCTION-009 — filed from the same exchange, Proposed, Open or Deferred -->
<!-- inactive-ok-file: CLAIM-1288 CLAIM-1393 CLAIM-1458 — Proposed, Deferred or Skimmed; the held entries it names -->

# CLAIM-1542: Displaced quality assurance crowds out the higher-order curation the same reviewers were to do

## The claim

A9 §9: "Peer review, for instance, ordinarily combines two different
functions: Assurance: determining whether a contribution is adequately
warranted. Curation: allocating scientific recognition and attention
among contributions. A conference reviewer who spends all their time
discovering fundamental errors in submitted papers has little remaining
capacity to compare the significance of otherwise adequate
contributions." "Similarly, a code reviewer forced to reconstruct the
developer's intention and establish elementary correctness loses the
capacity to evaluate architectural coherence, alternative approaches and
long-term maintainability." "This suggests a new mechanism: **QA burden
displacement crowds out higher-order curatorial activity.**"

| Pathology | Mechanism |
|---|---|
| Generative saturation | Candidate production overwhelms QA and curatorial capacities. |
| Generative favoritism | Production increasingly optimizes for the signals that attract curatorial favor. |

"The second can occur even when every individual artifact satisfies the
applicable QA requirements."

## Its relation to the record

- **[CLAIM-1288](CLAIM-1288.md)**: reactive work and transformative engineering on one
  budget, the reactive taking precedence. Here assurance is the reactive
  work and curation the part consumed.
- **[CLAIM-1393](CLAIM-1393.md)**: what is selected against a bounded evaluator's
  verdicts acquires its cheap signals. Generative favouritism is that,
  with producers optimizing against curators (A9 §8: researchers to
  conference criteria, publishers to recommenders, websites to search
  engines), which the record holds for search in [CLAIM-1458](CLAIM-1458.md).

## Note of 2026-11-28: the lead's reconciliation of the filing's sections

<!-- inactive-ok-file: CLAIM-1483 ARG-272 CLAIM-1485 — Proposed; filed in the same pull request, from another section of the exchange -->

This claim (A9 §9) and [CLAIM-1485](CLAIM-1485.md) (A15 and A18) were filed by
different sections of the same exchange and state one mechanism: a
shared review budget is taken up by assurance work, and the
comparative or curatorial judgement the same reviewers were to supply
goes undone. They are now marked as complements. The condition that
[CLAIM-1483](CLAIM-1483.md) finds in A18's toy model, and that [ARG-272](../arguments.d/ARG-272.md) makes
explicit, applies here too: displaced assurance crowds out curation
only if assurance takes priority within the budget. Under a fixed
split, both kinds of work dilute together as the number of
submissions grows, and neither crowds out the other. Whether
assurance takes priority in conference reviewing or code review is
an empirical question, and this claim's `defeated_if` should be read
with that in mind. The wording is the assistant's (Claude, in this
session); adopting it is the owner's call.

## Note of 2026-12-06: the exchange "Contemporary Advertising Ecosystem", A23 §VII.2, A25 §6 and A35 §8

Three applications, each faithful to the claim's second pathology,
generative favouritism.

- A23 §VII.2, coding assistants: "In an LLM-mediated ecosystem,
  open-source projects may increasingly optimize for being selected by
  coding assistants." "But the criteria favoring a project in generated
  software need not coincide with the criteria that make it secure,
  maintainable or responsive to its community." A23 §VII.3 joins it to
  [CLAIM-1497](CLAIM-1497.md)'s compounding.
- A25 §6, campaign finance, as "a political analogue of generative
  favoritism": a table of levels of influence (electoral, curatorial,
  organizational, developmental, constitutional), and "whether political
  institutions adapt to the criteria through which they acquire the
  resources necessary to remain viable".
- A35 §8 (exchange l.11337-11349), creators under advertiser suitability:
  "productive processes develop in response to the criteria through which
  their resources are allocated. The outcome can be a form of
  **generative favoritism**".

Bearing: the claim states favouritism for producers optimizing against
curators. A applies it wherever resources are allocated by criteria that
producers can learn. That generalization is A's, and the claim's
reviewer-capacity half is not used in any of the three. No change
proposed. The note is the assistant's (Claude, in this session), reporting A's (ChatGPT's) text; any change it proposes waits on the owner.
