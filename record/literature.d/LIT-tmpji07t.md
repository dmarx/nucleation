---
status: Deferred
status_note: >-
  Registered 2026-12-18, unread past its abstract, from the reading of
  [LIT-tmp7ojyl](LIT-tmp7ojyl.md), which does not cite it. Its abstract poses ℓ∞/ℓ1 sparse
  recovery with incoherent matrices, and that problem contains that paper's
  linear-readout question as a case. Open on arXiv.
title: 'On Deterministic Sketching and Streaming for Sparse Recovery and Norm Estimation'
version: 1
history:
- version: 1
  date: '2026-12-18'
  note: >-
    Filed, not read. Registered while reading Garg, Kleinberg and Peng
    (LIT-tmp7ojyl) as a possible prior statement of its upper bound,
    from the filer's memory of the work and a check of its arXiv
    abstract page, fetched 2026-12-18 with no email address sent.
    Authors, date and abstract are from that page: Jelani Nelson, Huy L.
    Nguyễn and David P. Woodruff, arXiv 1206.5725, submitted 25 June
    2012. The venue was not checked. Not held: no hit for the arXiv id
    or the title in record/ on staging. Other works of Woodruff's are
    held (LIT-4005, LIT-4044, LIT-4070, LIT-4159), on streaming
    algorithms and their robustness, not this one.
tags:
- mathematics
- learning-theory
date: '2026-12-18'
published: '2012-06-25'
arxiv: '1206.5725'
first_author: 'Nelson'
keywords: ['sparse recovery', 'incoherent matrices', 'l-infinity/l1 recovery', 'deterministic sketching']
implementations: []
summary: >-
  Nelson, Nguyễn and Woodruff (2012), arXiv 1206.5725. Unread past the
  abstract. The abstract claims three results:
  - ℓ∞/ℓ1 sparse recovery and approximate inner products are
    equivalent, and incoherent matrices solve both with m =
    O(ε⁻² min{log n, (log n/log(1/ε))²}) measurements;
  - a lower bound for ℓ1/ℓ1 recovery;
  - a tight bound for deterministic norm estimation.

  With ε replaced by ε/k, the first is near [LIT-tmp7ojyl](LIT-tmp7ojyl.md)'s
  linear-readout upper bound. Whether its recovery is linear is not
  stated in the abstract.
---

# LIT-tmpji07t: On Deterministic Sketching and Streaming for Sparse Recovery and Norm Estimation

Nelson, Nguyễn and Woodruff (2012). arXiv 1206.5725.

## Standing in the record

Registered on 2026-12-18 from the reading of [LIT-tmp7ojyl](LIT-tmp7ojyl.md) ([NOTE-tmp85pqj](../notes.d/NOTE-tmp85pqj.md)).
Read it to settle two things:

- how far that paper's upper bound, and possibly its incoherence lower
  bound, were already known in the sketching literature;
- whether the min{log n, (log n/log(1/ε))²} form improves k² log m when ε
  is replaced by ε/k.
