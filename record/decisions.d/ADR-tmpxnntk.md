---
status: Proposed
title: 'A reading an adopted term takes its sense from is held'
version: 1
tags:
- record
date: '2026-11-29'
summary: >-
  A TERM in force takes its sense from a reading the record holds. Where a
  term draws on a reading whose source is read in full, the reading of what
  the source says is Active; where the reading's title asserts a wider
  thesis than the term needs, what the source says is split off as an
  Active "X characterizes" reading that the term draws on, and the wider
  thesis keeps its strict condition ([ADR-065](ADR-065.md)). Where the term's sense comes
  only from a skim, a secondary account or a model's memory of the source,
  its reading stays Proposed or Deferred and says so, and so does the term.
  The owner, 2026-11-29: "If a LIT item grounds a term that we're using in
  the argument, that item should be held." No new relation: a claim's
  `uses`, a term's `draws_on` and a reading's `source` already carry the
  credit from claim to work. First application: Frijda's characterization
  of action readiness and Barad's agential cut, filed and held, and four
  terms drawing on them. Rejected: an accreditation relation; promoting the
  general readings themselves.
---

# ADR-tmpxnntk: A reading an adopted term takes its sense from is held

## Context

The status review of the organizational-affect line (this pull request)
kept Frijda's account, [THEORY-055](../theory.d/THEORY-055.md), Proposed under [ADR-065](ADR-065.md): its title is a
general thesis, and its condition asks for results the record lacks. Yet
three Active terms the line argues in, action readiness ([TERM-094](../terms.d/TERM-094.md)),
persistent potential ([TERM-078](../terms.d/TERM-078.md)) and motivating perspective ([TERM-104](../terms.d/TERM-104.md)),
draw on it, and its source is read in full ([NOTE-433](../notes.d/NOTE-433.md)). The owner asked how
[ADR-058](ADR-058.md)'s "a reading cited only for an attribution ... takes no edge" was
being applied, and whether the record was failing to attribute its notion
of apparatus to a work. It turned out the attribution was there in the
relations, and the fault was elsewhere:

> "I think the issue here isn't actually in the relations ontology, it's in
> how we're interpreting 'proposed' in the context of a reading. If a LIT
> item grounds a term that we're using in the argument, that item should be
> held. If term comes from an LLMs memory or a skimmed reading, we file a
> NOTE as proposed or deferred. It might also be beneficial to have an
> unambiguous accreditation relation, but I'm not convinced our current
> relation portfolio doesn't already satisfy our needs here."

On staging on 2026-11-29, 22 `draws_on` edges ran from an Active TERM to a
Proposed THEORY, and every one of those readings had a NOTE with status
Read. A further 75 ran between Proposed entries. Barad's case was the
plainest: [TERM-087](../terms.d/TERM-087.md)'s agential sense is hers, her 2012 essay ([LIT-1869](../literature.d/LIT-1869.md)) was
read in full on 2026-10-30 ([NOTE-1458](../notes.d/NOTE-1458.md)), and no reading of it was filed, so
the term drew only on a critic ([THEORY-1076](../theory.d/THEORY-1076.md)).

## Decision

- **A term in force draws on held readings.** A reading a TERM takes its
  sense from is Active when its source is read in full (a NOTE with status
  Read) and the reading reports what the source says. That is what a
  reading's Active means for a term: the record holds that this is the
  sense the source gives, which is what the term needs.
- **Split, don't loosen.** Where the reading's title asserts a wider thesis
  than the term takes (an elicitation, a mechanism, an ontology), the part
  the term takes is filed as a reading of what the source says or
  characterizes, `extends` the general one, and is Active on the NOTE. The
  general reading keeps [ADR-065](ADR-065.md)'s strict condition. This is [THEORY-1110](../theory.d/THEORY-1110.md)'s
  pattern, used for a term instead of a claim.
- **Unread sources are said to be unread.** Where a term's sense comes only
  from a skim, a secondary account or a model's memory of the source, its
  reading is filed Proposed or Deferred, with the NOTE's depth stated, and
  the term cannot go Active on it alone.
- **The credit runs through the existing relations.** A claim `uses` the
  term, the term `draws_on` the reading, the reading names its `source`.
  [ADR-058](ADR-058.md)'s no-edge clause stays for what it says: a claim citing a reading
  only for who said a phrase. A definition a claim depends on is carried by
  a TERM, as [ADR-058](ADR-058.md) already advises, and the TERM's reading is now held.
- **First application.** [THEORY-tmphwztt](../theory.d/THEORY-tmphwztt.md) (Frijda's characterization, split
  from [THEORY-055](../theory.d/THEORY-055.md)) and [THEORY-tmp9knln](../theory.d/THEORY-tmp9knln.md) (Barad's agential cut, from
  [LIT-1869](../literature.d/LIT-1869.md)) are filed Active. [TERM-094](../terms.d/TERM-094.md), [TERM-078](../terms.d/TERM-078.md) and [TERM-104](../terms.d/TERM-104.md) draw on the
  first, [TERM-087](../terms.d/TERM-087.md) on the second. [THEORY-055](../theory.d/THEORY-055.md) and [THEORY-1076](../theory.d/THEORY-1076.md) stay as they
  are.
- **The rest.** The other Active-term edges to Proposed readings are a
  sweep of their own, one pull request, each edge judged: some draw on a
  reading the term is fixed against rather than one it takes its sense
  from, and those need no change.

## Alternatives considered

- **An accreditation relation** (`attributed_to`, from any entry to a LIT
  or THEORY). The owner doubted it was needed, and the chain above carries
  the credit for every term; a claim that cites a phrase without a term has
  its body citation. It stays available if a case turns up that the chain
  cannot carry.
- **Promote the general readings.** [THEORY-055](../theory.d/THEORY-055.md) has a rival on the record
  ([THEORY-057](../theory.d/THEORY-057.md)) and no test that separates them; holding it would hold
  Frijda's elicitation thesis, which no term needs.
- **Loosen [ADR-065](ADR-065.md) across the board.** Rejected by [ADR-065](ADR-065.md) itself, since it
  would collapse the difference between reading a source and believing it.
  The split keeps that difference and still holds what the record uses.

## Consequences

- The record's adopted vocabulary stands on held readings, and a reader can
  follow any term to the work and the pages its sense comes from.
- A term filed from an exchange or from memory shows that it is: its
  reading is Proposed, and the term with it.
- Open for the owner: whether the same holds for a reading an in-force
  claim grounds on, not only a term (the Berridge reviews, [THEORY-893](../theory.d/THEORY-893.md) and
  [THEORY-895](../theory.d/THEORY-895.md), are read in full and argued from throughout the line, but
  their titles assert the dissociation itself).
