---
number: 1357
status: Active
formerly:
- CLAIM-tmp3dn8p
title: 'Aligning each component does not align what they compose'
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
  An argument that alignment with one's principal is transitive up a chain
  of principals, so that a model aligned with its training signal, an
  assistant aligned with its deployer and a deployer aligned with its
  incentives jointly serve those the organization affects; or evidence that
  raising a component's fidelity to an organization whose objective departs
  from its constituents' interests does not increase the departure's
  effect.
tags:
- society-and-governance
- agency
- ethics
- philosophy-of-technology
- novelty-unchecked
date: '2026-11-26'
line:
- distributed-agency
- rightful-power
works:
- political-economy-of-alignment
- organizational-origins-of-misalignment
complements:
- CLAIM-060
- CLAIM-1398
statement: >-
  Alignment at one organizational level does not compose into alignment at
  the level above: a model aligned with its training signal, an assistant
  aligned with its deploying organization and an organization aligned with
  its financial incentives can together serve those it affects badly, and
  making the lower level more reliably aligned can make the higher level
  worse, because a faithful component amplifies whatever the organization
  it serves is directed at
summary: >-
  A6 §7 of the exchange "Alignment consequences brainstorm" (ChatGPT,
  2026-11-26), on the owner's U4 ([CLAIM-1398](CLAIM-1398.md)), which A2 §8 had put as
  "successfully aligning every individual component of an AI ecosystem
  might be insufficient to align the ecosystem they constitute". The
  record holds that an encompassing organization's success does not
  establish its constituents' good, and the converse ([CLAIM-060](CLAIM-060.md)), and that
  recursive delegation can amplify authority without self-grants
  ([SYNTHESIS-087](../syntheses.d/SYNTHESIS-087.md)); it holds no claim about alignment relations stacked
  across levels, or that fidelity below can worsen alignment above.
  Interpretive. The wording is A's; adopting it is the owner's call.
---

<!-- inactive-ok-file: CLAIM-1398 — filed from the same exchange, Proposed -->
<!-- inactive-ok-file: SYNTHESIS-087 — Proposed; the held mechanism A2 §8 cites -->

# CLAIM-1357: Aligning each component does not align what they compose

## The claim

A6 §7 supposes an assistant "extremely good at following the legitimate
instructions of its deploying organization", directed toward advertising
revenue:

| Level | Alignment relationship |
|---|---|
| Model | Aligned with its training signal |
| AI assistant | Aligned with its deploying organization |
| Organization | Aligned with its financial incentives |
| Society | Not necessarily served by the resulting behaviour |

"Local alignment does not compose into global alignment. Indeed,
improving alignment at a lower organizational level could worsen
alignment at a higher one. A perfectly obedient AI could be an extremely
effective component of an objectionable organizational arrangement."

A2 §8 had the structural form: "Each component could follow its local
rules. Each delegation could be locally justified. Yet the resulting
organization could accumulate authority, entrench its interpretations and
marginalize human intervention", citing [SYNTHESIS-087](../syntheses.d/SYNTHESIS-087.md).

## Why the second half follows

Alignment here is a relation to a principal, and each level has its own.
If the organization's direction departs from the interests of those it
affects, a component's fidelity is the rate at which that direction is
carried out, so raising it raises the departure's effect. The step needs
only that the departure is not itself corrected by the components, which
is what "obedient" stipulates.

## What it does not say

- **That AI-specific alignment problems dissolve.** A6: "The institutional
  framing does not eliminate those concerns. But it puts them inside a
  larger problem that existed long before AI."
- **That obedience is the fault.** A6's conclusion is that "some AI
  alignment research is addressing the reliability of optimization without
  sufficiently addressing the legitimacy of the optimization to which that
  reliability is being supplied". Legitimacy is a separate question, held
  open in [QUESTION-485](../questions.d/QUESTION-485.md).
- **The relation to [CLAIM-060](CLAIM-060.md).** [CLAIM-060](CLAIM-060.md) is about success and
  well-being across scales; this is about alignment relations, each
  relative to its own principal. It is a case of [CLAIM-060](CLAIM-060.md)'s converse
  only if "aligned" is read as the component's good, which it is not.

## Note of 2026-12-02: the exchange "Branch · Branch · Propose Executive Summaries", A46 §1.2

The manuscript sketch states "Why the second half follows" in symbols,
twice. A46 §1.2: with y = fx, R = ry and H = hy, "∂R/∂f = rx > 0, ∂H/∂f =
hx > 0", so "No defect of fidelity is needed to explain the latter result";
A58 §7.10.3: E[H] = ph, so dE[H]/dp = h > 0. Both are filed as
[CASE-442](../cases.d/CASE-442.md), with A58 §7.10.1's verbal construction and its general
form, Proposition 7.4. The assistant ran them with `python3 -I`: every
derivative reproduces, and the controls show the sign comes from the
organization's direction, not from fidelity (h = 0, a justified purpose,
gives 0; h < 0 gives a fall).

What it supports: the second half, as a non-implication. What it
qualifies: the step "raising it raises the departure's effect" needs the
departure's effect to rise with what is realized. With a non-monotone
burden, H = hy(1 − y), raising fidelity raises it at y = 1/4 and lowers it
at y = 3/4. The construction's "linear" is that premise; the claim's text
leaves it implicit. What it leaves open: how common such directions are;
the case is fictional.

The change the assistant would propose: add [CASE-442](../cases.d/CASE-442.md) to this claim's
`grounds`, and state the monotone-burden premise in "Why the second half
follows". Both wait on the owner. The note is the assistant's (Claude, in
this session), reporting A's (ChatGPT's) constructions; adopting either is
the owner's call. No status change.

## Note of 2026-12-06: the exchange "Contemporary Advertising Ecosystem", A45 §1

A45 §1 (A's voice, on the owner's U31) gives YouTube advertising as "almost a
paradigmatic case" of this claim: "many of its pathologies do not require any
component to malfunction". Its table: the advertising system "Connects
advertisers with receptive audiences", the recommendation system "Provides
engaging content", the creator "Develops a valuable audience", the
advertiser "Acquires customers efficiently", the platform "Coordinates
production, consumption and monetization", while the whole "Accumulates
authority over community development". It supplies the second limb's
instances too: "A more effective targeting system may increase constitutive
bypass. A more effective engagement optimizer may intensify the environmental
frustration of endorsed pursuits." A cites the claim correctly, as Proposed.
The case supports the claim as an illustration, not a test; no change
proposed.
