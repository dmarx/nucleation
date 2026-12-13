---
status: Read
paper: LIT-tmp1h6bs
title: 'Hayes — Ephemerons: a new finalization mechanism'
version: 1
history:
- version: 1
  date: '2026-12-13'
  note: >-
    Read by a delegated reader for LEAD-tmp7hpp8, from
    https://static.aminer.org/pdf/PDF/000/522/273/ephemerons_a_new_finalization_mechanism.pdf,
    the published OOPSLA '97 pages 176-183, 8 pages, with a text layer.
    Kind: a scholarly third-party site, AMiner, an academic search service
    of the kind ADR-074 names with Semantic Scholar and SciSpace; the lead
    ruled that it counts. Its p. 176 carries ACM's notice: "Permission to
    make digital/hard copy of part or all this work for personal or
    classroom use is granted without fee". No course copy was found. The
    publisher's PDF at https://dl.acm.org/doi/pdf/10.1145/263700.263733
    served a Cloudflare challenge (HTTP 403) on 2026-12-13. Read in full:
    all prose, footnotes, the legal notice and the pseudo-code appendix
    (p. 183). Not seen: figures 1-5, known from the prose and captions. Some
    footnote text on p. 180 was garbled in extraction; nothing is quoted
    from it.
date: '2026-12-13'
summary: >-
  Hayes, writing up George Bosworth's design: finalization tells an
  application that an object is "almost collectable"; two-phase tracing
  through weak pointers gets this wrong when a value refers back to its key
  or a proxy's executor refers to the proxy; ephemerons, traced in three
  phases to a fixed point, keep a value only while its key is reachable by
  another route. The definition assumes the tables' keys cannot be
  enumerated. Read for [LEAD-tmp7hpp8](../leads.d/LEAD-tmp7hpp8.md).
---
<!-- inactive-ok-file: ARG-tmpvs75s — Proposed; readings and arguments of the forgetting lead (LEAD-tmp7hpp8), cited with their standing -->
<!-- inactive-ok-file: CLAIM-1389 CLAIM-1448 CLAIM-1412 CLAIM-1361 CLAIM-1368 THEORY-1778 ARG-tmpxrbrr — Proposed; the forgetting line's entries this reading bears on -->

# NOTE-tmpech7c: Hayes — Ephemerons: a new finalization mechanism

## Contribution

A definition of conditional liveness and the trace that computes it. The
paper attributes the design: "The author of this paper is just that, and is
not the inventor of ephemerons. George Bosworth invented ephemerons and
designed the algorithms presented in this paper" (p. 176). Finalization is
the collector notifying the application that an object is "almost
collectable", so that, for instance, a file a proxy stands for can be
closed. Hayes shows that the usual definition, by two-phase tracing through
weak pointers, keeps alive what should go when an association's value
refers back to its key. An ephemeron's value is traced only after its key
has been reached by some other route; those whose keys never are hold
"unreachable properties" and are reported.

## Key results

- **Finalization** (p. 176, abstract): "Finalization occurs when a garbage
  collector informs an application that an object is "almost collectable."
  It is used to help an application maintain its invariants."
- **The collector supplies topology** (p. 176): "In one view, the garbage
  collector's purpose is to supply information of a global nature
  concerning how objects are connected to one another."
- **Why weak references** (p. 176): they "allow a collector to free certain
  objects, even when there are some bookkeeping pointers to them, as will
  occur with object caching or property associations."
- **Two-phase tracing** (p. 178): "The objects that are not reached in the
  first phase, but are reached in the second are "almost collectable."
  These are just those objects that can be reached from the roots, but
  would be unreachable if all the weak pointers were replaced by
  tombstones."
- **The criterion** (p. 179): "We would like a key/value pair to be
  collected when no series of "get value" operations starting with an
  object reachable without the tables could reach the key."
- **Its precondition** (p. 179, footnote): "This presupposes what it means
  to be "useful." In particular, we assume that there is no way to ask the
  table for the keys. So, for example, there is no "which keys have this
  value" operator."
- **Weak pairs fail both ways** (p. 179): a strong value slot that leads
  back to the key means "the presence of an object in a value slot makes
  the object uncollectable"; a weak value slot fails because "If some
  object only exists as a value in a property table, the table must keep
  that entry". "the problem is inherent in two-phase tracing and the
  definition of "almost collectable" that it imposes."
- **Unreachable property** (p. 180): "if a property's key is only reachable
  through unreachable properties, it is an unreachable property."
- **Three phases** (p. 180): "The first phase traces up to ephemerons, but
  traces none of their fields. The second phase repeatedly traces
  ephemerons that can be classed as not maintaining unreachable
  properties. At the end of the second phase, the remaining ephemerons all
  represent unreachable properties. The third phase traces all remaining
  reachable objects (or tombstones the pointers to them)."
- **Guarding** (p. 180): "The proxy in the key field guards the executor in
  the value field. The collector will not trace the executor unless the
  proxy is reachable anyway."
- **Cost** (p. 180): "adds running time O(nd) where n is the number of
  ephemerons and d is the length of the longest chain of ephemerons. In
  practice, d is small"; a footnote gives a strictly linear variant with a
  delay queue per unvisited key.
- **Not prompt** (p. 177, footnote): in conservative and generational
  collectors "not all unreachable and "almost collectable" objects will be
  detected by each collection"; "Finalization is not prompt".
- **Ordering unsolved** (p. 178, footnote): when finalizable objects that
  point to one another are all almost collectable, "there is no general
  agreement as to which, if any, should be informed. The difficulty is that
  one may need another at finalization time, and if an inappropriate order
  is chosen, it may find that the needed object has already been
  finalized."

## Assumptions

- A tracing collector; reference counting could do it "but not with great
  ease" (p. 176).
- A complete root set, and tables whose keys cannot be enumerated.
- A notification exact enough to identify the slot.
- No measurements; the mechanism shipped in Digitalk and ParcPlace-Digitalk
  products (legal notice, p. 181).

## Concepts

Finalization; "almost collectable"; container-based and object-based
finalization; proxy and executor; resurrecting and non-resurrecting
collectors; tombstone; weak pointer, weak pair; property table; reachable
and unreachable property; ephemeron (key, value); three-phase tracing;
guardians (cited).

## Bearing on the record

**The finding across this lead's collector readings** ([NOTE-tmp388wa](NOTE-tmp388wa.md),
[NOTE-tmph2o1v](NOTE-tmph2o1v.md)): an ephemeron, like a generation, is a policy over a fixed
criterion, reachability by the operations the application has. Hayes's
footnote makes the criterion's precondition explicit: it holds only if the
tables cannot be asked for their keys. A record can always be searched for
every entry that cites another, so a weak or conditional relation in a
record is a declared policy on retention, not a fact about what can be
reached. Dated note on [QUESTION-552](../questions.d/QUESTION-552.md).

- **[CLAIM-1389](../claims.d/CLAIM-1389.md): supports and extends; also bounds.** [CLAIM-1389](../claims.d/CLAIM-1389.md) takes its
  starting point from weak references and ephemerons ("not every reference
  must keep its target alive"). The ephemeron is a relation whose retention
  requirement on its value is conditional on its key, and phase 2 is
  iteration to a fixed point, as [CLAIM-1389](../claims.d/CLAIM-1389.md) proposes. The requirement has
  two sources, the ephemeron and its key, joined by "and"; that is still
  monotone, so the least fixed point exists and [CLAIM-1389](../claims.d/CLAIM-1389.md)'s scheme can take
  keyed relations (the assistant's analysis, not Hayes's statement;
  [ARG-tmpvs75s](../arguments.d/ARG-tmpvs75s.md), beside Kildall's [ARG-tmpxrbrr](../arguments.d/ARG-tmpxrbrr.md)). The bound is the
  enumerability precondition above.
- **[CLAIM-1448](../claims.d/CLAIM-1448.md): supports, by contrast (analogy; no edge).** The only
  conditional reference read in this lead is conjunctive (key and
  ephemeron), inside the monotone fragment. Collectors never meet
  alternative support: a live object keeps all its referents, the
  over-retaining "keep both" [CLAIM-1448](../claims.d/CLAIM-1448.md) names. The collector literature read
  here gives no precedent for a disjunctive retention requirement, which
  agrees with [CLAIM-1448](../claims.d/CLAIM-1448.md)'s turn to requirements on sets of entries
  ([THEORY-1778](../theory.d/THEORY-1778.md)).
- **[CLAIM-1412](../claims.d/CLAIM-1412.md): supports and qualifies.** Supports its point that being
  referred to is not being live: an object kept only by its own property's
  value is referenced and serves no query. Qualifies its roots: Hayes's
  criterion is relative to an operation ("no series of "get value"
  operations"), so liveness is relative to roots and to what can be done
  from them. And the division of labour, the collector reporting "almost
  collectable" objects and the application acting, is a precedent for
  [CLAIM-1412](../claims.d/CLAIM-1412.md)'s "review candidate, not disposal". The unsolved ordering of
  finalization among mutually referring objects parallels retiring or
  condensing a cluster of entries that cite each other.
- **[QUESTION-552](../questions.d/QUESTION-552.md), item 4 (governing availability): bears.** Notification
  before disposal, by the party that knows the invariants, is a governance
  pattern.
- **[NOTE-tmp4rk7n](NOTE-tmp4rk7n.md): parallel.** The clox string table is Hayes's weak
  container, cleared between mark and sweep; tombstoning a weak slot is
  the same clean-up.
- **[CLAIM-1361](../claims.d/CLAIM-1361.md), [CLAIM-1368](../claims.d/CLAIM-1368.md), [LEAD-294](../leads.d/LEAD-294.md): none.** Generational collection
  appears only as a context where finalization is not prompt.

## Limitations

- No measurements; correctness is argued, not proved.
- The non-enumerability precondition, on which the definition rests, is
  stated only in a footnote.
- Ordering of finalization among cycles is left open; reference counting
  is set aside.
