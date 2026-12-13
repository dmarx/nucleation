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
