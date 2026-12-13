---
status: Read
paper: LIT-tmp5cmir
title: 'Lieberman and Hewitt — A Real Time Garbage Collector Based on the Lifetimes of Objects (A.I. Memo 569A)'
version: 1
history:
- version: 1
  date: '2026-12-13'
  note: >-
    Read by a delegated reader for LEAD-tmp7hpp8, as a stand-in (ADR-114)
    for the CACM 1983 article (LIT-tmpdo3sd), whose publisher PDF at
    https://dl.acm.org/doi/pdf/10.1145/358141.358147 served a Cloudflare
    challenge (HTTP 403) on 2026-12-13. Copy read: MIT A.I. Memo No. 569A,
    "REVISED", October 1981, 38 pages, file AIM-569a.pdf in MIT's DSpace
    (handle 1721.1/6335), fetched through DSpace's documented REST
    interface (ADR-101) at
    https://dspace.mit.edu/server/api/core/bitstreams/c4cfb767-2764-426b-847e-7350f6cfee82/content;
    kind: the authors' institution's repository copy of their own report
    (ADR-074). The PDF is a scan with no text layer (DSpace's own extracted
    text is 38 bytes), so it was OCR'd locally with tesseract 5.3.4 at 300
    dpi; prose came through well, figures did not. Read in full: abstract,
    §§1-12, Appendix 1 (Baker's algorithm). Skimmed: Appendix 2 (the
    algorithm step by step), Appendix 3 (Lisp code), bibliography. Not
    usable: figures 1-5, known from their captions. Page numbers are the
    memo's. The title page's copyright year reads "1987" in the OCR,
    probably a misread "1981"; not relied on.
date: '2026-12-13'
summary: >-
  A proposal, without measurements, for a real-time copying collector that
  divides memory into small regions by generation, condemns young regions
  often and old ones seldom on the stated hypothesis that young regions
  hold most garbage, and keeps condemning a young region cheap by routing
  the rare pointers from older to younger objects, and weak pointers,
  through entry tables. The age policy changes only when the unreachable is
  found, never which objects are kept. Read for [LEAD-tmp7hpp8](../leads.d/LEAD-tmp7hpp8.md).
---
<!-- inactive-ok-file: ARG-tmpr4cl2 ARG-tmptwqrc — Proposed; readings and arguments of the forgetting lead (LEAD-tmp7hpp8), cited with their standing -->
<!-- inactive-ok-file: CLAIM-1361 CLAIM-1389 CLAIM-1412 CLAIM-1368 CLAIM-1395 CLAIM-1448 TERM-186 THEORY-tmpdwqgx ARG-tmpy5jte ARG-tmpnjs8j — Proposed; the forgetting line's entries this reading bears on, and a sibling reading -->

# NOTE-tmp388wa: Lieberman and Hewitt — A Real Time Garbage Collector Based on the Lifetimes of Objects (A.I. Memo 569A)

## Contribution

The first statement of generational garbage collection, under a real-time
constraint, and of the bookkeeping that makes it work. Baker's two
semispaces become many small regions tagged with a generation number; a
region is collected by "condemning" it and evacuating its accessible
objects, and the rate of condemnation falls with the region's age. Because
creating an object can only make pointers to older objects, pointers forward
in time are rare, and the paper forces them through a per-region entry
table, so that condemning a region needs only younger memory and the entry
table scanned. The lifetime premise is stated as a hypothesis and the paper
asks for the measurements that would decide it.

## Key results

- **Renting against buying** (§1, pp. 2-3): "our scheme can be thought of
  as "renting" memory space, where the storage management cost for an
  object is proportional to the time during which the object is used.
  Traditional methods are more like "buying" memory space, since the cost
  for an object is paid once and is always the same".
- **Exploratory material** (§1, p. 3): "Programs which do a lot of internal
  "thinking" will need lots of short-lived objects as "thinking material"
  before they commit themselves to decisions. These programs will need to
  construct hypothetical worlds, which may eventually be thrown away after
  their purpose in helping to make decisions has been served."
- **Age decides where to look** (§3, p. 6): "We will use these fine
  divisions of the address space to vary the rate of garbage collection for
  each region, according to the age of the region. Recently created regions
  will contain high percentages of garbage, and will be garbage collected
  frequently."
- **Pointers point back in time** (§4, p. 9): "Most pointers point backward
  in time, that is, objects tend to point to objects which were created
  earlier." Hence: "The idea is to allow objects to point backward any
  number of generations, but keep track of forward pointers".
- **Entry tables** (§4, pp. 9-10): an older object points to a younger one
  "indirectly through another cell held in an entry table"; when a region
  is condemned, "only newer generations must be scavenged". "We expect these
  pointers to be relatively rare compared to object creation operations so
  the size of entry tables should be relatively small".
- **The heuristic and its price** (§5, p. 12): "A good heuristic is to
  assume that if objects have been around for a long time, that they are
  relatively permanent and will continue to be accessible." Condemning old
  regions less often "will save time which would have been wasted moving
  permanent objects around, at the cost of increasing the time it takes to
  reclaim those objects in the region which do become inaccessible."
- **Cycles across generations** (§5, p. 12): entry tables "are analogous to
  reference counts in keeping track of references to a region", and so
  "would inherit the same inability to deal with circular structures"; the
  remedy is that "condemning a region implies condemning all regions
  younger than the condemned region", done "only from time to time".
- **Weak pointers** (§6, p. 13): a weak pointer "does not protect the object
  pointed to from garbage collection"; the first use given is a global list
  that answers "What are all the objects I currently have?". "When the
  object pointed to by a weak pointer is recycled, the weak pointer should
  be set to null. Thus weak pointers have to be controlled", through the
  same entry tables.
- **The premise is assumed** (§8, p. 17): "We make the plausible assumption
  that the proportion of garbage is higher in younger generations than
  older generations."
- **The measurements asked for** (§9, p. 18): rate of object creation,
  "Average lifetime of objects", "Proportion of forward vs. backward
  pointers", and the "length" of pointers. "To our knowledge, no currently
  existing Lisp system is instrumented in such a way that the kinds of
  measurements we suggest are easily obtainable." "Precise determination of
  how well our garbage collector will perform on real programs ... must
  await actual implementation and measurement."
- **Declared lifetimes change cost, not meaning** (§10, p. 19): an operation
  could create objects "directly in some older generation"; "Of course,
  this decision will have no effect upon the semantics of the program, it
  will only affect the efficiency of garbage collection."
- **Assertions kept forever, tiers** (§10, pp. 19-20): in AMORD and ETHER
  "Once an assertion is made, it remains forever, though belief in the
  assertion may be renounced by further processing"; business data may live
  in "storage hierarchies which make older data progressively harder to
  access, but never impossible."
- **Cheap temporaries, clearer code** (§12, p. 23): "The need to avoid using
  short-lived objects encourages more complex and obscure programming
  techniques."

## Assumptions

- Reachability is liveness, and the generational policy does not change it.
- Creating an object makes only backward pointers; forward pointers need a
  destructive store and are rare.
- A large virtual address space; a microcoded machine that follows
  invisible pointers transparently.
- The lifetime and pointer-direction premises are hypotheses, not data.

## Concepts

Region; generation and version number; condemning a region; obsolete
object; evacuation; scavenging, and a "wave" of scavenging; invisible
(forwarding) pointer; entry table, an early remembered set kept as an
indirection; forward and backward pointers in time; weak pointer;
coalescing old generations; real-time (bounded per-operation) collection;
renting against buying storage.

## Bearing on the record

**The finding across this lead's collector readings.** In this paper the
policy (how often a region is condemned, by its age) decides only when and
at what cost the unreachable is found; what may go is fixed by
reachability, and the policy "will have no effect upon the semantics of the
program" (p. 19). Ungar ([NOTE-tmph2o1v](NOTE-tmph2o1v.md)) and Hayes ([NOTE-tmpech7c](NOTE-tmpech7c.md)) have the
same structure. The record's borrowings take the policy, but a record has
no counterpart of reachability that settles what can never be used again
([ARG-tmpy5jte](../arguments.d/ARG-tmpy5jte.md)), so in a record the policy becomes the retention decision
itself; that is where [CLAIM-1368](../claims.d/CLAIM-1368.md)'s loop enters. Offered to the owner by the
lead, not filed as a claim; dated note on [QUESTION-552](../questions.d/QUESTION-552.md).

- **[CLAIM-1361](../claims.d/CLAIM-1361.md): supports its form and its caution, qualifies its
  transfer.** The source held the generational premise as [CLAIM-1361](../claims.d/CLAIM-1361.md) does,
  as empirical and untested: a "plausible assumption" awaiting
  "measurement" (pp. 17-18). The "thinking material" passage (p. 3) is
  close to A's "Many newly formulated distinctions are exploratory". The
  qualification: here age changes only cost, never what is kept; in a
  record that reviews young entries often and cools old ones, age changes
  what is met. [ARG-tmptwqrc](../arguments.d/ARG-tmptwqrc.md), with Ungar.
- **[CLAIM-1412](../claims.d/CLAIM-1412.md): qualifies.** Entry tables count references at the
  generational boundary and keep cross-generation cycles until an
  occasional collection of everything younger. A record reviewed tier by
  tier with a cross-tier index would keep a self-citing cluster spanning
  the tiers in the same way. [ARG-tmpr4cl2](../arguments.d/ARG-tmpr4cl2.md); the general form is
  [THEORY-tmpdwqgx](../theory.d/THEORY-tmpdwqgx.md)'s.
- **[CLAIM-1395](../claims.d/CLAIM-1395.md): bears against its cost argument, with [ARG-tmpnjs8j](../arguments.d/ARG-tmpnjs8j.md).** LH
  keep only forward-in-time pointers in entry tables because they are rare
  (p. 10). A record's new hot entry citing an old cold one is a backward
  pointer, the common direction, so an index of such references is not
  small. This supports the rejection in [ARG-tmpnjs8j](../arguments.d/ARG-tmpnjs8j.md); the reader's report
  first read it the other way and is corrected here.
- **[CLAIM-1389](../claims.d/CLAIM-1389.md): parallel.** Weak pointers that do not protect their target
  and must be set to null when it goes (p. 13) are [CLAIM-1389](../claims.d/CLAIM-1389.md)'s relations
  that impose no retention requirement, with the clean-up step Crafting
  Interpreters also shows ([NOTE-tmp4rk7n](NOTE-tmp4rk7n.md), §26.5.1). The paper's first use
  of a weak pointer is an index of all objects of a kind, which is what the
  record's generated views are.
- **[CLAIM-1368](../claims.d/CLAIM-1368.md): bounds, by contrast.** The collector's age policy cannot
  confirm itself because it never decides liveness.
- **[LEAD-294](../leads.d/LEAD-294.md): supports its design, and adds a measure.** §9 is the software
  case's measurement programme. Its third item has a record analogue
  [LEAD-294](../leads.d/LEAD-294.md) lacks: the share of relations pointing forward in time (an older
  entry revised to cite a newer one), which sets the size of any cross-tier
  index.
- **[TERM-186](../terms.d/TERM-186.md): parallel.** "storage hierarchies which make older data
  progressively harder to access, but never impossible" (p. 20) is a
  source statement of availability tiers without erasure.
- **[CLAIM-1448](../claims.d/CLAIM-1448.md): none.** In a collector every pointer of a live object keeps
  its target live; there is no alternative support.
- **[NOTE-tmp4rk7n](NOTE-tmp4rk7n.md): parallel.** Crafting Interpreters' Design Note states the
  same premise as empirical; this is its origin.

## Limitations

- No implementation and no measurement; the paper says so. The
  introduction's "Our observations of large Lisp programs indicate that
  there is much to be gained" (p. 2) gives no data.
- The cross-generation cycle remedy is sketched, not analysed; region size
  and condemnation rate are left open.
- This is the 1981 memo, read from OCR; the CACM 1983 text may differ.
