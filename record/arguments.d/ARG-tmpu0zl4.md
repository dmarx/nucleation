---
status: Proposed
title: 'Bacon, Cheng and Rajan''s fix-point duality, by analogy, shows that counting references keeps self-citing clusters that tracing from roots frees'
statement: >-
  In a collector, reference counting computes the greatest and tracing from
  roots the least solution of one fix-point equation, and they differ by
  exactly the cyclic garbage; a record whose entries cite one another is
  alike in the respect that matters, a graph whose liveness is propagated
  from declared roots along references, so a retention rule that counts
  references keeps a cluster of obsolete entries citing one another, and
  tracing from roots does not. The analogy carries this half of CLAIM-1412
  and not its contrast of roots with how often entries are cited
version: 1
form: analogy
grounds:
- THEORY-tmpdwqgx
concludes:
- CLAIM-1412
tags:
- software-engineering
- databases
date: '2026-12-13'
line:
- records-of-inquiry
- record-as-apparatus
summary: >-
  The first literature support for [CLAIM-1412](../claims.d/CLAIM-1412.md), from Bacon, Cheng and Rajan
  ([NOTE-tmpc8jq2](../notes.d/NOTE-tmpc8jq2.md)), and its limit. It carries the cycle half of the claim's
  case against reference counting, at its source; it does not carry the
  claim's contrast with citation frequency, since the collectors' counting
  is no frequency. The claim's own standing lives on [CLAIM-1412](../claims.d/CLAIM-1412.md). The
  wording is the assistant's (Claude, in this session); adopting it is the
  owner's call.
---
<!-- inactive-ok-file: ARG-tmpy5jte THEORY-tmpdwqgx — Proposed; readings and arguments of the forgetting lead (LEAD-tmp7hpp8), cited with their standing -->
<!-- inactive-ok-file: CLAIM-1412 — Proposed; the claim this argument concludes -->

# ARG-tmpu0zl4: Bacon, Cheng and Rajan's fix-point duality, by analogy, shows that counting references keeps self-citing clusters that tracing from roots frees

## The inference

[CLAIM-1412](../claims.d/CLAIM-1412.md) argues against reference counting that "An entire cluster of
obsolete claims might cite one another extensively. Reference counting
would regard all of them as highly connected. Root-based tracing would
recognize that none contributes to the activities we have explicitly chosen
to maintain." Bacon, Cheng and Rajan ([THEORY-tmpdwqgx](../theory.d/THEORY-tmpdwqgx.md)) show at the source
that this is the whole of the difference between the two methods: "while
tracing computes the least fix-point ... reference counting computes the
greatest fix-point. The set difference between these two solutions
comprises the cyclic garbage" (§3.4).

## Critical questions

- **In what respect are they alike, and is it the respect the conclusion
  needs?** Both are graphs in which what is kept is propagated along
  references from a declared set of starting points, and a cluster of
  mutually referring items with no path from a root is kept by counting
  and freed by tracing. That is the respect the claim's cluster argument
  needs.
- **What relevant difference is there?** Three. (1) The collectors'
  counting is not frequency: an object's count matters only as zero or not,
  and only references from counted objects count (eq. 1, ρ(w) > 0), while
  the claim reads counting as "highly connected". Without cycles the two
  methods agree ("in the absence of cycles, reference counting computes the
  graph complement of tracing", §3.1); a citation-frequency ranking has no
  counterpart in the collectors and the paper says nothing about it.
  (2) In a collector the roots are complete; in a record they are declared
  and partial, which the claim itself stresses. (3) A record's cited entry
  can be cited again later; garbage cannot ([ARG-tmpy5jte](ARG-tmpy5jte.md)).
- **What transfers, and what does not?** Transfers: a rule that keeps an
  entry while anything refers to it keeps self-supporting clusters, and
  only a trace from roots, or a set-level test like Bacon's trial deletion
  (§5.2, eq. 3), frees them. Does not transfer: that roots rather than
  citation counts are the right basis because counts measure popularity;
  and any guarantee that what tracing frees may go.
