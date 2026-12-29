---
number: 421
status: Open
formerly:
- LEAD-tmpgrnb1
title: 'Measure whether open-source reward signals favour novel work over maintenance'
short_label: "Test open-source rewards"
stage: idea
delegation: human
method:
- empirical
- operationalization
tags:
- software-engineering
- economics
- social-science
date: '2026-12-06'
line:
- will-organization
- dependence-and-domination
advances:
- CLAIM-1886
- CLAIM-1896
summary: >-
  A21 §4 of the exchange "Contemporary Advertising Ecosystem" (ChatGPT,
  2026-12-06) asks for an investigation it does not design: "whether these
  mechanisms disproportionately reward novelty, visible production and
  adoption relative to maintenance, verification and governance". Its
  hypothesis: "The open-source community may want sustainable
  infrastructure while continually reproducing an environment that
  favors novelty consumption and production." It would test
  [CLAIM-1886](../claims.d/CLAIM-1886.md) in open source and is the open-source case of the
  owner's [CLAIM-1896](../claims.d/CLAIM-1896.md) (an environment of immediately available options
  short-circuits an endorsed pursuit). Stage idea; the first design below
  is the assistant's. The question is A's (ChatGPT, at A21 of the exchange
  "Contemporary Advertising Ecosystem"), and the design is the
  assistant's (Claude, in this session); adopting either is the owner's
  call.
---

# LEAD-421: Measure whether open-source reward signals favour novel work over maintenance

## The question (A21 §4)

"GitHub stars, visible contribution histories, launch announcements,
demonstrations and professional recognition can all potentially
influence this allocation. We should investigate whether these
mechanisms disproportionately reward novelty, visible production and
adoption relative to maintenance, verification and governance."

A's table sets "Endorsed pursuit" (maintain reliable software, improve
documentation, reduce technical debt, secure dependencies, establish
governance) against "Immediately rewarding activity" (new features,
frameworks, architectures, projects). "None of the activities on the
right is intrinsically undesirable."

## A first design (the assistant)

Classify contributions in a sample of widely used repositories as new
work (features, new projects) or maintenance work (fixes, documentation,
dependency updates, security, review). Compare the rewards each class
receives: stars and forks gained in the following weeks, sponsorship
started, maintainer status granted, and hiring signals where public. Hold
project and contributor fixed. The claim predicts lower reward per unit
of effort for maintenance. Effort is the hard measure. Review time and
lines changed are proxies, and their choice should be written down before
the data are read.
