---
status: Deferred
status_note: >-
  Registered 2026-12-18, unread, for the reading step of [LEAD-tmppd6yi](../leads.d/LEAD-tmppd6yi.md):
  the randomized point-query bound that [NOTE-tmp2jypd](../notes.d/NOTE-tmp2jypd.md) contrasts with
  deterministic sketches. Copy not checked; the journal is Elsevier.
title: 'An improved data stream summary: the count-min sketch and its applications'
version: 1
history:
- version: 1
  date: '2026-12-18'
  note: >-
    Filed, not read, at the owner's "File both offers" (offer 2 of the
    curation entry of the reading of LIT-tmpji07t). Bibliography from
    Crossref (title query, no email address sent): Graham Cormode and S.
    Muthukrishnan, Journal of Algorithms 55(1):58–75, April 2005, doi
    10.1016/j.jalgor.2003.12.001. A conference version appeared at
    LATIN 2004 (doi 10.1007/978-3-540-24698-5_7). Not held: no hit for
    either DOI or the title in record/literature.d on staging or on the
    1,204 other remote branches (ADR-154). Cited by Nelson, Nguyễn and
    Woodruff as [16].
tags:
- databases
- mathematics
date: '2026-12-18'
published: '2005-04-01'
doi: '10.1016/j.jalgor.2003.12.001'
first_author: 'Cormode'
keywords: ['count-min sketch', 'point query', 'streaming', 'heavy hitters']
implementations: []
summary: >-
  Cormode and Muthukrishnan (2005), Journal of Algorithms 55(1). Unread.
  Nelson, Nguyễn and Woodruff ([LIT-tmpji07t](LIT-tmpji07t.md)) cite it for point query with
  error ε‖x‖₁ in O(ε⁻¹ log n) rows, with high probability for each fixed
  input, which they call optimal. Against the deterministic ε⁻² order, at
  ε/k that is the k against k² gap of [CLAIM-tmpn07if](../claims.d/CLAIM-tmpn07if.md), with the randomness
  in the sketch. Its decoder is a minimum over hash rows, not linear.
---

# LIT-tmpojmvx: An improved data stream summary: the count-min sketch and its applications

Cormode and Muthukrishnan (2005). Journal of Algorithms 55(1):58–75.

## Standing in the record

Registered on 2026-12-18 for [LEAD-tmppd6yi](../leads.d/LEAD-tmppd6yi.md). Read it for what its
per-input guarantee costs and where the randomness sits, against the
typical-input readout of [CLAIM-tmpn07if](../claims.d/CLAIM-tmpn07if.md).
