---
number: 448
status: Active
formerly:
- CASE-tmpuj0wr
title: 'The timeout with three rationales'
statement: >-
  A configuration, request_timeout 45s and retry_attempts 0, says how a
  system behaves and not why: it is consistent with three rationales,
  duplicate transactions on a non-idempotent endpoint, customer operations
  of up to forty seconds, and a temporary limit downstream, which call for
  different maintenance; and in a variant, two systems reach the same
  retry_attempts 0 by two histories, so that when idempotency is
  implemented the restriction's rationale is defeated in one and stands in
  the other
version: 2
history:
- version: 2
  date: '2026-12-07'
  note: >-
    Active in the promotion review of 2026-12-07 (ADR-tmp0ao99; the
    curation entry of 2026-12-07 08:56), at the owner's word: "promote the
    652". A manuscript's argument works it in, so its wording is adopted,
    and the review found nothing on the record against holding it.
standing: stipulated
kind: thought-experiment
tags:
- design-rationale
- software-engineering
date: '2026-12-02'
line:
- records-of-inquiry
- organizational-normativity
illustrates:
- CLAIM-294
- CLAIM-1672
summary: >-
  A7 §V of the exchange "Philosophical Discourse on Care Transfer"
  (ChatGPT, 2026-12-02), with A9's "matched-state construction" from the
  same exchange (l.1851-1891), which A9 offers as "an instance of
  [CLAIM-294](../claims.d/CLAIM-294.md)'s more general result". The wording is A's (ChatGPT, at A7
  and A9 of the exchange "Philosophical Discourse on Care Transfer");
  adopting it is the owner's call.
---

# CASE-448: The timeout with three rationales

## The case

A7 §V: "Consider the following configuration: request_timeout: 45s,
retry_attempts: 0. The configuration explicitly tells us how the system
behaves. It does not necessarily tell us why this behavior is appropriate.
Perhaps retries would duplicate non-idempotent transactions. Perhaps
customers are permitted to execute operations that take up to forty
seconds. Perhaps the settings were chosen to accommodate a temporary
limitation in a downstream dependency. These possibilities have radically
different implications for future maintenance." A's gloss: "The artifact
is operationally explicit but justificatorily implicit."

A9's variant holds the configuration fixed and varies the history. In
History A the problem was "Duplicate transactions", in History B
"Excessive downstream load"; both disabled retries; both later implement
idempotency. In A "Original rationale may be defeated"; in B "Original
rationale remains relevant". "The present system state is sufficient for
predicting some aspects of its behavior. It is not sufficient for deciding
whether the inherited restriction ought to remain."

## What it shows

Held fixed: the artifact, and so everything a successor can read from it.
Varied: the grounds. The variant is [CLAIM-294](../claims.d/CLAIM-294.md)'s result in an engineering
setting: two histories agree on the current state and call for different
revisions of it. The first version adds that a successor reading the
artifact cannot even tell which revision problem it faces. With
[CLAIM-1672](../claims.d/CLAIM-1672.md) it gives the duty its object: what the successor lacks is
what only the author's record could supply.

## What it cannot show

It is stipulated. It shows the grounds can matter for a decision the
artifact underdetermines, not how often they do in practice.
