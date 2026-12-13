---
status: Read
paper: LIT-tmp94ci9
title: 'Bacon, Cheng and Rajan — A unified theory of garbage collection'
version: 1
history:
- version: 1
  date: '2026-12-13'
  note: >-
    Read in full by a delegated reader for LEAD-tmp7hpp8, §§1-9, from the
    copy on a course reading list (Weimer, University of Michigan, ADR-074):
    https://web.eecs.umich.edu/~weimerw/2012-4610/reading/bacon-garbage.pdf,
    a PDF of the published OOPSLA '04 pages 50-68 with ACM's notice. The
    cost formulae of §7 were read for their structure and not checked term
    by term; the references were skipped. The publisher's copy at
    dl.acm.org served a Cloudflare challenge on 2026-12-13 and was not
    retried; a second copy on the same course site (2014 offering) was not
    fetched, being a duplicate.
date: '2026-12-13'
summary: >-
  Tracing and reference counting compute one fix-point equation over the
  object graph, tracing its least and counting its greatest solution, which
  differ by exactly the cyclic garbage; every practical collector is a
  hybrid that partitions memory and assigns one or the other to each
  partition and boundary, and any collector of a subset alone counts
  references at that subset's boundary. Read for [LEAD-tmp7hpp8](../leads.d/LEAD-tmp7hpp8.md), against
  [CLAIM-1412](../claims.d/CLAIM-1412.md)'s contrast of tracing and counting.
---
<!-- inactive-ok-file: ARG-tmpnjs8j ARG-tmpu0zl4 THEORY-tmpdwqgx — Proposed; readings and arguments of the forgetting lead (LEAD-tmp7hpp8), cited with their standing -->
<!-- inactive-ok-file: CLAIM-1412 CLAIM-1389 CLAIM-1448 CLAIM-1395 CLAIM-1403 TERM-186 — Proposed; the forgetting line's claims and term this reading bears on -->

# NOTE-tmpc8jq2: Bacon, Cheng and Rajan — A unified theory of garbage collection

## Contribution

The two classical ways of finding garbage, tracing from roots and counting
references, are shown to be one algorithm run from opposite ends: tracing
starts from the roots with counts at zero and increments them to the true
count of the live objects; counting starts from the "anti-roots" (objects
whose counts were decremented) with counts too high and decrements them,
finding the dead. From this the authors classify every practical collector
as a hybrid, fixed by how it partitions memory and which method it uses in
each partition and across each boundary, and give one cost model for all
of them ([THEORY-tmpdwqgx](../theory.d/THEORY-tmpdwqgx.md)).

## Key results

- **The fix-point equation** (§3.2, eq. 1). ρ(x) = [x : x ∈ R] ⊎
  [(w, x) : (w, x) ∈ E ∧ ρ(w) > 0]; reclaimed are the vertices with
  ρ(v) = 0. "In general, there may be many such fix-points ... Clearly, we
  wish to collect the garbage identified by the least fix-point."
- **Duality** (§3.1). "Formally, in the absence of cycles, reference
  counting computes the graph complement of tracing." (§3.4) "By changing
  two characters in the heart of the algorithm, we have changed from
  tracing to reference counting!"
- **Least against greatest** (§3.4). "while tracing computes the least
  fix-point ... reference counting computes the greatest fix-point. The set
  difference between these two solutions comprises the cyclic garbage."
- **Cycle collection is a condition on sets** (§5.2, eq. 3). Cyclic garbage
  is a set S with no roots and no edges into it from outside: "S is a set
  which contains no roots and only internal references." With n strongly
  connected components of cyclic garbage there are between n + 1 and 2^n
  fix-points (the copy's text reads "2n"; its superscript is lost).
- **All real collectors are hybrids** (§4). "the only fundamental
  differences between various collectors are in the division of storage,
  and in the assignment of responsibility for maintenance of reference
  counts in the different divisions to either tracing or reference
  counting."
- **Barriers and remembered sets are counting** (§4.2, §4.3.1). "the
  presence of a write barrier is an indication of some sort of reference
  count-like behavior"; "The remembered set is in fact a set representation
  of non-zero reference counts". And "Since we do not keep track of pointers
  from the nursery into the mature space, the mature space can not be
  collected independently."
- **Collecting a subset is counting at its boundary** (§6.1). "any algorithm
  that collects some subset of objects independently is fundamentally
  making use of reference counting." Hence cycles that cross partitions: the
  older-first collector is incomplete because "cyclic garbage can
  permanently span multiple macro-nodes" (§6.4), while the train algorithm
  is complete because it moves each externally referenced object into the
  referring train until a whole train is dead (§6.3.2).
- **The right design depends on the domain** (§4.2, §6.6). Counting the
  roots and tracing the heap is bad in a language runtime, but "if the cost
  of writing a root pointer was already fairly high, and finding the roots
  by scanning was very expensive, then reference counting the roots might
  be the best solution"; "'obviously bad' garbage collection algorithms may
  work very well when garbage collection is applied to other domains". The
  log-structured filesystem cleans "old segments with low reference
  counts".
- **The cost model** (§7). Collection cost κ, frequency φ, mutation
  overhead µ and metadata space σ, with total time τ = φκ + µ (eq. 6);
  coefficients left implicit.
- **Conclusions** (§9). Three design decisions: Partition, Traversal and
  Trade-offs. "the existence of cycles is what makes garbage collection
  inherently non-incremental: cycle collection is 'trace-like'."

## Assumptions

Fixed-size objects (fragmentation ignored); collection triggered only when
the free list is empty; for §7, a steady-state mutator with constant
allocation rate and garbage fraction, which the authors call "unrealistic";
uniprocessor and non-concurrent collectors; liveness taken to be
reachability from a known, complete root set.

## Concepts

Fix-point formulation; least and greatest fix-point; anti-roots; "matter"
and "anti-matter"; deferred reference counting and the zero count table;
partial tracing; macro-node and macro-node edge; remembered set as a
reference count; trial deletion and "purple" candidate roots; sticky
counts; train algorithm; older-first collection; space-time trade-off.

## Bearing on the record

- **[CLAIM-1412](../claims.d/CLAIM-1412.md): supports one half, qualifies the other; by analogy.**
  Counting keeps exactly the cyclic garbage that tracing frees (§3.4), so a
  cluster of obsolete entries citing one another is what counting keeps
  and tracing from roots lets go. But the reference counting of the
  collectors is not "how often entries are cited": it asks only whether an
  object has a reference from something itself counted live (ρ(w) > 0),
  both methods count the roots' contributions, and without cycles they
  agree. The contrast the claim draws, roots against citation counts, is a
  contrast with a popularity score, which neither method is. [ARG-tmpu0zl4](../arguments.d/ARG-tmpu0zl4.md)
  holds the support for the cycle half.
- **[CLAIM-1389](../claims.d/CLAIM-1389.md): qualifies; a parallel in form.** The requirement join
  propagated to a fixed point is eq. 1 with a lattice in place of a count.
  In eq. 1 an edge counts only when its source is itself counted, and the
  least solution is the wanted one. A use that imposes its requirement
  whatever the user's own requirement, or an iteration started from
  conservative retention, computes a greater fix-point and keeps
  self-sustaining clusters, which is counting. The claim's text already
  asks for monotonicity in the source and iteration from the bottom; the
  reading makes the condition explicit.
- **[CLAIM-1448](../claims.d/CLAIM-1448.md): a weak parallel.** Cycle collection needs a condition on a
  set S, not per object, as alternative support needs a requirement on a
  set of grounds; the structures differ and the derivation is untouched.
- **[CLAIM-1395](../claims.d/CLAIM-1395.md): supports the mechanism, qualifies its direction.** A
  cross-tier index maintained by a barrier is a reference count at a tier
  boundary (§4.3.1), with counting's per-change cost. Collectors record
  only old-to-young pointers, so only the young region can be collected
  alone. The claim's case is the other direction; [ARG-tmpnjs8j](../arguments.d/ARG-tmpnjs8j.md).
- **[TERM-186](../terms.d/TERM-186.md) and its tiers: qualifies.** Tiers are Bacon's partitions. By
  §6.1, reviewing one tier alone counts references at its boundary, and a
  cluster of dead entries spanning two tiers is never found by single-tier
  passes.
- **[CLAIM-1403](../claims.d/CLAIM-1403.md): a parallel.** κ, φ, µ and σ are the cost of a review pass,
  how often it runs, the cost added to each filing, and the bookkeeping
  kept; the claim prices a tier per entry, Bacon prices a collector.
- **[QUESTION-552](../questions.d/QUESTION-552.md): background, and a frame.** The three decisions,
  partition, traversal per partition, trade-offs per partition, have the
  shape of the answer the question asks for.
- **[LEAD-289](../leads.d/LEAD-289.md): supports.** Mark-and-review is the least fix-point from
  declared roots; the strongly connected components outside the closure
  are what counting would keep.
- **[LEAD-315](../leads.d/LEAD-315.md): qualifies its regional and minor passes.** A pass over one
  region counts at the region boundary (§6.1), so clusters spanning regions
  need a periodic whole-record pass or a train-like rule.
- **[THEORY-380](../theory.d/THEORY-380.md): a parallel.** Eq. 1 is a least fixed point of a monotone
  system, as Datalog provenance is.
- **[CLAIM-1427](../claims.d/CLAIM-1427.md): none.**

## Limitations

The "theory" is of detection, not of what liveness should mean: it takes
liveness to be reachability from complete roots, which is the premise
[CLAIM-1412](../claims.d/CLAIM-1412.md) denies for a record. Costs are linear forms with unstated
coefficients, so §7 compares structures, not numbers, under steady-state
assumptions the authors call unrealistic. Concurrency is out of scope. The
claim that "all" high-performance collectors are hybrids is shown by
classifying the collectors surveyed, not proved.
