---
status: Active
status_note: >-
  read in full 2026-12-03 ([NOTE-tmpho0ot](../notes.d/NOTE-tmpho0ot.md)) from the authors' copy on
  Sutton's publications page; the founding paper on predictive state
  representations, the action-conditional form of the predictive-state
  construction the record holds as [TERM-062](../terms.d/TERM-062.md)
title: 'Predictive Representations of State'
version: 2
history:
- version: 1
  date: '2026-12-03'
  note: >-
    Filed, not read, from the synthesis the owner pasted on 2026-12-03,
    which offers PSRs as "an established mathematical framework" for its
    developmental predictive state. Checked against the NeurIPS
    proceedings page, which lists Littman and Sutton only; the paper,
    its PDF metadata and Sutton's page list three authors, Singh included.
    Not held on the record or in any open pull request; named in passing
    in the curation entry of 2026-10-31 and in NOTE-1091.
- version: 2
  date: '2026-12-03'
  note: >-
    Read in full from http://incompleteideas.net/papers/LSS-02.pdf (7 pp.),
    cross-checked against the publisher's scan on proceedings.neurips.cc
    (NOTE-tmpho0ot). Page range 1555–1561 from Sutton's publications page.
    No DOI. Status Deferred → Active.
tags:
- probabilistic-modeling
- learning-theory
- anthology-candidate
date: '2026-12-03'
published: '2001-12-03'
url: 'https://proceedings.neurips.cc/paper/2001/hash/1e4d36177d71bbb3558e43af9577d70e-Abstract.html'
first_author: 'Littman'
keywords:
- 'predictive state representations'
- 'POMDP'
- 'tests'
- 'sufficient statistic'
implementations: []
summary: >-
  Littman, Sutton & Singh (2001), NIPS 14, pp. 1555–1561. A test is a
  sequence of actions and observations; its prediction is the probability
  of its observations if its actions are taken. A set of tests is a
  predictive state representation iff its predictions are a sufficient
  statistic for every test's. Any environment with a finite POMDP model
  has a linear PSR with no more tests than the POMDP's states, updated
  recursively (Theorem 1, by construction from the POMDP). The paper does
  not define the quotient of histories by equal predictions or show any
  PSR minimal; it leaves learning PSRs open.
---
<!-- inactive-ok-file: CLAIM-tmp80rky — Proposed, Rejected or new; entries of the filing of 2026-12-03 and held entries cited as open -->

# LIT-tmpdabcb: Predictive Representations of State

Littman, M. L., Sutton, R. S., & Singh, S. (2002). Predictive representations of state. In T. G. Dietterich, S. Becker & Z. Ghahramani (Eds.), *Advances in Neural Information Processing Systems 14* (NIPS 2001), pp. 1555–1561. MIT Press.

Read in [NOTE-tmpho0ot](../notes.d/NOTE-tmpho0ot.md); its account is [THEORY-tmpbmzfu](../theory.d/THEORY-tmpbmzfu.md). The `published`
date is the conference's opening day, 3 December 2001, since no source
gives a day for the paper itself.

## Key takeaways

- State can be represented as predictions of action-conditional tests
  rather than beliefs over latent states.
- A linear PSR never needs more tests than a finite POMDP has states.

## Standing in the record

The action-conditional counterpart of the causal-state construction
([TERM-062](../terms.d/TERM-062.md), [THEORY-756](../theory.d/THEORY-756.md)), which supplies the minimality this paper does
not. Read because the pasted synthesis's developmental predictive state is
this construction with acquisitions as the actions ([CLAIM-tmp80rky](../claims.d/CLAIM-tmp80rky.md)).
