---
status: Unfetched
status_note: 'Sought 2026-12-13 for [LEAD-tmp7hpp8](../leads.d/LEAD-tmp7hpp8.md). A lawful free copy exists: the publisher''s open archive, https://www.cell.com/article/S0896627317303653/pdf (OpenAlex and Semantic Scholar: bronze open access). cell.com (the full-text and showPdf addresses) and sciencedirect.com (pii S0896627317303653) each answered 403 with a Cloudflare challenge on 2026-12-13, so it is not read and no NOTE is filed. Europe PMC holds no full text (PMID 28641107, no PMCID). The MIT CBMM course copy (cbmm.mit.edu/sites/default/files/documents/Week3_RichardsFrankland2017.pdf) now returns 404. Personal sites that are not an author''s (such as andymatuschak.org) are treated as not counting under [ADR-074](../decisions.d/ADR-074.md), the owner''s ruling pending; on that ground an anonymous Basecamp attachment and a copy on sherpapg.com, a company site, were set aside (neither the authors'', a course''s nor a listed scholarly host, and no permission stated). Two later open-access papers by its authors were read as stand-ins ([LIT-tmp0ozha](LIT-tmp0ozha.md), [LIT-tmpft3pf](LIT-tmpft3pf.md)). It stays Unfetched until a copy is supplied or cell.com is reachable.'
title: 'The Persistence and Transience of Memory'
version: 2
history:
- version: 1
  date: '2026-12-13'
  note: >-
    Filed, not read, at the owner's go-ahead ("make it so") on the
    assistant's proposed reading list for QUESTION-552. Metadata from Crossref (doi:10.1016/j.neuron.2017.04.037); `published:` is its earliest date, to the month or year where Crossref gives no day.
- version: 2
  date: '2026-12-13'
  note: >-
    Deferred to Unfetched (ADR-053): a lawful free copy was located at
    https://www.cell.com/article/S0896627317303653/pdf and this client
    could not fetch it (Cloudflare challenge, 2026-12-13). Two neighbours
    by its authors were read instead (ADR-114): Tran et al. 2022
    (LIT-tmp0ozha) and Yalnizyan-Carson and Richards 2022 (LIT-tmpft3pf).
    Metadata unchanged, from the indexes, not the text: Blake A. Richards
    and Paul W. Frankland, Neuron 94(6), 1071-1084, 21 June 2017, a
    Perspective.
tags:
- neuroscience
- cognition
date: '2026-12-13'
published: '2017-06-21'
doi: '10.1016/j.neuron.2017.04.037'
first_author: 'Richards'
keywords:
- 'transience'
- 'forgetting'
- 'generalization'
implementations: []
summary: >-
  Richards and Frankland (Neuron 94(6), 2017, pp. 1071-1084, a
  Perspective): memory's goal is to optimize decisions, not to transmit
  information faithfully, and forgetting serves it by dropping outdated
  detail and aiding generalization. Unfetched; what it says is unverified,
  though two later papers by its authors cite it for this "beneficial
  forgetting" hypothesis ([LIT-tmp0ozha](LIT-tmp0ozha.md), [LIT-tmpft3pf](LIT-tmpft3pf.md)).
---
<!-- inactive-ok-file: THEORY-tmpn2aqp THEORY-tmpppus8 — Proposed; readings and arguments of the forgetting lead (LEAD-tmp7hpp8), cited with their standing -->

# LIT-tmpprimi: The Persistence and Transience of Memory

Richards, B. A., and Frankland, P. W. (2017). The persistence and
transience of memory. *Neuron* 94(6), 1071-1084.

Not read: Unfetched (see the status note). Registered for [LEAD-tmp7hpp8](../leads.d/LEAD-tmp7hpp8.md),
on [QUESTION-552](../questions.d/QUESTION-552.md).

## Standing in the record

Two later open-access papers stand in for it, partly ([ADR-114](../decisions.d/ADR-114.md)):

- Tran, Santoro, Liu, Josselyn, Richards and Frankland 2022 ([LIT-tmp0ozha](LIT-tmp0ozha.md),
  [NOTE-tmp4gulr](../notes.d/NOTE-tmp4gulr.md), [THEORY-tmpppus8](../theory.d/THEORY-tmpppus8.md)) cites it for forgetting as
  regularization and tests that idea in a network model. It stands in for
  that idea only.
- Yalnizyan-Carson and Richards 2022 ([LIT-tmpft3pf](LIT-tmpft3pf.md), [NOTE-tmpgsg2o](../notes.d/NOTE-tmpgsg2o.md),
  [THEORY-tmpn2aqp](../theory.d/THEORY-tmpn2aqp.md)) cites it for the hypothesis that transient memory is a
  better substrate for decision-making, removing outdated or noisy
  information, and tests it in a stationary reinforcement-learning task.
  It stands in for that hypothesis, not for the claim about changing
  environments.

Neither restates the Perspective's review of forgetting mechanisms or its
framing of memory's goal; for those, the original is still needed.
