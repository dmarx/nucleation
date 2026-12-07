---
number: 1606
status: Active
formerly:
- CLAIM-tmpk2xsa
title: 'Alignment names six questions, and the first three do not settle the rest'
statement: >-
  What is called the alignment of an AI system bundles six separable
  questions, objective fidelity, generalization, principal fidelity,
  normative adequacy, jurisdiction and constitutional integrity; the first
  three are fidelity to a given objective or principal and the last three
  ask whether that objective or principal, and the scope and safeguards of
  its authority, are right, so success on the first three does not settle
  the last three, and a more faithful component can make the arrangement it
  serves worse
version: 3
history:
- version: 2
  date: '2026-12-05'
  note: >-
    Flagged at the owner's direction of 2026-12-05 (ADR-171):
    novelty-unchecked: proposed for publication, and no one has
    checked whether others have written it. No other change.
- version: 3
  date: '2026-12-07'
  note: >-
    Active in the promotion review of 2026-12-07 (ADR-tmp0ao99; the
    curation entry of 2026-12-07 08:56), at the owner's word: "promote the
    652". A manuscript's argument works it in, so its wording is adopted,
    and the review found nothing on the record against holding it.
role: thesis
warrant: interpretive
defeated_if: >-
  A showing that, under conditions that hold for deployed systems, success
  on one of the first three questions entails success on one of the last
  three (that serving the principal faithfully makes the principal's
  demands justified, bounds their jurisdiction or keeps the system from
  undermining its constraints); or that two of the six are one question by
  any criterion that separates them, so the list double-counts.
tags:
- society-and-governance
- philosophy-of-technology
- ethics
- agency
- novelty-unchecked
date: '2026-12-02'
line:
- distributed-agency
- rightful-power
works:
- organizational-origins-of-misalignment
rests_on:
- CLAIM-1357
complements:
- CLAIM-1375
uses:
- TERM-181
summary: >-
  A25 §3 of the exchange "Propose Executive Summaries" (ChatGPT,
  2026-11-30), after the owner's U12 asked A to develop "we have been
  placing too much of the alignment problem inside the model". It splits
  the alignment question by [CLAIM-1357](CLAIM-1357.md)'s non-composition. The argument for
  the split, and the gap note, are the assistant's. The wording is A's
  (ChatGPT, at A25 of the exchange "Propose Executive Summaries"); adopting
  it is the owner's call.
---

<!-- inactive-ok-file: CLAIM-1355 — Proposed; the rates claim cited in the note of 2026-12-02 -->
<!-- inactive-ok-file: CLAIM-1357 CLAIM-1375 TERM-181 CLAIM-1398 — Proposed; the claim it rests on, the claim and term it sits beside, and the owner's paperclip claim -->

# CLAIM-1606: Alignment names six questions, and the first three do not settle the rest

## The claim

A25 §3 of the exchange "Propose Executive Summaries" (ChatGPT,
2026-11-30). A supposes "an AI assistant ... employed by a company to
increase customer retention". If the company "is directed toward creating
dependence, discouraging exit or manipulating customer preferences,
improving the assistant's alignment with the organization could make the
encompassing arrangement worse. The model's disobedience is not the source
of the problem. Its obedience may amplify the problem." It then separates
"several different questions that are often bundled into AI alignment":

| Alignment problem | Question |
|---|---|
| Objective fidelity | "Does the system pursue what it was trained to pursue?" |
| Generalization | "Does that pursuit remain appropriate in unfamiliar circumstances?" |
| Principal fidelity | "Does the system serve the party directing it?" |
| Normative adequacy | "Are the principal's demands themselves justified?" |
| Jurisdiction | "Which decisions should those demands govern?" |
| Constitutional integrity | "Can the system undermine the arrangements constraining it?" |

"These are not reducible to a single scalar measure of alignment. In
particular, success on the first three cannot establish success on the
latter three."

It rests on [CLAIM-1357](CLAIM-1357.md) (Proposed): aligning each component does not align
what they compose. Jurisdiction is [TERM-181](../terms.d/TERM-181.md)'s sense (Proposed). [CLAIM-1375](CLAIM-1375.md)
(Proposed) makes the same cut for a governing metric. Its first two
failures are failures of the measure, and its last two (jurisdictional and
constitutional) are failures of the measure's standing.

## Why the first three do not settle the rest (the assistant)

A gives the conclusion without the step. The step is as follows. Each of
the first three questions is fidelity relative to something taken as
given: the objective, the objective in new circumstances, the principal.
Each of the last three puts what was taken as given in question: whether
the principal's demands are justified, how far they reach, and whether the
system can loosen what constrains it. An answer that holds its reference
point fixed cannot evaluate that reference point. That is why the retention
assistant can pass the first three and fail the last three, and why its
better fidelity transmits the failure.

## What it does not derive (the assistant)

A gap. A does not show that the six are exhaustive or that they are
independent of one another. Generalization is still fidelity to the
objective in new conditions, so it may belong with objective fidelity
rather than standing as a sixth question. Constitutional integrity, as A
words it, is a capacity of the system, while normative adequacy and
jurisdiction are properties of the principal's demands. The list is not
stable across the exchange either. A27's abstract, drafted from the same
material, names five different properties, "objective satisfaction,
normative warrant, practical authority, epistemic legibility and corrective
capacity", and says "these properties do not establish one another". The
claim is therefore filed for the split between fidelity to a given
reference and the standing of that reference, which the step above
supports. The six-way list is A's illustration of the split, not a
taxonomy the record holds.

## What it does not say

That model-level alignment is unimportant. The first three questions
remain real requirements. The owner's paperclip claim, [CLAIM-1398](CLAIM-1398.md), is the
motivating instance: the danger lies in which objectives may act on
significant levers, not in the optimizer's infidelity.

## Note of 2026-12-02: the exchange "Branch · Branch · Propose Executive Summaries", A58 §7.31 and A71 §13.2.4

This note compares, in the assistant's voice, two more lists from the
branch of the exchange (ChatGPT, 2026-11-30 to 2026-12-01) with this
claim's six questions. The outline (F31) cites the four levels as A56
§13.2.4; the turn is A71.

| This claim's six | A58 §7.31's six kinds | A71 §13.2.4's four levels |
|---|---|---|
| Objective fidelity, generalization | Realizational ("fails to perform the activity it is appropriately assigned"; shortcuts) | Objective fidelity |
| — | Specification ("The assigned criterion does not adequately represent the purpose") | — |
| Principal fidelity | — | Service adequacy ("realizations appropriately serve the declared demands") |
| Normative adequacy, jurisdiction | Jurisdictional ("influence lacks appropriate authorization or warrant") | Organizational legitimacy ("the arrangement of authority, burdens and protections is justified") |
| Constitutional integrity | Constitutional (the arrangement "compromises the means" of evaluation and revision) | — |
| — | Compositional | — |
| — | Developmental ("cuts across the others") | Developmental alignment ("through changing circumstances") |

The split this claim is filed for survives both lists. Every item sorts to
one side, fidelity to a given reference or the standing of that reference,
except compositional and developmental misalignment. Specification needs a
word:

- **Specification** is fidelity one level up: the criterion's fidelity to a
  purpose taken as given. It falls on the first side.
- **Compositional misalignment** is not a question about one component. It
  is [CLAIM-1357](CLAIM-1357.md)'s non-composition, which this claim rests on. A58 makes it a
  kind; this claim treats it as the reason the first three questions do not
  settle the rest.
- **Developmental misalignment, or alignment,** is a different axis. A58
  says it "cuts across the others", and A71 makes it a trajectory. It says
  when a relation that held can cease to hold, which is [CLAIM-1355](CLAIM-1355.md)'s
  uneven development. It is not a further question beside the six.

Two gaps noted above are partly answered:
- **Constitutional integrity "as A words it, is a capacity of the
  system".** A58 makes it a property of the arrangement, which puts it with
  normative adequacy and jurisdiction.
- **Normative adequacy and jurisdiction.** A58 and A71 each merge them into
  one item, which supports the doubt above that the six are independent.

None of the three lists is shown exhaustive, and A58 §7.31.7 says so: "The
categories are not exhaustive or mutually exclusive." The proposed change,
which waits on the owner, is to keep the two-sided split as the claim and
to tell the three lists as views on it. Two additions would go in "What it
does not derive": composition as the mechanism, and development as the
time axis. No status or statement change.
