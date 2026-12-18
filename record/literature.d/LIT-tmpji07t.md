---
status: Active
title: 'On Deterministic Sketching and Streaming for Sparse Recovery and Norm Estimation'
version: 2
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
- version: 2
  date: '2026-12-18'
  note: >-
    Read in full the same day, at the owner's "read and file
    LIT-tmpji07t", in NOTE-tmp2jypd, from the arXiv PDF (v1 of 25 June
    2012, the only version; 16 pp.). Status Deferred to Active. Venue
    checked on Crossref, title query with no email address sent:
    APPROX-RANDOM 2012 (LNCS, doi 10.1007/978-3-642-32512-0_53), and
    Linear Algebra and its Applications 441, January 2014 (doi
    10.1016/j.laa.2012.12.025). The recovery the abstract left
    unspecified is linear: Out(Ax) = AᵀAx (Lemma 2).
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
  Nelson, Nguyễn and Woodruff (2012), APPROX 2012 and Linear Algebra and
  its Applications 2014. Deterministic linear sketches that work for every
  input at once. Point query (ℓ∞/ℓ1 recovery) and inner-product estimation
  are equivalent. Any incoherent matrix solves point query with the linear
  readout AᵀAx, so m = O(ε⁻² min{log n, (log n/log(1/ε))²}) with explicit
  constructions ([THEORY-tmpn5vn5](../theory.d/THEORY-tmpn5vn5.md)). Also a lower bound for point query with
  any decoder, lower bounds for ℓ1/ℓ1 recovery, and a tight
  Θ(ε⁻² log(ε²n)) for ℓ2-norm estimation via Gelfand widths. With ε/k for
  ε, Lemma 2 is the upper bound and construction of [LIT-tmp7ojyl](LIT-tmp7ojyl.md), which
  does not cite it.

---

# LIT-tmpji07t: On Deterministic Sketching and Streaming for Sparse Recovery and Norm Estimation

Nelson, Nguyễn and Woodruff (2012). arXiv 1206.5725.

## Standing in the record

Read on 2026-12-18 in [NOTE-tmp2jypd](../notes.d/NOTE-tmp2jypd.md), as prior art for the upper bound of
Garg, Kleinberg and Peng ([LIT-tmp7ojyl](LIT-tmp7ojyl.md), [THEORY-tmpm2y48](../theory.d/THEORY-tmpm2y48.md)). It holds that
bound and more, and not that paper's lower bound. Its ℓ2-norm estimation
bound has the log(ε²n)/ε² form of the Johnson–Lindenstrauss lower bounds
the record holds ([THEORY-395](../theory.d/THEORY-395.md), [THEORY-399](../theory.d/THEORY-399.md)), reached through Gelfand widths.
