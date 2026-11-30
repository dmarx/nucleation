---
number: 1530
status: Proposed
formerly:
- CLAIM-tmpf63mn
title: 'Cheap generation moves the work of showing that a problem was solved from the producer to the reviewer'
version: 1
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

<!-- inactive-ok-file: CLAIM-1405 CLAIM-1244 CLAIM-705 THEORY-1651 — Proposed, Deferred or Skimmed; the held entries it names -->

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
