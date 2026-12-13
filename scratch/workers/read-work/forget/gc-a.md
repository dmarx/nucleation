# Findings: forget gc-a (LEAD-tmp7hpp8), reader shard of three GC works

Reader: Claude (delegated worker), 2026-12-13. Brief: lead's reader brief
(read-and-file skill, ADR-068). Status: all three works read in full from lawful copies (2026-12-13).
Quotes from Wilson restore the ligatures (fi, ff, ffi) that text extraction
dropped; otherwise verbatim.

## Copies located (2026-12-13)

### LIT-tmp94ci9, Bacon, Cheng and Rajan 2004
- https://dl.acm.org/doi/pdf/10.1145/1028976.1028982 : publisher; Cloudflare
  challenge ("Just a moment...", HTTP 403), 2026-12-13. Stopped there.
- https://web.eecs.umich.edu/~weimerw/2012-4610/reading/bacon-garbage.pdf :
  course reading-list page (ADR-074), published version (10 pp., IBM
  author block). Fetched, PDF.
- https://web.eecs.umich.edu/~weimerw/2014-4610/reading/bacon-garbage.pdf :
  same course, second offering; not fetched (duplicate).

### LIT-tmpel7o9, Wilson 1992
- https://users.dcc.uchile.cl/~etanter/CC5116/gcsurvey.pdf : course page
  (ADR-074); the author's manuscript of the IWMM 1992 paper itself (LLNCS
  style, footnote "This paper will appear in the proceedings of the 1992
  International Workshop on Memory Management (St. Malo, France, September
  1992) in the Springer-Verlag Lecture Notes in Computer Science series").
  Fetched, PDF.
- https://people.cs.umass.edu/~emery/memory/papers/wils92c/paper.pdf :
  faculty page; the long draft "[Submitted to ACM Computing Surveys]",
  67 pp. Fetched; a different, longer text, not the registered work.
- https://www.cs.tufts.edu/~nr/cs257/archive/paul-wilson/bigsurv.pdf :
  course archive, long draft; fetch returned nothing (HTTP 000, no
  bytes), 2026-12-13. Not retried.
- link.springer.com (doi:10.1007/BFb0017182): publisher, not tried
  (expected challenge per the brief's traps; a lawful copy was in hand).

### LIT-tmpq9pph, Dijkstra et al. 1978
- https://dl.acm.org/doi/pdf/10.1145/359642.359655 : publisher; Cloudflare
  challenge (HTTP 403), 2026-12-13. Stopped there.
- https://lamport.azurewebsites.net/pubs/garbage.pdf : co-author's own
  site (Lamport); a scan of the CACM 21(11) pages with OCR text. Fetched.
- https://www.cs.utexas.edu/~EWD/ewd06xx/EWD630.PDF : EWD archive, EWD 630,
  the CACM text "Reprinted by permission" of ACM (ADR-102 statement:
  "© 1978 Association for Computing Machinery. Reprinted by permission.").
  Fetched; image scan, not OCR'd; used only to confirm the notice.
- EWD 496A/496B, 520, 595 transcriptions at cs.utexas.edu: earlier drafts;
  not read.

The entries read first, against which each work is placed: QUESTION-552,
CLAIM-1412, CLAIM-1389, CLAIM-1448, CLAIM-1395, CLAIM-1427 (Active), LEAD-289,
LEAD-315, and NOTE-tmp4rk7n (Crafting Interpreters, ch. 26). Also opened for
context: LEAD-tmp7hpp8, CLAIM-1361, TERM-186, CLAIM-1403, CLAIM-664.

---

## 1. LIT-tmp94ci9: Bacon, Cheng and Rajan, "A Unified Theory of Garbage Collection"

### Provenance
- Read: https://web.eecs.umich.edu/~weimerw/2012-4610/reading/bacon-garbage.pdf
  (course reading list, Weimer, U. Michigan; ADR-074). PDF, 19 pp., the
  published OOPSLA '04 pages 50-68 with the ACM notice "OOPSLA'04, Oct.
  24-28, 2004, Vancouver, British Columbia, Canada. Copyright 2004 ACM
  1-58113-831-8/04/0010". Read in full: §§1-9. The cost formulae of §7
  read for structure, not checked term by term; references skipped.
- Not read: dl.acm.org (Cloudflare challenge, 2026-12-13); the 2014 copy on
  the same course site (duplicate).

### Metadata check
Crossref's record is right: David F. Bacon, Perry Cheng, V.T. Rajan, IBM T.J.
Watson Research Center; OOPSLA 2004 (SIGPLAN Notices 39(10)), pp. 50-68.
`published: 2004-10-01` stands (conference 24-28 Oct). Add pages 50-68.

### Summary
Tracing and reference counting (RC) are one fix-point computation run from
opposite ends. Tracing starts from the roots with counts at zero and
increments to the true count of live objects; RC starts from "anti-roots"
(objects whose counts were decremented) with counts over-estimated and
decrements toward the true count, finding dead objects. Tracing computes the
least fix-point, RC the greatest, and they differ by exactly the cyclic
garbage. Every practical collector is a hybrid: it partitions memory and
chooses tracing or counting for each partition and each kind of edge between
partitions; a write barrier and a remembered set are counting. A uniform cost
model (collection cost κ, frequency φ, mutation overhead µ, space σ; total
τ = φκ + µ) compares the hybrids.

### Contribution
A single equation for "what may go", with tracing and counting as two
solution strategies; a classification of collectors by partition and per-
partition traversal; the result that independent collection of any subset
is reference counting at that subset's boundary, and hence that cycles
crossing partitions defeat partition-local collection.

### Key results (section, quote)
- **Fix-point** (§3.2, eq. 1): ρ(x) = [x : x ∈ R] ⊎ [(w, x) : (w, x) ∈ E ∧
  ρ(w) > 0]; reclaim VF = [v ∈ V : ρ(v) = 0]. "In general, there may be many
  such fix-points ... Clearly, we wish to collect the garbage identified by
  the least fix-point."
- **Duality** (§3.1): "Formally, in the absence of cycles, reference
  counting computes the graph complement of tracing." (§3.4): "By changing
  two characters in the heart of the algorithm, we have changed from tracing
  to reference counting!"
- **Least against greatest** (§3.4): "while tracing computes the least
  fix-point ... reference counting computes the greatest fix-point. The set
  difference between these two solutions comprises the cyclic garbage."
- **Many fix-points** (§5.2): with n non-trivial strongly connected
  components in the cyclic garbage "there will be between n + 1 and 2^n
  solutions" (the extracted text reads "2n"; the superscript is lost, and
  2^n is the only reading consistent with "between n + 1"); cycle collection is finding S with "(S ∩ R = ∅)" and no edges
  into S from outside (eq. 3): "S is a set which contains no roots and only
  internal references."
- **All real collectors are hybrids** (§4): "the only fundamental
  differences between various collectors are in the division of storage,
  and in the assignment of responsibility for maintenance of reference
  counts in the different divisions to either tracing or reference
  counting."
- **Barriers are counting** (§4.2): "the presence of a write barrier is an
  indication of some sort of reference count-like behavior"; (§4.3.1) "The
  remembered set is in fact a set representation of non-zero reference
  counts".
- **One direction only** (§4.3.1): "Since we do not keep track of pointers
  from the nursery into the mature space, the mature space can not be
  collected independently."
- **Subsets need counting** (§6.1): "any algorithm that collects some subset
  of objects independently is fundamentally making use of reference
  counting." Cross-partition cycles: the older-first collector (§6.4) is
  "incomplete" because "cyclic garbage can permanently span multiple
  macro-nodes"; the train algorithm (§6.3.2) is complete because it moves
  each externally referenced object into the referring train until a whole
  train is dead.
- **Domain changes the right design** (§4.2, §6.6): partial tracing
  (counting the roots, tracing the heap) is bad in a language runtime, but
  "if the cost of writing a root pointer was already fairly high, and
  finding the roots by scanning was very expensive, then reference counting
  the roots might be the best solution"; "'obviously bad' garbage collection
  algorithms may work very well when garbage collection is applied to other
  domains". The log-structured filesystem cleans "old segments with low
  reference counts".
- **Conclusions** (§9): three design decisions, Partition, Traversal,
  Trade-offs; "the existence of cycles is what makes garbage collection
  inherently non-incremental: cycle collection is 'trace-like'."

### Assumptions
Fixed-size objects (fragmentation ignored); collection only when the free
list is empty; steady-state mutator (constant allocation rate and garbage
fraction) for §7, which the authors call "unrealistic"; uniprocessor, non-
concurrent collectors; liveness is reachability from a known root set.

### Concepts
fix-point formulation; least and greatest fix-point; anti-roots; matter and
anti-matter; deferred reference counting and zero count table; partial
tracing; macro-node and macro-node edge; remembered set as reference count;
trial deletion and "purple" candidates; sticky counts; train algorithm;
older-first; space-time trade-off.

### Verdict on the LIT's registered summary
Accurate. Add the fix-point form (least vs greatest, differing by cyclic
garbage), the partition result (independent collection of a subset is
counting at its boundary) and the cost model. Pages 50-68.

### Bearing on the entries
- **CLAIM-1412: supports one half, qualifies the other.** Supports the
  cycle point at its source: counting keeps exactly the cyclic garbage alive
  (greatest against least fix-point, §3.4), so a cluster of obsolete entries
  citing one another is what counting keeps and tracing frees. Qualifies the
  contrast: GC reference counting is not "how often entries are cited". It
  asks only whether an entry has any reference from something itself
  counted live (ρ(w) > 0), and both strategies count root contributions; "in
  the absence of cycles" they give the same answer (§3.1). So "relative to
  roots, not to citation counts" is right for a popularity score, which is
  neither strategy; between GC's two strategies the difference is cycles,
  not roots. A citation-count ranking has no GC original.
- **CLAIM-1389: qualifies, and parallels.** The propagation to a fixed point
  is Bacon's eq. 1 with a lattice in place of a count. Bacon's equation
  counts an edge only when its source is itself counted (ρ(w) > 0), and the
  wanted solution is the least fix-point. If a use imposes its requirement
  whatever the user's own requirement, or iteration starts from
  conservative retention rather than from the bottom, the join computes a
  greater fix-point and keeps self-sustaining clusters, which is counting.
  The claim's text ("monotone in its source's", "iteration from the bottom
  reaches the least fixed point") already says the right thing; the reading
  sharpens it: the requirement an edge imposes must be zero when its source
  is required at nothing, and "unclassified relations defaulting to
  conservative retention" is safe only as an edge default, not as a
  starting point for the iteration.
- **CLAIM-1448: parallel, weak.** Bacon's cycle collection (eq. 3) needs a
  condition on a set S, not per node, as CLAIM-1448's alternative support
  needs a condition on a set of grounds. Different structure (no roots in S
  and no edges in, against at least one of two kept); no bearing on the
  derivation.
- **CLAIM-1395: supports the mechanism and qualifies its direction.**
  "The remembered set is in fact a set representation of non-zero reference
  counts" (§4.3.1): CLAIM-1395's cross-tier index is a reference count at a
  tier boundary, with the costs of counting (barrier on every change,
  §4.2). But GC records only old-to-young pointers, so only the young region
  can be collected alone (§4.3.1, quoted above). CLAIM-1395's example is
  the other direction, a new hot claim citing a cold one (see Wilson, below).
- **CLAIM-1427: none.**
- **QUESTION-552: background, and a frame for an answer.** Bacon's three
  decisions (partition; traversal per partition; trade-offs per partition)
  are the shape of "for each kind of entry, which tier it belongs in" plus
  how each tier is checked. The cost terms κ, φ, µ, σ map onto a review
  pass's cost, how often it runs, the cost added to each filing, and the
  bookkeeping the record keeps.
- **LEAD-289: supports.** Mark-and-review is the tracing half run as the
  least fix-point from declared roots; the strongly connected components
  outside the closure are Bacon's cyclic garbage, what counting would keep.
  Bacon's remark on partial tracing (count the roots when root scanning is
  expensive) bears on declaring roots as patterns and keeping them current.
- **LEAD-315: qualifies "regions" and "passes by scope".** A regional or
  minor pass collects a subset independently and so, by §6.1, counts
  references at the region boundary. A cluster of dead entries spanning two
  regions is then never found by regional passes, as with older-first
  (§6.4). The lead needs either a periodic whole-record trace (its "major"
  pass, now required, not optional) or a train-like rule that moves
  externally referenced entries into the referring region until a region is
  dead as a whole. Its SCC computation is the right diagnostic for this.

### Toward a theory of productive forgetting
- **Criterion:** an item may go when it is outside the least fix-point of
  "supported by a root, or by an item itself supported" (eq. 1). Which
  fix-point is chosen is a decision; the greatest keeps self-supporting
  clusters.
- **Cost counted:** per-pass cost κ (∝ roots, live items and edges, plus
  all items for a sweep), frequency φ (∝ allocation rate over free space),
  per-mutation overhead µ (barriers), metadata space σ.
- **Guarantee:** tracing reclaims all and only unreachable items when the
  roots are complete; counting reclaims all acyclic garbage promptly and
  never a reachable item.
- **Failure guarded against:** for tracing, delay and pause; for counting,
  leaked cycles; for partitioned schemes, cycles across partitions.

### Limitations
§7's steady-state assumptions; no concurrency; costs are linear forms with
unstated coefficients, so the model compares structure, not numbers; the
"theory" covers detection, not what liveness should mean, and assumes
liveness = reachability from complete roots, which is the premise CLAIM-1412
denies for a record.

### Candidate THEORY
Sentence: "Tracing and reference counting compute the same fix-point
equation over the object graph from opposite ends, tracing its least and
counting its greatest solution, which differ by exactly the cyclic garbage;
every practical collector partitions memory and assigns tracing or counting
to each partition and boundary, and any collector of a subset alone counts
references at that subset's boundary."
promote_when: "A check of the fix-point formulation (§3.2, eq. 1) and the
hybrid analysis (§§4, 6.1) against a second source on garbage-collection
theory, such as Jones, Hosking and Moss's handbook, finding no error in the
duality or the boundary claim."

---

## 2. LIT-tmpel7o9: Wilson, "Uniprocessor Garbage Collection Techniques" (IWMM 1992)

### Provenance
- Read: https://users.dcc.uchile.cl/~etanter/CC5116/gcsurvey.pdf (course
  CC5116, Tanter, U. Chile; ADR-074). PDF, 34 pp. The author's manuscript
  of the IWMM paper itself, LLNCS style, with the footnote "This paper will
  appear in the proceedings of the 1992 International Workshop on Memory
  Management (St. Malo, France, September 1992) in the Springer-Verlag
  Lecture Notes in Computer Science series." Read in full: §§1-5; §2.5
  (Baker's treadmill) and §§3.2-3.3 (Baker's read barrier, treadmill)
  skimmed; references skipped. Page numbers below are the manuscript's.
- Located, not used for the findings: the long draft "[Submitted to ACM
  Computing Surveys]", 67 pp., https://people.cs.umass.edu/~emery/memory/papers/wils92c/paper.pdf
  (faculty page). A different and longer text (it adds e.g. weak pointers
  and finalization, conservative collection); not the registered work, not
  quoted. The Tufts copy of the same draft returned no bytes (2026-12-13).

### Metadata check
Crossref is right on title, author and LNCS 637; OpenAlex gives 2005 (the
Springer ebook date), which is wrong for the work: the manuscript dates it
to the workshop of September 1992. `published: 1992-09-01` stands. Affiliation
University of Texas at Austin. Page range not verifiable from the manuscript.

### Summary
An introductory survey of uniprocessor collectors: reference counting,
mark-sweep, mark-compact, copying (Cheney semispaces), Baker's non-copying
treadmill; incremental tracing through the tricolor abstraction, read
barriers (Baker) and the two kinds of write barrier, snapshot-at-beginning
(Yuasa) and incremental update (Dijkstra et al.); generational collection and
the detection of intergenerational pointers. Its thesis is that constant
factors and locality, not asymptotic complexity, decide among collectors,
and that every collector trades space for time.

### Contribution
A shared vocabulary (garbage detection vs reclamation; conservatism; floating
garbage; tricolor marking; write and read barriers; generations,
advancement, remembered pointers) and a cost decomposition.

### Key results (section, page, quote)
- **Liveness is reachability, a conservative criterion** (§1.2, p. 2): "garbage
  collectors use a 'liveness' criterion that is somewhat more conservative
  than those used by other systems. In an optimizing compiler, a value may be
  considered dead at the point that it can never be used again ... A garbage
  collector typically uses a simpler, less dynamic criterion, defined in
  terms of a root set and reachability from these roots."
- **The guarantee and its premise** (§1.2, p. 3): "Any object that is not
  reachable from the root set is garbage, i.e., useless, because there is no
  legal sequence of program actions that would allow the program to reach
  that object. Garbage objects therefore can't affect the future course of
  the computation".
- **Liveness is global** (§1.1, p. 1): "Since liveness is a global property,
  this introduces nonlocal bookkeeping into routines that might otherwise
  be orthogonal".
- **Counting is conservative** (§2.1, p. 5): "reference counting really only
  determines a conservative approximation of true liveness. If an object is
  not pointed to by any variable or other object, it is clearly garbage, but
  the converse is often not true." And programmers "have modified their
  programming style to avoid the creation of cyclic garbage, or to break
  cycles before they become a nuisance."
- **Three cost components** (§2.6, p. 15): "(1) the initial work required at
  each collection, such as root set scanning, (2) the work done at per unit
  of allocation ... and (3) the work done during garbage detection (e.g.,
  tracing)."
- **Copying cost ∝ live data; postpone to save** (§2.4, p. 13): "The work done
  at each collection is proportional to the amount of live data at the time
  of garbage collection ... decreasing the frequency of garbage collections
  will decrease the total amount of garbage collection effort."
- **Space-time trade-off is universal** (§2.7, p. 16): "All garbage
  collection strategies involve similar space-time tradeoffs—garbage
  collections are postponed so that garbage detection work is done less
  often, and that means that space is not reclaimed as quickly."
- **The cost of not reclaiming is locality, not space alone** (§2.7, p. 16):
  "The problem is an indirect result of the use of garbage collection—by the
  time space is reclaimed and reused, it's likely to have been paged out".
- **Incremental collection and floating garbage** (§3, p. 17): "Some floating
  garbage may go unreclaimed because the collector has already categorized
  the object as live before the mutator frees it. This garbage is guaranteed
  to be collected at the next cycle".
- **Tricolor invariant** (§3.1, p. 18): the mutator must "preserve the
  invariant that no black object hold a pointer directly to a white object";
  to defeat the collector the mutator must both "1) write a pointer to a
  white object into a black object and 2) destroy the original pointer
  before the collector sees it." Snapshot-at-beginning blocks (2),
  incremental update blocks (1).
- **Snapshot vs incremental update** (§§3.4-3.5, pp. 22-23): snapshot fixes
  "the graph of reachable objects ... at the moment garbage collection
  starts"; it is "more conservative": "no objects can be freed during
  collection". Incremental update "attempts to retain the objects that are
  live at the end of garbage collection"; stores into scanned objects
  revert them to grey and are rescanned.
- **Generational hypothesis** (§4, pp. 24-25): "usually between 80 and 98
  percent of all newly-allocated objects die within a few million
  instructions"; "Of the ones that do survive to be copied once, however, a
  large fraction survive through many collections."
- **Which direction is remembered** (§4.2, p. 29): "all references from old to
  new memory must be located at scavenge time, and used as roots"; tracking
  new-to-old "is more costly, however, because there are typically many more
  pointers from new to old than from old to new. This is a consequence of
  the way references are typically created—by creating a new object that
  refers to other objects which already exist."
- **Remembered pointers are conservative** (§4.2, p. 29): "An object in old
  memory may already have died, but that fact is unknown until the next time
  old memory is scavenged. Thus some garbage objects may be preserved".
- **Open questions** (§4.2, p. 30): advancement policy, heap organization,
  traversal order, collection scheduling ("opportunistic" scheduling),
  intergenerational references.

### Assumptions
Uniprocessor; self-identifying objects; a complete, known root set (the
running program's variables); reachability as the liveness criterion;
heap allocation as the clock; parallel, distributed and conservative
collection set aside (§5).

### Concepts
garbage detection vs reclamation; root set; conservatism; floating garbage;
deferred reference counting; semispace, scavenging, forwarding pointer;
tricolor marking (white, grey, black); read barrier; write barrier;
snapshot-at-beginning; incremental update; allocate black vs allocate white;
generational collection, advancement, intergenerational pointer, card
marking; space-time trade-off; locality.

### Verdict on the LIT's registered summary
Accurate. Add mark-compact and the treadmill; tricolor marking and the two
write-barrier families; the space-time thesis; and that parallel,
distributed and conservative collection are out of scope (and weak
references are not treated in this version).

### Bearing on the entries
- **CLAIM-1412: supports.** Wilson states the premise of a collector's
  guarantee: garbage is what "no legal sequence of program actions" can
  reach. CLAIM-1412's developmental liveness ("A new root can emerge around
  something that had no path from any existing root") is the denial of that
  premise for a record: a filer can cite any entry in the tree. So the
  reading supports "review candidate, not disposal" with the reason a
  collector's own literature gives. Wilson also confirms counting is a
  conservative approximation of reachability (keeps more, never less) and
  sets reachability against the compiler's finer liveness (§1.2), which is
  the compiler strand's frame (LEAD-tmp7hpp8 strand 2).
- **CLAIM-1395: supports the mechanism, qualifies the direction.** Remembered
  pointers maintained by a write barrier are exactly A's mechanism (§4.2).
  But the collector remembers old-to-young pointers, the rare direction, so
  that young memory can be collected alone. CLAIM-1395's case, "a cold
  claim is cited as a premise in a new hot claim", is new-to-old, the
  direction Wilson says is numerous and usually not recorded. And
  CLAIM-1395's purpose is different: not to collect the hot tier alone, but
  to make a change to a cold entry's grounds raise review on its hot
  dependants. That is a dependency index in the common direction, not a
  remembered set; its cost is that of the common direction. The analogy
  holds for the barrier (check on every new relation), not for the
  economics A cites ("A small addition to the relation index").
- **CLAIM-1389: none** in this version (weak pointers are not treated).
- **CLAIM-1448, CLAIM-1427: none.**
- **QUESTION-552: background.** The space-time thesis gives the shape of
  "what to cool" economically: deferring review saves detection work and
  costs carrying cost, and the carrying cost that matters is locality
  (what crowds the working set), which is the owner's retrieval cost
  (CLAIM-1440). Copying's cost ∝ live data says review is cheapest where
  most of what is examined will go.
- **LEAD-289: supports.** Mark-and-review is a stop-the-world trace; Wilson's
  three cost components (root scanning, per-allocation, detection) are its
  cost terms.
- **LEAD-315: supports "collect against a commit", and names its policy.**
  Reviewing against a fixed commit while filing continues is snapshot-at-
  beginning: anything live at the commit is kept, and anything filed during
  the pass is kept (allocated black). It is safe and the most conservative
  option. "Revalidate its assumptions before that plan is merged" is
  incremental update: what was filed into already-reviewed territory is
  rechecked. Wilson's trade-off applies: snapshot is simpler, update frees
  more.
- **CLAIM-1361 (in the lead, not this shard's list): supports its source.**
  The 80-98 percent figure and "a large fraction survive through many
  collections" are the original of A's analogy, as empirical regularities
  of programs; they say nothing about records.

### Toward a theory of productive forgetting
- **Criterion:** unreachable from a complete root set, where unreachable
  means no legal future action can reach it.
- **Cost counted:** root scanning, per-allocation work, detection work;
  space held by unreclaimed garbage, and its locality cost; barrier cost on
  every write in incremental and generational schemes.
- **Guarantee:** safety (nothing reachable is reclaimed) always; completeness
  delayed (floating garbage reclaimed by the next cycle).
- **Failure guarded against:** dangling pointers (reclaiming too soon) and
  leaks (too late); pauses; the mutator hiding a live object from the
  collector.

### Limitations
A survey; its quantitative claims are cited, not shown (the 80-98 percent
figure is attributed to other studies). Liveness is assumed to be
reachability; nothing on when that premise fails. The cost argument is
qualitative.

### Candidate THEORY
Sentence: "A garbage collector reclaims what is unreachable from a complete
root set because no legal sequence of program actions can reach it; every
collection strategy trades space for detection work by postponing
collection, incremental collectors keep a tricolor invariant by a read or
write barrier at the cost of floating garbage, and generational collectors
remember only old-to-new pointers because new-to-old ones are the common
direction."
promote_when: "A second survey or handbook of garbage collection (Jones,
Hosking and Moss, for instance) confirms the survey's account of the
snapshot and incremental-update barriers and of which intergenerational
pointers generational collectors record, with no contrary finding."
