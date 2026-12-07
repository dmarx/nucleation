---
number: 1530
status: Active
formerly:
- CLAIM-tmpf63mn
title: 'Cheap generation moves the work of showing that a problem was solved from the producer to the reviewer'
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
  Evidence that where LLM assistance cuts the cost of producing candidate
  work, the reviewer's share of the work of establishing that the work is
  adequate does not rise, with the work's difficulty and the review
  process held fixed, for example matched studies of code review in which
  reviewer time per change, defects found in review and defects escaping
  it do not move with assisted authorship; or an argument that the
  producer's own verification was never part of what review presupposed.
tags:
- software-engineering
- social-science
- epistemology
date: '2026-11-28'
line:
- scholarly-publishing
- distributed-agency
works:
- organizational-origins-of-misalignment
complements:
- CLAIM-1405
- CLAIM-1244
statement: >-
  Where language models make candidate work cheap to produce, conference
  submissions and code alike, the work of establishing that the problem
  was actually solved can pass from the producer, who used to submit work
  it had made trustworthy, to the reviewer, whose bandwidth is bounded, so
  that reliable quality assurance fails at review even when each producer
  is more productive
summary: >-
  The owner's, U3 of the exchange "Explain Questions Answer Game" (ChatGPT,
  2026-11-28): "a potentially illuminating case for analysis could be
  reliable quality assurance in the age of LLMs", with two cases, ML
  conference reviewers "becoming overwhelmed with papers that stress their
  bandwidth to review effectively", and software teams "over-utilizing
  LLMs to generate sloppy code which passes the burden of ensuring the
  problem was actually solved to the code reviewer rather than relying on
  the developer to submit trustworthy code". A5 §2 names the mechanism
  "assurance burden displacement". The record holds that who pays to make
  work legible is an allocation ([CLAIM-1405](CLAIM-1405.md)) and that the monitoring a
  reliance makes unnecessary can be divested by one side ([CLAIM-1244](CLAIM-1244.md)); it
  held no claim that cheap generation shifts the work of assurance
  downstream. The claim is the owner's; the filing's wording.
---
<!-- inactive-ok-file: CLAIM-1436 — Proposed; cited in the note of 2026-12-06 -->
<!-- inactive-ok-file: CLAIM-1528 — Proposed; cited in the note of 2026-12-02 -->

<!-- inactive-ok-file: CLAIM-1405 CLAIM-1244 CLAIM-705 THEORY-1651 — Proposed, Deferred or Skimmed; the held entries it names -->
<!-- inactive-ok-file: CLAIM-1539 CLAIM-1542 CLAIM-730 CLAIM-1524 — Proposed; cited in the note of 2026-12-02 -->

# CLAIM-1530: Cheap generation moves the work of showing that a problem was solved from the producer to the reviewer

## The claim

U3, the owner's: reliable quality assurance in the age of LLMs, in two
cases. Reviewers at ML conferences are "becoming overwhelmed with papers
that stress their bandwidth to review effectively". Software teams
over-use LLMs "to generate sloppy code which passes the burden of
ensuring the problem was actually solved to the code reviewer rather than
relying on the developer to submit trustworthy code".

The mechanism the second case names is a move of work, not only a rise in
volume: establishing that a candidate does what it was meant to do was
the producer's job, and the arrangement that review depends on assumed
it had been done. A5 §2 calls this "assurance burden displacement: a
redistribution of the labor required to establish adequacy from the
originating process to downstream processes", and observes that "the
reviewer ... [is] not supposed to reproduce the entire process of
establishing that the artifact is adequate".

## Its neighbours

- **Who pays the cost of legibility** ([CLAIM-1405](CLAIM-1405.md)): writer or reader
  carries the load of making work intelligible to an authority. This
  claim is about a different cost, the cost of establishing that the work
  is adequate, which can be unpaid by the writer and still fall on the
  reader.
- **Divested regulatory capacity** ([CLAIM-1244](CLAIM-1244.md)): one side of a reliance
  stops monitoring and verifying because the other carries it. Here the
  side that stops is the producer and the one that bears it is the
  reviewer.
- **Overloaded review** ([CLAIM-705](CLAIM-705.md)): when work arrives faster than review
  can resolve it, at most a share μ/λ is resolved in time.
- **The record's reading of LLMs in review** ([THEORY-1651](../theory.d/THEORY-1651.md)): LLM-modified
  text in up to 17% of ML conference reviews, on the reviewer's side of
  the same pressure.

## What it does not say

That LLM assistance always displaces assurance. A5 §10 reports studies,
not identified here, that found no fall in effort and more testing after
adoption; the claim is of a mechanism whose conditions are open
([LEAD-327](../leads.d/LEAD-327.md)). Nor that the conference case is caused by LLMs: A5 §2
says its submission figures "do not establish" that.

## Note of 2026-12-02: the exchange "Propose Executive Summaries", A34 §§8.4, 11.3 and 11.4

**Uncredited use.** A34's manuscript draft uses this claim at §11.3 ("Local
productivity and organizational cost"). Its table has illustrative hours:
conventional development 8 + review 2 + repair 1 = 11; "Automated
generation with displaced assurance" 2 + 6 + 5 = 13; "Automated generation
with retained assurance" 4 + 1.5 + 0.5 = 6. Its reading: "the producer's
measured productivity improves while total organizational effort
increases. Work required to establish adequacy has moved downstream." The
body cites only [CLAIM-760](CLAIM-760.md), and the source notes list this claim among the
"Proposed integrations" as "Displaced assurance work". The idea is the
owner's (U3 of "Explain Questions Answer Game"); A34 does not say so.

**A's generalization**, at §8.4 and §11.4. Governing a service is itself a
service with resource requirements: "An organization can increase its
productive throughput faster than it increases its ability to evaluate,
coordinate or correct that production." And: "If the rate at which
candidate realizations are produced exceeds the organization's maintained
capacity to establish their adequacy, increased production can create an
assurance obstruction." A's conclusion: "The development of productive
capability and the development of governing capability are distinct
achievements". That makes this claim one case of a rate difference between
production and governance. [CLAIM-730](CLAIM-730.md) (a fast process outruns a slow rule)
and [CLAIM-1524](CLAIM-1524.md) (evaluation as a recursive game) are the held neighbours;
[CLAIM-1539](CLAIM-1539.md) and [CLAIM-1542](CLAIM-1542.md) are its held consequences.

The generalization is A's (ChatGPT, at A34 of the exchange "Propose
Executive Summaries") and is not filed as a claim. It would rest on this
claim and on [CLAIM-730](CLAIM-730.md). Filing it is the owner's call. The note's wording
is the assistant's (Claude, in this session).

## Note of 2026-12-02: the exchange "Philosophical Discourse on Care Transfer", A12 §14

A12 §14, on the owner's U7, cites this claim ("your observation", rightly:
it is the owner's) with [CLAIM-1528](CLAIM-1528.md), and states the displacement in terms
of the exchange's duty of justification: "The producer has potentially
made their own investigative labor unnecessary without making the
investigation itself unnecessary." Submitting a contribution "often
presupposes that the producer has investigated the problem, understood the
proposed solution, checked it against relevant conditions, and acquired
some ability to answer questions about it", and "When production is
automated, those expectations may remain institutionally operative even
though the process that previously fulfilled them has changed." Hence
automation "must also be evaluated through whether it preserves the
assurance relationships upon which subsequent collaborators depend."

Bearing: an extension, A's. It ties this claim to justificatory
stewardship ([TERM-217](../terms.d/TERM-217.md)): the producer's assurance is the justification
owed to the successor, here the reviewer, as in [CLAIM-1671](CLAIM-1671.md)'s handover.
A also cites a 2025 CHI study of knowledge workers shifting toward
verification, and says rightly that "Its evidence is self-reported rather
than proof of long-term skill decay"; the work is registered separately.
A's conjecture that the best automation targets "reducing the burden of
establishing justified trust" is [LEAD-347](../leads.d/LEAD-347.md), which advances this claim.
No change proposed. The note is the assistant's (Claude, in this session),
reporting A's (ChatGPT's) text.

## Note of 2026-12-06: the exchange "Contemporary Advertising Ecosystem", A13 §6

A13 §6 (exchange l.3540-3554), at the owner's U10 ("relate to the
want-like distinction, the collapse of investigative journalism, and the
rise of authoritarianism"), sets "production constrained by
truth-seeking" against "production selected for motivational efficacy"
and cites this claim: "The distinction also relates to the record's
account of assurance-burden displacement in CLAIM-1530. An organization
attempting to establish the accuracy of a claim must bear substantial
epistemic costs that an organization interested principally in
circulating the claim need not bear to the same extent." A13's candidate
B, "Asymmetric epistemic selection" (l.3781), says it "Connects
[CLAIM-1522](CLAIM-1522.md), [CLAIM-656](CLAIM-656.md) and CLAIM-1530." The use stretches the claim. This
claim is about work moving from the producer of an artifact to its
reviewer; A's point is a difference in cost between two producers
competing for distribution, and nothing moves onto a reviewer. The
nearer held entry is [CLAIM-1436](CLAIM-1436.md): "because producing a claim costs less
than checking it, an influencer who can produce cheaply ... shifts the
load of legibility onto the evaluator", with "firehose propaganda" among
its flooding tactics. The claim is unchanged.
