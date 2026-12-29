---
number: 1384
status: Proposed
formerly:
- CLAIM-tmp9wy8u
title: 'Link farms are self-amplification through cyclic grants, and trust seeds are its remedy'
short_label: "Link farms self-amplify"
statement: >-
  Link-based ranking treats a link as a grant of authority and computes
  authority by damped recursive delegation, so link farms, rings of pages
  linking to one another, are CLAIM-282's self-amplification through
  reciprocal and cyclic grants, which forbidding self-links does not stop;
  and the remedy CLAIM-282 gives, allocation from budgets fixed
  independently of outgoing grants, is the logic of trust-seeded ranking, in
  which authority flows from a seed set the farm cannot enter by linking
version: 1
role: thesis
warrant: interpretive
defeated_if: >-
  Link farms that gain rank without cycles or reciprocal links, so that
  cyclic grants are not their mechanism; or a trust-seeded ranking that link
  farms defeat by linking alone, without acquiring links from the seed set.
tags:
- search-and-ranking
- economics
- learning-theory
date: '2026-11-27'
line:
- learned-structure
- distributed-agency
- gamed-evaluators
answers:
- QUESTION-549
rests_on:
- CLAIM-282
summary: >-
  Filed at the owner's "SEO as a strategic game" (2026-11-27). [CLAIM-282](CLAIM-282.md)
  (Active) was filed about operators delegating authority, not about the
  web. This claim reads PageRank as its damped recursive delegation, and
  trust-seeded ranking as its one-hop remedy. That trust-seeded ranking
  works this way is the assistant's recollection of the TrustRank idea, to
  be checked. The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
---
<!-- pattern-ok-file: retired-citations CLAIM-1381 — Open or new; the question and the claim on what ends the game -->

# CLAIM-1384: Link farms are self-amplification through cyclic grants, and trust seeds are its remedy

## The claim

PageRank treats a link as a vote, and a vote from a page is weighted by that
page's own rank: authority by damped recursive delegation. [CLAIM-282](CLAIM-282.md) says
what follows. Forbidding self-granting does not stop an operator amplifying
its own authority, since reciprocal and cyclic grants recycle authority back
to it. A link farm is exactly that: pages linking in rings, each lending the
others authority that returns.

[CLAIM-282](CLAIM-282.md)'s remedy is allocation within an epoch from budgets and baselines
fixed independently of outgoing grants. Then an operator's authority is
exactly independent of its own grants. Trust-seeded ranking, as the
assistant recalls it, has this shape. Authority starts at a seed set of
pages judged by hand and flows outward. A farm can link among itself as much
as it likes, and it gains nothing it did not receive from outside its ring.

## What it does not say

That trust seeds end the game. The game moves to acquiring links from
trusted pages, which costs more, as [CLAIM-1381](CLAIM-1381.md) says an effect of quality
should.
