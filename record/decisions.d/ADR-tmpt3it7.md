---
status: Active
title: 'File an entry Active when the filer holds it and its premises are in force; Proposed marks doubt'
version: 2
history:
- version: 2
  date: '2026-12-07'
  note: >-
    Adopted by the owner on 2026-12-07 ("adopt ADR-tmpt3it7 and promote
    the four premises"). Status Proposed → Active. ADR-068's sixth
    invariant is amended in the same change.
tags:
- record
date: '2026-12-07'
summary: >-
  At the owner's word of 2026-12-07 ("we should probably be filing more
  stuff as active immediately, and stuff that you're unsure about like this
  should be filed as proposed (i.e. still filed, but assigned a provisional
  status to draw attention to them)"): a new CLAIM, TERM or DISTINCTION is
  filed Active when the filer, having checked it, holds it and every claim
  it rests on is in force, and Proposed when the filer is unsure or a
  premise is only Proposed, the doubt stated. Voice stays in role and
  summary, not in status, so an idea from another assistant can be filed
  Active in that assistant's voice. Amends [ADR-068](ADR-068.md)'s sixth invariant on
  adoption. Rejected: keeping Proposed as the default for every filing not
  the owner's; filing everything Active and demoting on objection.
---
<!-- inactive-ok-file: CLAIM-tmp4sfuf CLAIM-tmpxe8j8 CLAIM-tmpd5py8 CLAIM-tmpo2hqh CLAIM-tmpxttfc CLAIM-tmp0awtw CLAIM-1604 CLAIM-1631 CLAIM-671 CLAIM-690 — Proposed; the first application's entries filed Proposed, and the premises that kept them so -->

# ADR-tmpt3it7: File an entry Active when the filer holds it and its premises are in force; Proposed marks doubt

## Context

Status is the record's credence ([ADR-032](ADR-032.md)), and role and summary carry its voice.
[ADR-068](ADR-068.md)'s sixth invariant ("Another assistant's are filed as Proposed, and adopting
them is the owner's call") and the read-and-file skill's step 9 and step 12 file
every idea not the owner's as Proposed. Promotion then waits on a review the owner
must start. Proposed entries have accumulated faster than reviews promote them, so
Proposed has stopped marking doubt: most of what the record holds firmly reads as
provisional, and what really is doubtful is not told apart.

On 2026-12-07, ruling that gap fills are members ([ADR-144](ADR-144.md) as revised), the owner
named the pattern: "this is an extension of an existing problem where we are being
too conservative and provisional, which is part of why we have a lot of items in
proposed state which should have long ago been flipped active. we should probably be
filing more stuff as active immediately, and stuff that you're unsure about like this
should be filed as proposed (i.e. still filed, but assigned a provisional status to
draw attention to them)."

## Decision

- **A new CLAIM, TERM or DISTINCTION is filed Active** when the filer, having
  checked it against the source and the record, holds it, and every claim in its
  `rests_on` is in force.
- **It is filed Proposed when the filer is unsure**, or when a claim it rests on is
  only Proposed. Its summary or body says which: what the doubt is, or which premise
  holds it back. Proposed is a flag for the owner's attention, not a waiting room.
- **Voice is not status.** An idea from another assistant keeps its voice in
  `role` and in the summary ("The wording is A's"), and may be filed Active. The
  owner may demote any entry; the summary says the filer filed it Active.
- **A premise that holds an entry back is named to the owner** as a candidate for
  promotion, in the pull request and in the promotion pull request's waiting
  choices. Status changes on held entries still wait on the owner.
- **Out of scope:** THEORY (a reading's standing has its own rule), ADRs and DPs
  (adopted by the owner), and entries already held.

On adoption, [ADR-068](ADR-068.md)'s sixth invariant is amended to keep voices separate without
setting status, and the read-and-file skill's steps 9 and 12 say so; this change
carries the skill's revision.

## Alternatives considered

- **Status quo: Proposed for everything not the owner's.** It costs what the context
  describes: Proposed no longer marks doubt, and the promotion backlog grows.
- **Everything Active, demoted on objection.** It would invert the problem: the owner
  would have to read everything to find what to doubt. The owner asked for Proposed
  to keep marking real doubt.
- **Active only for demonstrated warrant.** Too narrow: most of the record's argument
  is interpretive, and an interpretive claim the filer holds is held.

## Consequences

- **First application**, the filing of U34 to U39 of the exchange "Contemporary
  Advertising Ecosystem" in this pull request:
  - **Filed Active:** [CLAIM-tmp3zk35](../claims.d/CLAIM-tmp3zk35.md) (the owner's), [TERM-tmp4fu2g](../terms.d/TERM-tmp4fu2g.md), [CLAIM-tmp69icj](../claims.d/CLAIM-tmp69icj.md), [CLAIM-tmp6kujw](../claims.d/CLAIM-tmp6kujw.md), [CLAIM-tmpil84i](../claims.d/CLAIM-tmpil84i.md), [CLAIM-tmppea1f](../claims.d/CLAIM-tmppea1f.md).
  - **Proposed because a premise is Proposed:**
    - [CLAIM-tmp4sfuf](../claims.d/CLAIM-tmp4sfuf.md), which rests on [CLAIM-1604](../claims.d/CLAIM-1604.md);
    - [CLAIM-tmpxe8j8](../claims.d/CLAIM-tmpxe8j8.md), which rests on [CLAIM-1631](../claims.d/CLAIM-1631.md);
    - [CLAIM-tmpd5py8](../claims.d/CLAIM-tmpd5py8.md), which rests on [CLAIM-671](../claims.d/CLAIM-671.md) and [CLAIM-690](../claims.d/CLAIM-690.md).
  - **Proposed because the filer is unsure:**
    - [CLAIM-tmpo2hqh](../claims.d/CLAIM-tmpo2hqh.md): the society-wide chain is asserted;
    - [CLAIM-tmpxttfc](../claims.d/CLAIM-tmpxttfc.md): "deepest" is a ranking with no measure;
    - [CLAIM-tmp0awtw](../claims.d/CLAIM-tmp0awtw.md): conferral as *the* mechanism of individuation goes beyond what the record shows.
  - The four premises are put to the owner for promotion.
- **Harder:** the filer's judgement now sets a status, so a wrong Active is the
  filer's error to own; each Active entry's `defeated_if` says what would demote it.
- **Follow-up:** the existing backlog of Proposed entries is not touched here. A
  promotion review (the adoption-review and synthesis-review skills' targeted passes)
  is the way to clear it.
