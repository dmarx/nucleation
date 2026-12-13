---
status: Read
paper: LIT-tmpoxvxq
title: 'Ungar — Generation Scavenging: A non-disruptive high performance storage reclamation algorithm'
version: 1
history:
- version: 1
  date: '2026-12-13'
  note: >-
    Read by a delegated reader for LEAD-tmp7hpp8, from the copy on a course
    reading list (Emery Berger's CMPSCI 691S, UMass Amherst, fall 2004;
    ADR-074):
    https://people.cs.umass.edu/~emery/classes/cmpsci691s-fall2004/papers/p157-ungar.pdf,
    the published pages 157-167, 11 pages, with a text layer. Its p. 157
    carries ACM's notice: "Permission to copy without fee all or part of
    this material is granted provided that the copies are not made or
    distributed for direct commercial advantage". A byte-identical copy is
    on a research-group page,
    https://prl.khoury.northeastern.edu/img/u-sde-1984.pdf, not read
    separately. The publisher's PDF at
    https://dl.acm.org/doi/pdf/10.1145/800020.808261 served a Cloudflare
    challenge (HTTP 403) on 2026-12-13. Read in full: §§1-12 with Tables
    1-7. Skimmed: the C code appendix. Not read: the reference list beyond
    checking the entry for Lieberman and Hewitt.
date: '2026-12-13'
summary: >-
  Generation Scavenging in Berkeley Smalltalk, measured on the Smalltalk-80
  macro benchmarks: new objects are copied at each scavenge from a
  remembered set of old objects that point to them, survivors of enough
  scavenges are tenured to an old space reclaimed only offline, and
  reclamation falls from 13 to 1.5 percent of CPU time with pauses under a
  third of a second. Names premature tenuring. Read for [LEAD-tmp7hpp8](../leads.d/LEAD-tmp7hpp8.md).
---
<!-- inactive-ok-file: ARG-tmptwqrc — Proposed; readings and arguments of the forgetting lead (LEAD-tmp7hpp8), cited with their standing -->
<!-- inactive-ok-file: CLAIM-1361 CLAIM-1412 CLAIM-1368 CLAIM-1395 ARG-tmpnjs8j — Proposed or Rejected; the forgetting line's entries this reading bears on -->

# NOTE-tmph2o1v: Ungar — Generation Scavenging: A non-disruptive high performance storage reclamation algorithm

## Contribution

A two-generation copying collector, built into Berkeley Smalltalk and
measured, with the design that became standard: a creation area emptied at
each scavenge, survivor spaces, a remembered set of old objects that point
to new ones kept by a check on stores, and tenuring by number of scavenges
survived. The paper compares it with immediate and deferred reference
counting, mark-and-sweep, Ballard's semispaces and Lieberman and Hewitt's
proposal, and names the tenuring problem.

## Key results

- **The premise, asserted** (§8, pp. 160-161): "Measurements of object lifetimes
  proved that young objects die young and old objects continue to live."
  The measurements are not shown.
- **The gain from replacing reference counting** (§8): "an eightfold
  reduction in the percentage of time spent reclaiming storage-from 13% to
  1.5%"; "BS ran 1.7 times faster than before."
- **Remembered set** (§8.1): "All old objects that reference new ones are
  members of the remembered set. Objects are added to this set as a side
  effect of store instructions." "a traversal in new space, starting at the
  remembered set can find all live new objects."
- **Cost follows survivors** (§8.1): "The scavenge incurs a space cost of
  only one bit per object. Its time cost is proportional to the number of
  live new objects and thus is small."
- **Tenuring** (§8.1): "If a new object survives enough scavenges, it moves
  to the old object area and is no longer subject to online automatic
  reclamation. This promotion to old status is called tenuring."
- **Two regimes** (Table 5): new space, 200 Kb in main memory, scavenged
  every 16 s in 0.16 s; old space, 940 Kb demand-paged, reclaimed by
  mark-and-sweep every 3 to 8 hours in 5 minutes.
- **Measurements** (Table 6): 3900 kb reclaimed and 9.1 kb tenured over 32
  scavenges; 320 remembered objects; 0.1% of time checking stores; median
  pause 150 ms, maximum 330 ms.
- **The tenuring problem** (§8.4): "new objects that have survived several
  scavenges are awarded old status, with the expectation that their
  usefulness will continue. Sometimes this is not the case, and a promoted
  object soon becomes unreachable and wastes old space." In the run, "9100
  bytes of objects that were promoted but then died. This is 0.2% of all
  garbage collected". Remedies: "a stricter tenuring policy, an adaptive
  tenuring policy, or hints from the executing program."
- **Counting's limit** (§6.1): reference counting "cannot reclaim cycles of
  unreachable objects. Even though the whole cycle is unreachable, each
  object in it has a nonzero count."
- **Lieberman and Hewitt** (§7.2): their scheme "exploits the observation
  that many young objects die quickly"; "At present, there are no published
  performance data on this algorithm."
- **Two principles** (§11): "Young objects die young. Therefore a
  reclamation algorithm should not waste time on old objects." "For young
  objects, fatalities overwhelm survivors." And (§9): "Copying survivors is
  much cheaper than scanning corpses."

## Assumptions

- Reachability from the roots and the remembered set is liveness.
- One system (Berkeley Smalltalk on a SUN 1.5), one workload (the
  Smalltalk-80 macro benchmarks), one run.
- A personal computer with idle time, when old space can be reclaimed
  offline.
- Stores of new pointers into old objects are rare.

## Concepts

Generation Scavenging; NewSpace, PastSurvivorSpace, FutureSurvivorSpace;
scavenge; remembered set; store check; tenuring; the tenuring problem
(premature promotion); offline reclamation; pause time; copying survivors
against scanning corpses.

## Bearing on the record

**The finding across this lead's collector readings** ([NOTE-tmp388wa](NOTE-tmp388wa.md),
[NOTE-tmpech7c](NOTE-tmpech7c.md)): tenuring decides where and how often the collector looks,
never what is live; an old object is still kept while reachable, only
exempt from online reclamation. A record that cools by age takes the policy
without a criterion that settles what can never be used, so the policy
becomes the decision. Dated note on [QUESTION-552](../questions.d/QUESTION-552.md).

- **[CLAIM-1361](../claims.d/CLAIM-1361.md): supports the software original, qualifies the transfer.**
  The saving rests as much on the second principle as on the first:
  "fatalities overwhelm survivors" makes a copying scavenge cost grow with
  what survives, and the dead cost nothing to find. A record's review of
  young entries reads every young entry, the dead included; it scans
  corpses. So the collector's saving does not carry over unless a review
  touches only what is reached from roots. [ARG-tmptwqrc](../arguments.d/ARG-tmptwqrc.md), Rejected. Also,
  tenuring exempts an object from review, while [CLAIM-1361](../claims.d/CLAIM-1361.md)'s promotion "by
  corroboration, downstream use" is a judgment of worth. And Ungar's
  "proved" rests on data the paper does not show, so it is evidence for the
  collector's cost on one workload, not for the lifetime premise.
- **[LEAD-294](../leads.d/LEAD-294.md): supports, with two measures.** The ratio of tenured to
  reclaimed storage (9.1 to 3900 kb) is the analogue of the later use of
  cooled claims. The tenuring problem is a failure mode A34's list lacks:
  entries promoted, or surviving several reviews, that are retired soon
  after. Ungar counts age in collections survived, not in time; counting
  reviews survived is the closer analogue of [LEAD-294](../leads.d/LEAD-294.md)'s age policy.
- **[CLAIM-1412](../claims.d/CLAIM-1412.md): parallel.** Counting's failure on cycles is Ungar's decisive
  case against it (§§6.1-6.2), the software form of [CLAIM-1412](../claims.d/CLAIM-1412.md)'s cluster of
  obsolete entries. The remembered set adds roots at the boundary: the
  roots of a partial review include every old object pointing into it.
- **[CLAIM-1395](../claims.d/CLAIM-1395.md): parallel, and with [ARG-tmpnjs8j](../arguments.d/ARG-tmpnjs8j.md).** A remembered set kept by
  a store check cost 0.1% of CPU time and held 320 objects, because it
  records the rare direction, old to new. A record's index of hot entries
  citing cold ones would record the common direction; the cost figure does
  not carry over.
- **[CLAIM-1368](../claims.d/CLAIM-1368.md): bounds, by contrast.** Tenuring never decides liveness, so
  nothing in it confirms itself.
- **[NOTE-tmp4rk7n](NOTE-tmp4rk7n.md): parallel.** The book's promotion "after often just a
  single collection" is tenuring with a threshold of one.

## Limitations

- One system, one benchmark suite, one run, no measure of variation.
- The lifetime premise is asserted on data not shown.
- The tenuring threshold ("enough scavenges") is neither given nor
  analysed.
- Old-space garbage waits for offline reclamation, which the design
  assumes a personal computer has time for.
