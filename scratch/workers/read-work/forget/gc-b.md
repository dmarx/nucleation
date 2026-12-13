# Findings: forget gc-b (LEAD-tmp7hpp8, generations and ephemerons)

Reader's findings for LIT-tmpdo3sd (Lieberman and Hewitt), LIT-tmpoxvxq
(Ungar) and LIT-tmp1h6bs (Hayes), read against QUESTION-552, CLAIM-1361,
CLAIM-1389, CLAIM-1448, CLAIM-1412, CLAIM-1368, LEAD-294 and NOTE-tmp4rk7n
(Crafting Interpreters). Brief: read-and-file step 5 and the reader's brief
(ADR-068). Date of every fetch: 2026-12-13.

## Copies located (step 5; ADR-074, ADR-101)

### LIT-tmpdo3sd, Lieberman and Hewitt

- https://dl.acm.org/doi/pdf/10.1145/358141.358147 (publisher; OpenAlex
  lists it as bronze OA). HTTP 403, Cloudflare "Just a moment..." challenge,
  2026-12-13. Stopped there; not retried.
- MIT DSpace, handle 1721.1/6335 (https://hdl.handle.net/1721.1/6335):
  A.I. Memo No. 569A, "REVISED", October 1981, 38 pages, the authors'
  institutional technical report. Reached through DSpace's documented REST
  interface (ADR-101): item
  https://dspace.mit.edu/server/api/core/items/d4d7f1e4-2869-4600-9dca-007d2acda726,
  bitstream AIM-569a.pdf
  https://dspace.mit.edu/server/api/core/bitstreams/c4cfb767-2764-426b-847e-7350f6cfee82/content
  (302 to the repository's CDN, HTTP 200, application/pdf). Kind: the
  authors' institution's repository copy of their own report (a version of
  the work, not the CACM text). A scanned image PDF with no text layer (the
  repository's own extracted text is 38 bytes); OCR'd locally with
  tesseract 5.3.4 at 300 dpi. READ.
- CiteSeerX summaries (OpenAlex): not tried; the brief records that their
  PDF links redirect to web.archive.org, which this session cannot reach.

### LIT-tmpoxvxq, Ungar

- https://dl.acm.org/doi/pdf/10.1145/800020.808261: HTTP 403, Cloudflare
  challenge, 2026-12-13. Stopped.
- https://people.cs.umass.edu/~emery/classes/cmpsci691s-fall2004/papers/p157-ungar.pdf:
  course reading-list copy (Emery Berger's CMPSCI 691S, UMass Amherst, fall
  2004) of the published ACM text, pp. 157-167, 11 pages, with text layer.
  HTTP 200. Kind: course page (ADR-074, ADR-113). READ.
- https://prl.khoury.northeastern.edu/img/u-sde-1984.pdf: research-group
  page (Northeastern's Programming Research Laboratory); byte-identical to
  the UMass copy (cmp). Lawful; not read separately.
- Course slides on the paper, not read: cs.utexas.edu/~mckinley/395Tmm/talks/Feb-9-Ungar.pdf,
  cs.purdue.edu/homes/hosking/661-12/20120216.pdf.

### LIT-tmp1h6bs, Hayes

- https://dl.acm.org/doi/pdf/10.1145/263700.263733: HTTP 403, Cloudflare
  challenge, 2026-12-13. Stopped.
- https://static.aminer.org/pdf/PDF/000/522/273/ephemerons_a_new_finalization_mechanism.pdf:
  the published OOPSLA '97 text (pp. 176-183, ACM notice on p. 176), 8
  pages, text layer. HTTP 200. Kind: scholarly third-party site (AMiner,
  an academic search service, of the kind ADR-074 names with Semantic
  Scholar and SciSpace). The filer should confirm the kind; no course copy
  was found. READ.

## Work 1: LIT-tmpdo3sd, Lieberman and Hewitt

### Provenance

- Read: MIT A.I. Memo No. 569A, "A Real Time Garbage Collector Based on the
  Lifetimes of Objects", Henry Lieberman and Carl Hewitt, marked "REVISED",
  October 1981 (running header "October 12, 1981"), 38 pages, from MIT
  DSpace by its REST interface (ADR-101), address above. Format: scanned
  PDF, OCR'd here (tesseract 5.3.4, 300 dpi grey). OCR quality good for
  prose; figures garbled.
- Read in full: abstract, §§1-12, Appendix 1 (Baker's algorithm). Skimmed:
  Appendix 2 (step-by-step algorithm), Appendix 3 (Lisp code), bibliography.
  Not usable: figures 1-5 (captions only).
- This is NOT the CACM text the LIT names (CACM 26(6):419-429, June 1983).
  Hayes's bibliography (LIT-tmp1h6bs, p. 181) gives the lineage: "Also
  report TM-184, Laboratory for Computer Science, MIT, Cambridge, MA, July
  1980 and AI Lab Memo 569, 1981." The CACM version could differ in detail;
  page references below are the memo's. The filer should say the NOTE reads
  the 1981 memo as the work's version (or file the memo as its own LIT, per
  ADR-114, if the record prefers), not the CACM article.
- Metadata check: authors Henry Lieberman and Carl Hewitt (Crossref's
  "Lieberman" correct); MIT AI Laboratory and Laboratory for Computer
  Science. The memo's title page OCR reads "© MASSACHUSETTS INSTITUTE OF
  TECHNOLOGY 1987"; probably "1981" misread; not relied on.

### Summary

The paper proposes a garbage collector that makes storage for short-lived
objects cheaper than storage for long-lived ones. It extends Baker's
real-time copying collector: instead of two semispaces, the address space is
divided into small regions tagged with a generation number; a region is
collected by "condemning" it and evacuating its accessible objects, and
young regions are condemned often, old ones seldom. Because most pointers
point backward in time (an object can only point at objects that existed
when it was made), pointers from older to younger generations are forced
through an indirection "entry table", so condemning a region requires
scavenging only younger regions and the region's entry table. Weak pointers
go through the same entry tables. The paper is a proposal: it offers no
measurements and lists the measurements that would decide it.

### Contribution

The first statement of generational collection (with the real-time
constraint), and of the bookkeeping that makes it work: the asymmetry of
pointer direction exploited by recording only forward-in-time pointers. It
states the "lifetime" premise as a hypothesis about program behaviour,
explicitly unmeasured.

### Key results (memo pages)

- The cost model, "renting" against "buying" (§1, pp. 2-3): "our scheme can
  be thought of as "renting" memory space, where the storage management cost
  for an object is proportional to the time during which the object is
  used. Traditional methods are more like "buying" memory space, since the
  cost for an object is paid once and is always the same".
- The lifetime premise as observation (§1, p. 2): "These short-lived objects
  account for a large proportion of storage use"; "Our observations of large
  Lisp programs indicate that there is much to be gained" (no data given).
- Exploratory material (§1, p. 3): "Programs which do a lot of internal
  "thinking" will need lots of short-lived objects as "thinking material"
  before they commit themselves to decisions. These programs will need to
  construct hypothetical worlds, which may eventually be thrown away after
  their purpose in helping to make decisions has been served."
- Age as a policy for where to look (§3, p. 6): "We will use these fine
  divisions of the address space to vary the rate of garbage collection for
  each region, according to the age of the region. Recently created regions
  will contain high percentages of garbage, and will be garbage collected
  frequently."
- Pointer direction (§4, p. 9): "Most pointers point backward in time, that
  is, objects tend to point to objects which were created earlier."
  "The idea is to allow objects to point backward any number of
  generations, but keep track of forward pointers".
- Entry tables (§4, pp. 9-10): an older object points to a younger one
  "indirectly through another cell held in an entry table"; "When an region
  R is condemned, only newer generations must be scavenged".
- The heuristic (§5, p. 12): "A good heuristic is to assume that if objects
  have been around for a long time, that they are relatively permanent and
  will continue to be accessible."
- The trade (§5, p. 12): collecting old regions less often "will save time
  which would have been wasted moving permanent objects around, at the cost
  of increasing the time it takes to reclaim those objects in the region
  which do become inaccessible." "Recovering storage for old inaccessible
  objects is costly, since all the more recent memory must be scavenged."
- Cycles across generations (§5, p. 12): entry tables "are analogous to
  reference counts in keeping track of references to a region" and "would
  inherit the same inability to deal with circular structures"; the remedy
  is to condemn a region together with "all regions younger than the
  condemned region", "only from time to time".
- Weak pointers (§6, p. 13): one "which does not protect the object pointed
  to from garbage collection"; uses: a global list answering "What are all
  the objects I currently have?", and part/whole back-pointers. "When the
  object pointed to by a weak pointer is recycled, the weak pointer should be
  set to null. Thus weak pointers have to be controlled".
- The premise is assumed (§8, p. 17): "We make the plausible assumption that
  the proportion of garbage is higher in younger generations than older
  generations." And "If we grant our hypothesis that most of the garbage
  occurs in younger generations".
- The measurements asked for (§9, p. 18): rate of object creation, "Average
  lifetime of objects", "Proportion of forward vs. backward pointers", and
  pointer "length" (locality). "To our knowledge, no currently existing Lisp
  system is instrumented in such a way that the kinds of measurements we
  suggest are easily obtainable." "Precise determination of how well our
  garbage collector will perform on real programs ... must await actual
  implementation and measurement."
- Declared lifetimes (§10, p. 19): users may create objects "directly in some
  older generation"; "Of course, this decision will have no effect upon the
  semantics of the program, it will only affect the efficiency of garbage
  collection."
- Permanent assertions and tiers (§10, pp. 19-20): in AMORD and ETHER "Once
  an assertion is made, it remains forever, though belief in the assertion
  may be renounced by further processing"; future "viewpoints ... may allow
  some knowledge to become inaccessible and be reclaimed". Business data:
  "storage hierarchies which make older data progressively harder to
  access, but never impossible."
- Cheap temporaries improve style (§12, pp. 21-24): "The need to avoid using
  short-lived objects encourages more complex and obscure programming
  techniques"; "program transformation is no substitute for an efficient
  garbage collector".

### Assumptions

Reachability is the liveness criterion and is not changed by the
generational policy (the policy changes only when the unreachable is found).
Object creation can only make backward pointers; forward pointers need a
destructive store and are rare. A virtual memory with a large address space.
The lifetime and pointer-direction premises are assumed, not measured.

### Concepts

Region; generation and version number; condemning; obsolete object;
evacuation; scavenging (wave of scavenging); invisible (forwarding) pointer;
entry table (an early remembered set, as indirection rather than a set);
forward and backward pointers in time; weak pointer; coalescing
generations; real-time (bounded per-operation) collection; renting against
buying storage.

### Verdict on the LIT's registered summary

"the first generational collector, collecting regions by age on the
observation that young objects die sooner": substantially right, with two
corrections. (1) It is a proposal, not an implemented or measured
collector; the premise is a "plausible assumption" and "hypothesis", not a
reported observation (the introduction's "Our observations" are not shown).
(2) Real time and pointer direction are as central as age. Also: the CACM
1983 text was not read; the 1981 memo was.

### Bearing on the entries read against

- QUESTION-552: background and partial answer to item 1 ("What to cool").
  The collector separates where it looks (a cost policy by age) from what
  goes (reachability). Its §10 "storage hierarchies which make older data
  progressively harder to access, but never impossible" is the earliest
  statement read here of tiers as availability without erasure.
- CLAIM-1361: supports the borrowing's form, and qualifies its standing. The
  source itself held the generational premise as an untested hypothesis
  and asked for the measurements CLAIM-1361 and LEAD-294 propose (lifetimes,
  survival). CLAIM-1361's "whether it holds is empirical" is therefore
  faithful to the original, not a hedge added in translation. The "thinking
  material" passage (p. 3) is a near-literal source for A's "Many newly
  formulated distinctions are exploratory". Qualification: in the collector,
  the age policy "will have no effect upon the semantics of the program"
  (p. 19); it changes cost, never which live objects survive. A record that
  reviews young entries often and cools old ones changes what is met
  (CLAIM-1368), so the record's version is a policy on retention itself,
  which the source's is not.
- CLAIM-1389: parallels. Weak pointers that "do not protect the object" and
  must be "set to null" when it is recycled, and "have to be controlled"
  (routed through entry tables), match CLAIM-1389's relations that impose no
  retention requirement and the clean-up step Crafting Interpreters
  (NOTE-tmp4rk7n, §26.5.1) adds. New point: the paper's first use of a weak
  pointer is an index of all objects of a kind, which is what the record's
  generated views are; an index should not keep its entries alive.
- CLAIM-1448: none directly. In the collector every pointer of a live object
  keeps its target live; there is no alternative support.
- CLAIM-1412: qualifies. The entry tables are "analogous to reference
  counts", and inherit counting's blindness to cycles at the generational
  boundary; the remedy is an occasional collection of all younger regions
  together. A record that cools by tier and keeps a cross-tier index
  (CLAIM-1395) would keep alive any cluster of cold and hot entries that cite
  each other across the boundary, until an occasional whole review. This is
  CLAIM-1412's "cluster of obsolete claims" reappearing inside a tracing
  scheme, and agrees with THEORY-tmpdwqgx (Bacon et al., sibling reading).
- CLAIM-1368: bounds. The collector's age policy cannot confirm itself,
  because it never decides liveness; CLAIM-1368's loop exists only once the
  policy that decides where to look also decides what is used.
- LEAD-294: supports the design. §9 is a measurement programme for the
  software case of the same kind: creation rate, lifetime distribution,
  proportion of forward pointers. The record's analogue of the last is
  measurable and not in LEAD-294: the share of relations that point to
  entries filed later than their source (forward in time: revisions of old
  entries to cite new ones). If most relations point backward in time, a
  cross-tier index for cold-to-hot references stays small, as LH predicted
  for entry tables.
- NOTE-tmp4rk7n: parallels. The book's generational Design Note restates
  this premise as empirical; LH is the origin it does not cite.
- Also bears on CLAIM-1395 (not on the list; found in the recheck): its
  mechanism, an index of references that cross tiers, is LH's entry table.
  LH adds why it can be small: creation makes only backward pointers.

### Toward a theory of productive forgetting

- Criterion for what may go: unreachability; age decides only where and how
  often to look for it.
- Cost counted: work per reclaimed cell ("How much work does the garbage
  collector have to do per memory cell reclaimed?", p. 17), plus a bounded
  cost per operation (real time) and the overhead on forward stores.
- Guarantee: safety unchanged (nothing reachable is reclaimed), each
  operation bounded in time; the price is that old garbage lingers longer.
- Failure guarded against: wasted re-examination of permanent data; long
  pauses; dangling weak references; and a design failure, that costly
  temporaries push programmers to "more complex and obscure" code (§12),
  which is the record's analogue of filing too little because filing is
  expensive.

### Limitations

No implementation, no measurement; the premises (short lifetimes, backward
pointers) are asserted and the paper says so. The cross-generation cycle
remedy is sketched, not analysed. Region size and condemnation rate are left
open. Read from a scanned memo, not from the CACM text.

### Candidate THEORY sentence

Lieberman and Hewitt propose (1981 memo; CACM 1983) a real-time copying
collector that collects small regions at a rate falling with their age, on
the stated but unmeasured hypothesis that young regions hold most garbage,
and that keeps condemning a young region cheap by routing the rare pointers
from older to younger objects through per-region entry tables, so that the
age policy changes only the cost and timing of reclaiming unreachable
objects, never which objects are kept.

promote_when: a reading of the CACM 1983 text confirms that it keeps the
memo's design (regions by generation, condemnation rate falling with age,
entry tables for forward pointers) and its statement that the lifetime
premise is a hypothesis awaiting measurement.

## Work 2: LIT-tmpoxvxq, Ungar

### Provenance

- Read: https://people.cs.umass.edu/~emery/classes/cmpsci691s-fall2004/papers/p157-ungar.pdf
  (course copy, address and kind above), PDF with text layer, 11 pages
  (pp. 157-167 of the proceedings), extracted with pdftotext.
- Read in full: §§1-12 with Tables 1-7. Skimmed: the C code appendix
  (scavenge, copyAndForwardObject). Not read: the reference list beyond
  checking [LiH].
- Metadata check: David Ungar, Computer Science Division, EECS, University
  of California, Berkeley. The ACM line on p. 157 reads "©1984 ACM
  0-89791-131-8/84/0400/0157", so April 1984, not the 1984-01-01 Crossref
  date the LIT carries. Venue (per the search listings, not the copy's own
  running head, which the extraction lost): Proceedings of the First ACM
  SIGSOFT/SIGPLAN Software Engineering Symposium on Practical Software
  Development Environments, pp. 157-167; the same text is also indexed as
  SIGPLAN Notices (DOI prefix 10.1145/390011). The p. 157 notice:
  "Permission to copy without fee all or part of this material is granted
  provided that the copies are not made or distributed for direct
  commercial advantage".

### Summary

Ungar reports a collector built into Berkeley Smalltalk and measured on the
Smalltalk-80 macro benchmarks. Objects are new or old. New objects are
created in NewSpace and copied at each scavenge, with survivors from
earlier scavenges, into a survivor space; NewSpace is then empty again. Old
objects that point to new ones form the remembered set, kept by a check on
stores, and serve as roots of the scavenge. An object that survives enough
scavenges is tenured: moved to old space, which is no longer collected
while the system runs but reclaimed offline by mark-and-sweep. The paper
compares reference counting (immediate and deferred), mark-and-sweep,
Ballard's semispaces and Lieberman-Hewitt, and finds Generation Scavenging
cheapest in CPU time and main memory, with pauses short enough for
interactive use.

### Contribution

The first measured generational collector, and the design that became the
standard (nursery, survivor spaces, remembered set kept by a store check,
tenuring by survival count). It names the tenuring problem: premature
promotion.

### Key results (proceedings pages)

- The premise, asserted as measured (§8, p. 160-161): "Measurements of
  object lifetimes proved that young objects die young and old objects
  continue to live." No lifetime data or distribution is shown in the paper.
- The result of switching from reference counting (§8): "an eightfold
  reduction in the percentage of time spent reclaiming storage-from 13% to
  1.5%"; "BS ran 1.7 times faster than before."
- Remembered set (§8.1): "All old objects that reference new ones are
  members of the remembered set. Objects are added to this set as a side
  effect of store instructions." "a traversal in new space, starting at the
  remembered set can find all live new objects."
- Cost proportional to survivors (§8.1): "The scavenge incurs a space cost of
  only one bit per object. Its time cost is proportional to the number of
  live new objects and thus is small."
- Tenuring (§8.1): "If a new object survives enough scavenges, it moves to
  the old object area and is no longer subject to online automatic
  reclamation. This promotion to old status is called tenuring."
- Two generations, two regimes (Table 5): new space 200 Kb, in main memory,
  reclaimed by scavenging every 16 s in 0.16 s; old space 940 Kb, demand
  paged, reclaimed by mark-and-sweep every 3-8 hours, taking 5 minutes.
- Measurements (Table 6): 3900 kb reclaimed, 9.1 kb tenured, 32 scavenges,
  mean survivors 4.8 Kwords, 320 remembered objects, 190 k checked stores,
  0.1% of time checking stores, median pause 150 ms, max 330 ms.
- The tenuring problem (§8.4): "new objects that have survived several
  scavenges are awarded old status, with the expectation that their
  usefulness will continue. Sometimes this is not the case, and a promoted
  object soon becomes unreachable and wastes old space." In the run, 9100
  bytes, "0.2% of all garbage collected". Remedies proposed: "a stricter
  tenuring policy, an adaptive tenuring policy, or hints from the executing
  program."
- Reference counting's limit (§6.1): "This algorithm cannot reclaim cycles
  of unreachable objects. Even though the whole cycle is unreachable, each
  object in it has a nonzero count."
- Lieberman-Hewitt described (§7.2): "exploits the observation that many
  young objects die quickly"; "At present, there are no published
  performance data on this algorithm."
- Conclusions (§11): "High performance storage reclamation relies on two
  principles: Young objects die young. Therefore a reclamation algorithm
  should not waste time on old objects. For young objects, fatalities
  overwhelm survivors." And (§9): "Copying survivors is much cheaper than
  scanning corpses."
- Credit (§12): Peter Deutsch "first suggested storage reclamation based on
  two generations".

### Assumptions

Reachability from the roots and remembered set is liveness. One system
(Berkeley Smalltalk on a SUN 1.5), one workload (the Smalltalk-80 macro
benchmarks), one run. Interactive use with idle time for offline work.
Stores of new pointers into old objects are rare (320 remembered objects).

### Concepts

Generation Scavenging; NewSpace, PastSurvivorSpace, FutureSurvivorSpace;
scavenge; remembered set; store check; tenuring; tenuring problem
(premature promotion); offline reclamation of old space; pause time;
"copying survivors" against "scanning corpses".

### Verdict on the LIT's registered summary

"collecting young objects often and old ones rarely because most objects die
young": right in outline, with one correction: old objects are not collected
"rarely" online but not at all; they are reclaimed offline, by a different
algorithm, every few hours. The summary also omits what the paper is mostly
about: measurement, and the comparison of reclamation strategies. Date:
April 1984, not January.

### Bearing on the entries read against

- QUESTION-552: background. The two-regime design (cheap frequent review
  of the new, rare offline whole review of the old) is a concrete form of
  "what to cool": old space is still reachable and kept, only exempt from
  online reclamation.
- CLAIM-1361: supports the software original, and qualifies the transfer
  in two ways. (1) The payoff comes from the second principle as much as
  the first: "fatalities overwhelm survivors" makes a copying scavenge cost
  proportional to what survives, and dead objects cost nothing to find. A
  record that reviews young entries reads every young entry, dead or not
  (it "scans corpses"), so the saving the collector gets does not transfer
  unless the review touches only what is reached from roots. (2) Tenuring
  in the source exempts an object from review; CLAIM-1361's promotion "by
  corroboration, downstream use" is a judgment of worth. The tenuring
  problem is the transferable risk: an entry promoted after surviving a few
  reviews that is soon superseded. Also: Ungar's "proved" rests on
  measurements not shown, so the paper is not itself evidence for the
  lifetime premise, only for the collector's cost on one workload.
- CLAIM-1389: none directly (no weak references in the paper).
- CLAIM-1448: none.
- CLAIM-1412: parallels. Ref counting's cycle failure is stated as the
  decisive drawback (§6.1, §6.2), the software form of CLAIM-1412's
  obsolete cluster. The remembered set is a root set added at the boundary,
  a qualification of "roots" in CLAIM-1412: in a generational scheme the
  roots of a partial review include every old object that points into the
  reviewed part.
- CLAIM-1368: bounds, as for LH: tenuring decides where the collector
  looks, not what is live; nothing self-confirms.
- LEAD-294: supports, and offers two measures. Table 6's ratio, tenured
  storage to storage reclaimed (9.1 to 3900 kb), is the analogue of
  LEAD-294's later use of cooled claims; and the tenuring problem gives a
  failure mode A34's list lacks: entries promoted (to Active, or by
  surviving reviews) that are retired soon after. Ungar's age threshold
  ("survives enough scavenges") is counted in collections survived, not
  time; LEAD-294's age policy uses days. Counting reviews survived is the
  closer analogue.
- NOTE-tmp4rk7n: parallels; the book's "promotion after often just a single
  collection" is Ungar's tenuring with a threshold of one.
- CLAIM-1395 (found in the recheck): supports the mechanism by measurement:
  a remembered set maintained by a store check cost 0.1% of CPU time and
  held 320 objects. ARG-tmpnjs8j, which argues this analogy, is an unfilled
  template (its rests_on and concludes are CLAIM-000); this paper would be a
  ground for it.

### Toward a theory of productive forgetting

- Criterion for what may go: unreachability, checked often where most
  objects die and rarely (offline) where few do; survival count decides
  when an object stops being checked online.
- Cost counted: CPU share, main memory, paging, and pause length; the cost
  of a scavenge is proportional to survivors, not to garbage.
- Guarantee: no reachable object is lost; pauses bounded in practice (not by
  construction, since it is not incremental).
- Failure guarded against: distracting pauses, thrashing, uncollected
  cycles; and, by name, premature promotion, which wastes old space until
  the offline collection.

### Limitations

One system, one benchmark suite, one run; no confidence intervals. The
lifetime premise is asserted with data not shown. The tenuring threshold
("enough scavenges") is not given a value or analysed. Old-space garbage is
deferred to offline reclamation, possible because a personal computer has
idle time; the design assumes it.

### Candidate THEORY sentence

Ungar (1984) reports that a two-generation copying collector in Berkeley
Smalltalk, which scavenges new objects from a remembered set of old objects
pointing to them and tenures objects that survive enough scavenges into an
old space reclaimed only offline, cut reclamation time from 13 to 1.5
percent of CPU with pauses under a third of a second on the Smalltalk-80
benchmarks, because a scavenge's cost grows with the survivors and young
objects mostly die; it names premature tenuring as the policy's failure.

promote_when: a second reading of the paper confirms the figures quoted
(13 to 1.5 percent; median 150 ms and maximum 330 ms pauses; 9.1 kb tenured
of 3900 kb reclaimed) and the definition of the tenuring problem.

## Work 3: LIT-tmp1h6bs, Hayes

### Provenance

- Read: https://static.aminer.org/pdf/PDF/000/522/273/ephemerons_a_new_finalization_mechanism.pdf
  (address and kind above), PDF with text layer, 8 pages (pp. 176-183),
  extracted with pdftotext. Read in full: all prose, the footnotes, the
  legal notice, the pseudo-code appendix (p. 183). Not seen: figures 1-5
  (captions and the prose describing them only). Some footnote text on
  p. 180 is garbled in the extraction; nothing quoted from it.
- Metadata check: Barry Hayes, PlaceWare (address Mountain View, CA);
  OOPSLA '97, October 1997, Atlanta, Georgia ("OOPSLA '97 10/97 GA, USA",
  p. 176), pp. 176-183. Two DOIs circulate: 10.1145/263698.263733 (the
  LIT's) and 10.1145/263700.263733 (OpenAlex's PDF link; the SIGPLAN
  Notices printing). The p. 176 notice: "Permission to make digital/hard
  copy of part or all this work for personal or classroom use is granted
  without fee".
- Authorship to record: the paper says (p. 176) "The author of this paper
  is just that, and is not the inventor of ephemerons. George Bosworth
  invented ephemerons and designed the algorithms presented in this paper."
  First implemented for VisualSmalltalk by Roger Thayer; by Hayes for
  VisualWorks (Acknowledgments).

### Summary

Finalization is the collector telling an application that an object is
"almost collectable", so that the application can, for instance, close the
file a proxy object stands for. The usual definition, by two-phase tracing
through weak pointers, calls an object almost collectable when it is
reachable from the roots only through weak pointers. Hayes shows two cases
where this gives the wrong answer: a finalizable proxy kept alive by its own
executor (the data needed to finalize it), and a property table whose value
refers to its own key, which keeps the key alive though no query can reach
it. Ephemerons are key-value pairs traced in three phases: the value is
traced only once the key is shown reachable by some other route; ephemerons
whose keys are never so reached hold "unreachable properties" and are
reported to the application.

### Contribution

A definition of conditional liveness: a value is kept because, and only
while, its key is reachable by a route that does not pass through the
association itself. The fixed-point iteration that computes it. The
principle that the collector's job is to supply global topology that the
application uses to decide.

### Key results (proceedings pages)

- Definition (p. 176, abstract): "Finalization occurs when a garbage
  collector informs an application that an object is "almost collectable."
  It is used to help an application maintain its invariants."
- The collector as source of topology (p. 176): "In one view, the garbage
  collector's purpose is to supply information of a global nature
  concerning how objects are connected to one another."
- Weak references' purpose (p. 176): they "allow a collector to free
  certain objects, even when there are some bookkeeping pointers to them, as
  will occur with object caching or property associations."
- Two-phase tracing (p. 178): "The objects that are not reached in the first
  phase, but are reached in the second are "almost collectable." These are
  just those objects that can be reached from the roots, but would be
  unreachable if all the weak pointers were replaced by tombstones."
- The property-table criterion (p. 179): "We would like a key/value pair to
  be collected when no series of "get value" operations starting with an
  object reachable without the tables could reach the key."
- Its precondition (p. 179, footnote 1): "This presupposes what it means to
  be "useful." In particular, we assume that there is no way to ask the
  table for the keys. So, for example, there is no "which keys have this
  value" operator."
- The failure of weak pairs (p. 179): "the presence of an object in a value
  slot makes the object uncollectable"; making values weak fails the other
  way: "If some object only exists as a value in a property table, the table
  must keep that entry, since the key that maps to that value may not have
  been collected". "the problem is inherent in two-phase tracing and the
  definition of "almost collectable" that it imposes."
- Unreachable property (p. 180): "if a property's key is only reachable
  through unreachable properties, it is an unreachable property."
- Three phases (p. 180): "The first phase traces up to ephemerons, but traces
  none of their fields. The second phase repeatedly traces ephemerons that
  can be classed as not maintaining unreachable properties. ... The third
  phase traces all remaining reachable objects (or tombstones the pointers
  to them)." The second phase iterates: tracing a value "may make it clear
  that some ephemeron in the queue maintains a reachable property", so the
  queue is re-inspected "until the queue contains only ephemerons that have
  keys that have not yet been reached."
- Guarding (p. 180): "The proxy in the key field guards the executor in the
  value field. The collector will not trace the executor unless the proxy is
  reachable anyway."
- Cost (p. 180): "adds running time O(nd) where n is the number of
  ephemerons and d is the length of the longest chain of ephemerons. In
  practice, d is small"; footnote 2 gives a strictly linear variant with a
  delay queue per unvisited key.
- Not prompt, not complete (p. 177, footnote 1): in generational and
  conservative collectors "not all unreachable and "almost collectable"
  objects will be detected by each collection"; "Finalization is not
  prompt".
- Ordering is unsolved (p. 178, footnote 1): when finalizable objects that
  point to one another are all almost collectable, "there is no general
  agreement as to which, if any, should be informed. The difficulty is that
  one may need another at finalization time, and if an inappropriate order
  is chosen, it may find that the needed object has already been
  finalized."

### Assumptions

A tracing collector (reference counting "not with great ease", p. 176); a
complete root set; the application cannot enumerate the table's keys; the
notification is exact enough to identify the slot. No measurements; the
mechanism had shipped in Digitalk and ParcPlace-Digitalk products.

### Concepts

Finalization; "almost collectable"; container-based against object-based
finalization; proxy and executor; resurrecting and non-resurrecting
collectors; tombstone; weak pointer, weak pair; property table; reachable
and unreachable property; ephemeron (key, value); three-phase tracing;
guardians (cited, Dybvig et al. 1993).

### Verdict on the LIT's registered summary

"ephemerons, key-value references whose value is kept alive only while its
key is reachable by other routes": correct. Add: the mechanism is
Bosworth's, the paper Hayes's; the purpose is finalization, notifying the
application rather than freeing silently; and the definition holds only for
tables whose keys cannot be enumerated.

### Bearing on the entries read against

- QUESTION-552: bears on item 4 ("How to govern availability"). Hayes's
  division of labour is a precedent for CLAIM-1412's "review candidate, not
  disposal": the collector computes and reports almost-collectable objects,
  and the application, which knows its invariants, acts.
- CLAIM-1389: supports and extends, and also bounds. Supports: CLAIM-1389's
  source passage ("not every reference must keep its target alive") is the
  weak pair; the ephemeron is a relation whose retention requirement on its
  value is conditional on its key, computed by repeated tracing to a fixed
  point, as CLAIM-1389 proposes for its join. Extends (my analysis, not
  Hayes's statement): an ephemeron's requirement depends on two sources, the
  ephemeron and its key, and is their conjunction; CLAIM-1389 asks each
  edge's requirement to be monotone in its one source. A conjunction of two
  is still monotone, so a least fixed point still exists, and Hayes's phase
  2 is the iteration that reaches it. So the join scheme can take
  conditional (keyed) relations without losing its least solution. Bounds:
  the ephemeron's criterion "presupposes" that the table's keys cannot be
  asked for (p. 179, fn. 1). A record's relations are always enumerable (a
  search of the tree returns every entry that cites another), so the
  record has no relation that is unreachable by query in Hayes's sense; a
  weak or conditional relation in a record can only be a policy declared on
  retention, not a fact about what can be reached. This agrees with the
  Wilson reading's point (NOTE-tmp4uqhb) that a collector's guarantee rests
  on "no legal sequence of program actions" reaching garbage.
- CLAIM-1448: bounds, by contrast (my analysis). The ephemeron is the one
  conditional reference read here, and its condition is conjunctive (key
  AND ephemeron live), inside the monotone fragment where a least solution
  exists. Collectors never meet alternative support: a live object keeps
  all its referents live, which is the over-retaining "keep both" CLAIM-1448
  names as the conservative option. The garbage-collection literature read
  here offers no precedent for a disjunctive retention requirement; that
  supports CLAIM-1448's claim that it needs requirements on sets of entries
  (de Kleer's labels, THEORY-1778), not a richer edge.
- CLAIM-1412: supports and qualifies. Supports: the bookkeeping-pointer
  problem is CLAIM-1412's point that being referred to is not being live:
  an object kept by its own property's value is referenced but serves no
  query. Qualifies: Hayes's criterion is relative to an operation ("no
  series of "get value" operations starting with an object reachable
  without the tables"), so liveness is relative to roots and to the
  operations the application can perform, a refinement CLAIM-1412's
  "relations followed from them" leaves implicit. The unsolved ordering of
  finalization among mutually referring objects parallels condensing or
  retiring a cluster of entries that cite each other: whichever goes first
  may need another already gone.
- CLAIM-1368: none.
- LEAD-294: none directly.
- CLAIM-1361: none (generational collection mentioned only as a context in
  which finalization is not prompt).
- NOTE-tmp4rk7n: parallels: clox's string table is the weak container
  Hayes starts from, cleared between mark and sweep; Hayes's tombstoning of
  weak slots is the same clean-up.

### Toward a theory of productive forgetting

- Criterion for what may go: an association may go when its key can no
  longer be reached by any route that does not pass through associations;
  more generally, bookkeeping references (caches, indexes, property tables)
  should not count as uses.
- Cost counted: O(nd) extra tracing, linear in practice.
- Guarantee: an association is reported exactly when no application query
  could reach it (given non-enumerable tables); nothing a query can reach
  is reported.
- Failure guarded against: retention by self-reference through bookkeeping
  (the record's analogue: an entry kept "in use" only by indexes, views or
  its own dated notes), and finalization that cannot run because the data
  it needs was freed first.

### Limitations

No measurements. The definition depends on non-enumerable tables, stated
only in a footnote. Ordering of finalization among cycles is left open.
Reference counting is set aside. Two DOIs for one paper.

### Candidate THEORY sentence

Hayes (1997), describing Bosworth's design, defines an ephemeron as a
key-value association whose value is traced only after its key has been
reached by some route not through ephemerons, so that a three-phase trace
iterated to a fixed point reports to the application every association whose
key no query starting outside the tables can reach, which weak pairs cannot
do when a value refers back to its key; the definition assumes that the
table's keys cannot be enumerated.

promote_when: a second reading confirms the three-phase definition, the
property-table criterion (p. 179) and its footnoted precondition that keys
cannot be asked for.

## Recheck (grep of record/, case-insensitive, after reading)

Terms searched: ephemeron, weak reference, weak pointer, finaliz, tenur,
remembered set, write barrier, entry table, nursery, premature promotion,
almost collectable, generational hypothesis, die young, Lieberman, Ungar,
Bosworth, Hayes, property table, tombstone, reachab.

Held entries the first search (the {AGAINST} list) missed:

- CLAIM-1395 (Proposed), "Cooling must leave dependencies visible": its
  mechanism, an index of cross-tier references kept by a check on each new
  relation, is LH's entry table and Ungar's remembered set. LH supports it
  (creation makes only backward pointers, so the index stays small) and
  qualifies it (the index counts, so cross-tier cycles survive until an
  occasional whole review); Ungar supports it by measurement (0.1% of CPU,
  320 remembered objects). Not on the reader's list; the filer should add it.
- ARG-tmpnjs8j (Proposed), "Generational collectors' remembered sets, by
  analogy, show that a record can keep dependencies on cold entries visible
  by a cross-tier index instead of a rescan": an UNFILLED TEMPLATE on the
  default branch (rests_on and concludes are CLAIM-000, line
  will-organization, body placeholders). Ungar and LH would be its
  `grounds`. Flag for the lead: it needs filling or retiring.
- TERM-186 (Proposed, "availability"): its "Grace periods, pins and
  tombstones" (A29 §12) has a source parallel in Hayes's tombstoning of weak
  slots, and LH §10's "storage hierarchies which make older data
  progressively harder to access, but never impossible" is a source
  statement of tiers. Parallel.
- SYNTHESIS-017 (Proposed) states CLAIM-1361 as "empirical and untested";
  LH confirms the source held its premise the same way.
- Sibling readings already on the default branch, not to be duplicated:
  NOTE-tmp4uqhb / THEORY-tmp0lsym (Wilson 1992; cites 80-98 percent of new
  objects dying young, from other studies) and NOTE-tmpc8jq2 / THEORY-tmpdwqgx
  (Bacon, Cheng and Rajan 2004; remembered sets are counting). Both agree
  with the qualifications above; THEORY-tmpdwqgx states in general the
  point LH make about entry tables and cycles.
- No held entry for entry tables, premature promotion (tenuring problem),
  "almost collectable", or Bosworth. "Not held" verdicts above stand.
  ("weak reference" in NOTE-242 is an unrelated usage.)

## Neighbours and other works read

None needed: all three works were reached. No other work was read or
quoted. Hayes's bibliography is used only to place the LH memo
(TM-184, 1980; AI Memo 569, 1981; CACM 1983); the memo itself is a version
of LIT-tmpdo3sd (see Work 1, Provenance) and the filer decides whether it
needs its own LIT (ADR-114).

## Across the shard: what the three works say about productive forgetting

1. In all three, the policy (age, survival count, conditional reference)
   decides only how cheaply and when the unreachable is found; what may go
   is fixed by reachability, and the policy "will have no effect upon the
   semantics of the program" (LH p. 19). The record's borrowings (CLAIM-1361,
   CLAIM-1389, CLAIM-1365's tiers) borrow the policy, while the record has
   no counterpart of reachability that settles what can never be used:
   every entry can be found by search (Hayes's enumerable-table caveat;
   Wilson's "no legal sequence"). So in a record the policy becomes the
   retention decision itself, which is where CLAIM-1368's self-confirmation
   enters. Candidate claim for the lead (offered, not filed).
2. Productive forgetting in these sources is cheap in proportion to what is
   kept, not to what is dropped ("Copying survivors is much cheaper than
   scanning corpses"). A record's review of young entries reads them all.
3. Each source names its own failure: lingering old garbage (LH), premature
   tenuring (Ungar), retention through bookkeeping and unordered
   finalization (Hayes). Two have record analogues worth measuring under
   LEAD-294: entries promoted and soon retired; entries kept "in use" only by
   views, indexes or their own notes.

## For the retro

- Went right: DSpace's REST interface (ADR-101) gave the MIT memo when ACM
  was behind Cloudflare; a course copy and a scholarly third-party copy
  were found by one web search each. Committing after each step kept the
  file recoverable.
- Went wrong / cost: the MIT memo is a scan with no text layer; reading it
  needed tesseract, installed in the session (apt). A brief could say that
  DSpace memos from the AI Lab are often image-only and OCR is needed.
- Wrong theory found out: I first took the record's {AGAINST} list as
  complete; the recheck found CLAIM-1395, the claim these works bear on
  most directly, and an unfilled ARG template (ARG-tmpnjs8j) on the
  default branch. A lead's brief for this strand could list CLAIM-1395.
- The version read for LIT-tmpdo3sd (1981 memo) differs from the LIT's
  CACM 1983 citation; the brief's "check dspace.mit.edu" pointed there, so
  the filer has a version question to settle (ADR-114).
- AMiner as a host: the filer should confirm it counts as a scholarly
  third-party site under ADR-074; I treated it so.

## Filing (file-reading v2, into /home/user/nucleation on claude/lead-forgetting-theory)

Nothing committed in the shared tree; the lead commits the files below.

FILES CREATED
record/literature.d/LIT-tmp5cmir.md
record/notes.d/NOTE-tmp388wa.md
record/notes.d/NOTE-tmph2o1v.md
record/notes.d/NOTE-tmpech7c.md
record/theory.d/THEORY-tmp89gzb.md
record/theory.d/THEORY-tmp2muzl.md
record/theory.d/THEORY-tmpex58u.md
record/arguments.d/ARG-tmptwqrc.md
record/arguments.d/ARG-tmpr4cl2.md
record/arguments.d/ARG-tmpvs75s.md

FILES EDITED
record/literature.d/LIT-tmpdo3sd.md
record/literature.d/LIT-tmpoxvxq.md
record/literature.d/LIT-tmp1h6bs.md
record/questions.d/QUESTION-552.md
record/claims.d/CLAIM-1361.md
record/claims.d/CLAIM-1389.md
record/claims.d/CLAIM-1448.md
record/claims.d/CLAIM-1412.md
record/claims.d/CLAIM-1368.md
record/claims.d/CLAIM-1395.md
record/leads.d/LEAD-294.md
record/terms.d/TERM-186.md
record/notes.d/NOTE-tmp4rk7n.md

What was filed:
- LIT-tmp5cmir: MIT A.I. Memo 569A (October 1981), Active, url
  https://hdl.handle.net/1721.1/6335, registered as a stand-in (ADR-114);
  NOTE-tmp388wa (Read), THEORY-tmp89gzb (Proposed, interpretive).
- LIT-tmpdo3sd: Unfetched (ADR-053), status_note with the dl.acm.org
  address, the Cloudflare challenge and the date; history v2; "Standing in
  the record" names LIT-tmp5cmir and how far it stands in.
- LIT-tmpoxvxq: Active; `published` corrected to 1984-04-01 from the
  copy's ACM line "0-89791-131-8/84/0400/0157"; NOTE-tmph2o1v (Read),
  THEORY-tmp2muzl (Proposed, empirical).
- LIT-tmp1h6bs: Active; DOI kept as 10.1145/263698.263733 (Crossref's
  record for the OOPSLA '97 proceedings, whose ISBN 0-89791-908-4 the
  copy's ACM line carries), 10.1145/263700.263733 (SIGPLAN Notices 32(10))
  named in the history; Bosworth attribution quoted; AMiner recorded as a
  scholarly third-party site (ADR-074) per the lead's ruling;
  NOTE-tmpech7c (Read), THEORY-tmpex58u (Proposed, interpretive).
- ARGs: ARG-tmptwqrc (Rejected, analogy, concludes CLAIM-1361: the
  collectors' saving does not transfer); ARG-tmpr4cl2 (Proposed, analogy,
  concludes CLAIM-1412: tracing frees cross-tier clusters only in a whole
  review); ARG-tmpvs75s (Proposed, analogy, concludes CLAIM-1389: keyed,
  conditional requirements keep a least fixed point; bounded by
  enumerability).
- Dated notes "Note of 2026-12-13" on the ten shared entries listed. The
  main finding (policy changes only cost and timing; reachability decides;
  in a record the policy becomes the decision) is in each NOTE's "Bearing
  on the record" and the note on QUESTION-552, not a CLAIM. No note on
  LEAD-tmp7hpp8.
- Relations: each THEORY `bears_on` QUESTION-552. No `corroborates` or
  `bounds`: the bearings on claims are analogies (notes and ARGs only).
- Directives added: a new inactive-ok line on QUESTION-552 (ARG-tmpy5jte)
  and on CLAIM-1395 (ARG-tmpnjs8j), each below the existing ones; no other
  text of others touched. After the lead's merge of CI's repair, each
  shared file was checked: my note present once, no line deleted against
  HEAD.

Quotes the filing leans on (titles, THEORYs, ARGs, status changes):
- LH memo §5, p. 12: entry tables "are analogous to reference counts";
  "would inherit the same inability to deal with circular structures";
  "condemning a region implies condemning all regions younger than the
  condemned region"; §10, p. 19: "this decision will have no effect upon
  the semantics of the program, it will only affect the efficiency of
  garbage collection"; §8, p. 17: "the plausible assumption that the
  proportion of garbage is higher in younger generations"; §9, p. 18:
  "must await actual implementation and measurement"; §4, pp. 9-10:
  "The idea is to allow objects to point backward any number of
  generations, but keep track of forward pointers", "only newer
  generations must be scavenged", "We expect these pointers to be
  relatively rare".
- Ungar §8.1: "Its time cost is proportional to the number of live new
  objects and thus is small"; tenuring definition; §8.4 tenuring problem;
  §9: "Copying survivors is much cheaper than scanning corpses"; §11 the
  two principles; §8: "from 13% to 1.5%"; Table 6 figures.
- Hayes p. 176 (Bosworth attribution); p. 179 criterion and footnote "we
  assume that there is no way to ask the table for the keys"; p. 180 three
  phases, "The proxy in the key field guards the executor in the value
  field", "O(nd)".
- LIT-tmpdo3sd Unfetched: dl.acm.org PDF, HTTP 403, Cloudflare "Just a
  moment...", 2026-12-13.

promote_when met: none. (THEORY-tmp89gzb's asks for the CACM text, not
read.)

Bearings left out, with why:
- SYNTHESIS-017: its line on CLAIM-1361 ("empirical and untested") is
  confirmed by LH, but the bearing runs through CLAIM-1361's note; a
  synthesis is revised in a synthesis review (ADR-078), not by a reading's
  note.
- CLAIM-1365, CLAIM-1403, CLAIM-1427, CLAIM-1440, LEAD-289, LEAD-315,
  THEORY-380 (in {SHARED}): the readings say nothing specific about them.
- ARG-tmpnjs8j: left as the lead asked; LH and Ungar bear on it through the
  note on CLAIM-1395.
- CLAIM-1448's bearing is an analogy: note only, no edge, no ARG.

Correction to the reader's report above: it said LH "supports" CLAIM-1395
(index small). Wrong direction: LH's entry tables hold the rare
older-to-younger pointers; a hot new entry citing a cold old one is the
common, backward direction. The filing (NOTE-tmp388wa, note on CLAIM-1395)
states it as bearing against the claim's cost argument, with ARG-tmpnjs8j.

Works quoted that could not be identified: none. Hayes's bibliography
entry for LH (TM-184, 1980) is a mention, not registered.

### For the retro (filing)

- Went right: reading the existing ARGs before filing (ARG-tmpnjs8j,
  ARG-tmpu0zl4, ARG-tmpxrbrr) placed the new ARGs beside them, not on top,
  and caught my own report's error on CLAIM-1395.
- Went wrong: textwrap in a scripted LIT edit split two URLs across lines
  in folded YAML; caught on inspection and fixed. A script that wraps
  prose should not break long words.
- Wrong theory: that the collectors' remembered set supports a cheap
  cross-tier index; found out by reading ARG-tmpnjs8j's direction argument
  against LH's own text.
