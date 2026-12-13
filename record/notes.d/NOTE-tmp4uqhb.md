---
status: Read
paper: LIT-tmpel7o9
title: 'Wilson — Uniprocessor garbage collection techniques'
version: 1
history:
- version: 1
  date: '2026-12-13'
  note: >-
    Read by a delegated reader for LEAD-tmp7hpp8, from the copy on a course
    page (Tanter, CC5116, Universidad de Chile, ADR-074):
    https://users.dcc.uchile.cl/~etanter/CC5116/gcsurvey.pdf, a PDF of 34
    pages. The text read is the author's manuscript of the IWMM 1992 paper
    itself, in LLNCS style, with the footnote "This paper will appear in the
    proceedings of the 1992 International Workshop on Memory Management
    (St. Malo, France, September 1992) in the Springer-Verlag Lecture Notes
    in Computer Science series"; it is not the longer draft "[Submitted to
    ACM Computing Surveys]" that most mirrors carry under the name bigsurv
    or gcsurvey. That draft, 67 pages, was located on a faculty page
    (https://people.cs.umass.edu/~emery/memory/papers/wils92c/paper.pdf) and
    opened only to confirm that it is a different text (its contents add
    §7.1 Weak Pointers and §7.2 Finalization); nothing from it is quoted or
    relied on. A course copy of the draft at cs.tufts.edu returned no bytes
    on 2026-12-13. Read in full: §§1-5; §2.5 (Baker's treadmill) and
    §§3.2-3.3 (Baker's read barrier, the treadmill) skimmed; references
    skipped. Pages cited are the manuscript's. Quotations restore the
    ligatures (fi, ff, ffi) that text extraction dropped.
date: '2026-12-13'
summary: >-
  An introductory survey of uniprocessor garbage collection: reference
  counting, mark-sweep, mark-compact, copying, incremental tracing through
  tricolor marking and read or write barriers, and generational collection.
  Its theses are that every strategy trades space for detection work, that
  constant factors and locality rather than asymptotic complexity decide
  among collectors, and that a collector frees only what no legal future
  action can reach. Read for [LEAD-tmp7hpp8](../leads.d/LEAD-tmp7hpp8.md).
---
<!-- inactive-ok-file: ARG-tmpnjs8j ARG-tmpy5jte CLAIM-1389 CLAIM-1448 THEORY-tmp0lsym — Proposed; readings and arguments of the forgetting lead (LEAD-tmp7hpp8), cited with their standing -->
<!-- inactive-ok-file: CLAIM-1412 CLAIM-1395 CLAIM-1361 CLAIM-1403 — Proposed; the forgetting line's claims this reading bears on -->

# NOTE-tmp4uqhb: Wilson — Uniprocessor garbage collection techniques

## Contribution

A shared vocabulary and a cost frame for collectors, written as an
introduction: detection against reclamation, conservatism, floating
garbage, tricolor marking, read and write barriers, snapshot-at-beginning
against incremental update, generations and the pointers between them
([THEORY-tmp0lsym](../theory.d/THEORY-tmp0lsym.md)). It states plainly the premise of a collector's guarantee
and the space-time trade-off common to all strategies.

## Key results

- **Liveness is reachability, a conservative criterion** (§1.2, p. 2):
  "garbage collectors use a 'liveness' criterion that is somewhat more
  conservative than those used by other systems. In an optimizing compiler,
  a value may be considered dead at the point that it can never be used
  again ... A garbage collector typically uses a simpler, less dynamic
  criterion, defined in terms of a root set and reachability from these
  roots."
- **The guarantee and its premise** (§1.2, p. 3): "Any object that is not
  reachable from the root set is garbage, i.e., useless, because there is
  no legal sequence of program actions that would allow the program to
  reach that object. Garbage objects therefore can't affect the future
  course of the computation".
- **Liveness is global** (§1.1, p. 1): "Since liveness is a global
  property, this introduces nonlocal bookkeeping into routines that might
  otherwise be orthogonal".
- **Counting is conservative** (§2.1, p. 5): "reference counting really
  only determines a conservative approximation of true liveness. If an
  object is not pointed to by any variable or other object, it is clearly
  garbage, but the converse is often not true." Programmers using counting
  systems "have modified their programming style to avoid the creation of
  cyclic garbage, or to break cycles before they become a nuisance."
- **Three cost components** (§2.6, p. 15): "(1) the initial work required
  at each collection, such as root set scanning, (2) the work done at per
  unit of allocation ... and (3) the work done during garbage detection
  (e.g., tracing)."
- **Copying costs in proportion to what survives** (§2.4, p. 13): "The work
  done at each collection is proportional to the amount of live data at the
  time of garbage collection ... decreasing the frequency of garbage
  collections will decrease the total amount of garbage collection effort."
- **The trade-off is universal** (§2.7, p. 16): "All garbage collection
  strategies involve similar space-time tradeoffs—garbage collections are
  postponed so that garbage detection work is done less often, and that
  means that space is not reclaimed as quickly."
- **The cost of keeping is locality** (§2.7, p. 16): "The problem is an
  indirect result of the use of garbage collection—by the time space is
  reclaimed and reused, it's likely to have been paged out".
- **Floating garbage** (§3, p. 17): "Some floating garbage may go
  unreclaimed because the collector has already categorized the object as
  live before the mutator frees it. This garbage is guaranteed to be
  collected at the next cycle".
- **Tricolor invariant** (§3.1, p. 18): the mutator must "preserve the
  invariant that no black object hold a pointer directly to a white
  object"; to defeat the collector it must both "1) write a pointer to a
  white object into a black object and 2) destroy the original pointer
  before the collector sees it."
- **Snapshot against incremental update** (§§3.4-3.5, pp. 22-23). A
  snapshot collector fixes "the graph of reachable objects ... at the moment
  garbage collection starts" and is "more conservative": "no objects can be
  freed during collection". Incremental update "attempts to retain the
  objects that are live at the end of garbage collection", rescanning
  objects the mutator stored into.
- **Generations** (§4, pp. 24-25): "usually between 80 and 98 percent of
  all newly-allocated objects die within a few million instructions"; "Of
  the ones that do survive to be copied once, however, a large fraction
  survive through many collections."
- **Which direction is remembered** (§4.2, p. 29): "all references from old
  to new memory must be located at scavenge time, and used as roots";
  tracking new-to-old "is more costly, however, because there are typically
  many more pointers from new to old than from old to new. This is a
  consequence of the way references are typically created—by creating a
  new object that refers to other objects which already exist."
- **Remembered pointers are conservative** (§4.2, p. 29): "An object in old
  memory may already have died, but that fact is unknown until the next
  time old memory is scavenged. Thus some garbage objects may be
  preserved".

## Assumptions

A uniprocessor; self-identifying objects; a complete, known root set (the
program's variables and registers); reachability as the liveness
criterion; heap allocation as the clock. Parallel, distributed and
conservative collection are set aside (§5), and this version does not treat
weak pointers.

## Concepts

Garbage detection and reclamation; root set; conservatism; floating
garbage; deferred reference counting; semispace, scavenging, forwarding
pointer; tricolor marking (white, grey, black); read barrier; write barrier;
snapshot-at-beginning; incremental update; allocating black or white;
generational collection, advancement, intergenerational pointer, card
marking; space-time trade-off; locality.

## Bearing on the record

- **[CLAIM-1412](../claims.d/CLAIM-1412.md): supports, by contrast.** The collector's guarantee rests on
  garbage being what "no legal sequence of program actions" can reach. In a
  record a filer can cite any entry in the tree, and [CLAIM-1412](../claims.d/CLAIM-1412.md)'s
  developmental liveness ("A new root can emerge around something that had
  no path from any existing root") is that premise failing. So reachability
  gives review candidates, not disposals, for a reason the collectors' own
  literature gives ([ARG-tmpy5jte](../arguments.d/ARG-tmpy5jte.md)). Counting is confirmed as a conservative
  approximation of reachability, and reachability is set against the
  compiler's finer liveness (§1.2), which is the frame of [LEAD-tmp7hpp8](../leads.d/LEAD-tmp7hpp8.md)'s
  compiler strand.
- **[CLAIM-1395](../claims.d/CLAIM-1395.md): supports the barrier, qualifies the economics.** Remembered
  pointers kept by a write barrier are A's mechanism (§4.2). But the
  collector records old-to-new pointers, the rare direction, so that young
  memory can be collected alone. The claim's case, a new hot claim citing a
  cold one, is new-to-old, the direction Wilson says is numerous and
  usually not recorded, and its purpose is different: to raise review on
  hot dependants when a cold entry's grounds change. [ARG-tmpnjs8j](../arguments.d/ARG-tmpnjs8j.md).
- **[CLAIM-1361](../claims.d/CLAIM-1361.md): supports its source, as background.** The 80 to 98 percent
  figure and the long survival of what survives once are the original of
  A's analogy, as regularities of programs, attributed to other studies;
  they say nothing about records.
- **[CLAIM-1403](../claims.d/CLAIM-1403.md) and [CLAIM-1440](../claims.d/CLAIM-1440.md): parallels.** Deferring review saves detection
  work and costs carrying cost, and the carrying cost that matters is
  locality, what crowds the working set; that is the owner's retrieval cost
  ([CLAIM-1440](../claims.d/CLAIM-1440.md)). Copying's cost in proportion to what survives says a pass is
  cheapest where most of what it examines will go.
- **[QUESTION-552](../questions.d/QUESTION-552.md): background.** The trade-off and the three cost components
  are the economic frame of "what to cool".
- **[LEAD-289](../leads.d/LEAD-289.md): supports.** Mark-and-review is a stop-the-world trace, with
  Wilson's three cost components.
- **[LEAD-315](../leads.d/LEAD-315.md): supports and names "collect against a commit".** Reviewing a
  fixed commit while filing goes on is snapshot-at-beginning: what was live
  at the commit is kept, and what is filed during the pass is kept. Its
  "revalidate ... before that plan is merged" is incremental update.
- **[CLAIM-1389](../claims.d/CLAIM-1389.md), [CLAIM-1448](../claims.d/CLAIM-1448.md), [CLAIM-1427](../claims.d/CLAIM-1427.md): none** in this version.

## Limitations

A survey: its quantitative claims are cited, not shown, and its cost
argument is qualitative. It assumes liveness is reachability and says
nothing of when that premise fails. Weak references, which [CLAIM-1389](../claims.d/CLAIM-1389.md)'s
borrowing needs, are in the longer draft, not this paper.
