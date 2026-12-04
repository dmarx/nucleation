---
status: Active
status_note: >-
  read 2026-12-04 ([NOTE-tmpqiqzf](../notes.d/NOTE-tmpqiqzf.md)) from the author's copy on Stuart Russell's
  Berkeley publications page; worth reading for the value of computation,
  which values a computation by its effect on the action eventually taken,
  including through the later computations it enables, and for the myopic
  approximations that drop that effect ([THEORY-tmpai69u](../theory.d/THEORY-tmpai69u.md))
title: 'Principles of metareasoning'
version: 2
history:
- version: 1
  date: '2026-12-04'
  note: >-
    Filed, not read, from the pasted exchange on developmental active
    learning, which cites it. Identifiers checked against the arXiv API
    and, where there is a DOI, Crossref. Not held on the record or in any
    open pull request.
- version: 2
  date: '2026-12-04'
  note: >-
    Read the same day by a delegated reader from
    https://people.eecs.berkeley.edu/~russell/papers/aij-principles.ps,
    the author's copy linked from his publications page (a faculty-page
    copy, ADR-074): §§1–8 in full, references skimmed. Pages are the
    manuscript's (1–30). The Elsevier version of record is closed and was
    not fetched; wording was not compared (NOTE-tmpqiqzf). The published date is
    the month of the issue, which Crossref gives without a day. Status
    Deferred → Active.
tags:
- agency
- operations-research
date: '2026-12-04'
published: '1991-05-01'
doi: '10.1016/0004-3702(91)90015-C'
first_author: 'Russell'
keywords:
- 'metareasoning'
- 'value of computation'
- 'bounded rationality'
- 'search'
implementations: []
summary: >-
  Russell and Wefald (1991), Artificial Intelligence 49. Computations are
  actions, valued by their expected effect on the external action the
  agent eventually takes, net of the time they cost; a partial computation
  is valued through the completions it makes possible. Because that is
  hard to estimate, the worked theory assumes one step of metalevel
  lookahead (meta-greedy) and values partial computations as if complete
  (single-step), which undervalues computations that pay only by enabling
  later ones and stalls search at a meta-greedy barrier. Learning and
  compilation, whose value lies in long-run action, are set aside for a
  theory of utility over lifetimes.
---

# LIT-tmpsudlo: Principles of metareasoning

Russell, S., & Wefald, E. (1991). Principles of metareasoning. Artificial Intelligence, 49(1–3), 361–395. doi:10.1016/0004-3702(91)90015-C.

Read in [NOTE-tmpqiqzf](../notes.d/NOTE-tmpqiqzf.md); its account is [THEORY-tmpai69u](../theory.d/THEORY-tmpai69u.md).

## Key takeaways

- A computation is worth what it changes in the action eventually taken; raising confidence alone is worth nothing.
- The definition counts value through enabled later computations; the tractable approximations drop it, and learning across episodes is deferred.

## Standing in the record

Read because the exchange proposes extending the value of computation to its effect on later computation. Within one decision the definition already does that; across episodes, for learning and compilation, the paper names the case and defers it ([NOTE-tmpqiqzf](../notes.d/NOTE-tmpqiqzf.md)).
