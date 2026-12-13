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
The registered metadata is right: David F. Bacon, Perry Cheng, V.T. Rajan, IBM T.J.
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
  read here as 2^n); cycle collection is finding S with "(S ∩ R = ∅)" and no edges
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
  (faculty page). A different and longer text (its contents list adds §7.1 Weak Pointers
  and §7.2 Finalization); not the registered work, not
  quoted. The Tufts copy of the same draft returned no bytes (2026-12-13).

### Metadata check
The registered title, author and LNCS 637 are right; OpenAlex gives 2005 (the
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

---

## 3. LIT-tmpq9pph: Dijkstra, Lamport, Martin, Scholten and Steffens, "On-the-Fly Garbage Collection: An Exercise in Cooperation"

### Provenance
- Read: https://lamport.azurewebsites.net/pubs/garbage.pdf (co-author
  Lamport's own site). PDF, 10 pp.: a scan of CACM 21(11), pp. 966-975,
  with OCR text, read in full including the Glossary; the first page carries
  the end of the preceding article and the last pages ACM's calendar, both
  skipped. OCR errors (e.g. "t'megrained", "Cl.la") corrected against
  context in quotes below; nothing turned on them.
- Located and opened, not read for content: https://www.cs.utexas.edu/~EWD/ewd06xx/EWD630.PDF
  (EWD archive), the CACM text, image only, prefaced "© 1978 Association
  for Computing Machinery. Reprinted by permission." (a rights-holder
  statement, ADR-102). Earlier drafts EWD 496A/B, 520, 595 not read.
- dl.acm.org: Cloudflare challenge, 2026-12-13.

### Metadata check
The registered metadata is right: CACM 21(11), November 1978, pp. 966-975; "Received July
1977; revised February 1978". Affiliations: Dijkstra, Burroughs; Lamport, SRI
International; Martin, Scholten, Steffens, Philips Research Laboratories.
OpenAlex spells "Carel S. Schölten"; the paper has "C.S. Scholten".
`published: 1978-11-01` stands. Add pages 966-975.

### Summary
A collector runs on a second processor concurrently with the program (the
"mutator") that rewires a graph with a fixed set of roots. After two
simplifications (a NIL root; the free list made reachable from a special
root, leaving the mutator one operation, "redirect an outgoing edge of a
reachable node towards an already reachable one"), the collector repeatedly
marks (white, gray, black) and appends white nodes to the free list. A
first coarse-grained solution keeps P1, "no edge points from a black node to
a white one", with the mutator shading each new target. A finer-grained
version of it was wrong (bug found by Stenning and Woodger). The final
solution weakens the invariant to P2 (each white reachable node has a
"propagation path" from a gray node) and P3 (only the last edge the mutator
placed may go black-to-white); the mutator shades the target of its
previous redirection before the next. The paper is as much about method,
proving invariants for fine-grained concurrency, as about collection; "no
practical significance is claimed".

### Contribution
The tricolor invariant and the correctness criteria for collecting while the
graph changes: a safety criterion, an eventual-completeness criterion with a
one-cycle bound on floating garbage, and the proof that some mutator
cooperation is unavoidable.

### Key results (section, page, quote)
- **Correctness criteria** (§3, p. 969): "CC1: Every garbage node is
  eventually appended to the free list. More precisely, every garbage node
  present at the beginning of an appending phase will have been appended by
  the end of the next appending phase. CC2: Appending a garbage node to the
  free list is the collector's only modification of (the shape of) the data
  structure."
- **Promptness was a requirement** (§1, p. 968): "we have rejected solutions
  in which garbage created during a marking phase was guaranteed not to be
  appended during the next appending phase." Note 1 (p. 970) rejects
  shading the old target for this reason.
- **Garbage stays garbage** (§4 proof, p. 971): the mutator cannot make "a
  (white) garbage node into nongarbage ... because M1 only redirects edges
  towards already reachable nodes and, hence, leaves garbage garbage."
- **Cooperation is unavoidable** (§4, p. 970): "A counterexample taught us
  that the goal 'no extra overhead for the mutator' is unattainable" (node C
  kept reachable alternately via A and B, which "may never" be seen
  reachable by a collector that "observes nodes one at a time"). "We
  therefore expect that the mutator may have to mark in some way the target
  nodes of edges it redirects."
- **The invariant** (§4, p. 970): "P1: 'no edge points from a black node to a
  white one.'" Termination by monotonicity: "during the marking phase no
  node will become lighter."
- **The bug** (§4, p. 972): a finer-grained split of shading and redirection
  let a reachable node be "erroneously appended to the free list"; hence
  "total absence of an edge from a black node to a white one was a stronger
  relation than we could maintain", and gray is kept as "an unfulfilled
  marking obligation".
- **Weakened invariant** (§5, p. 972): "P2: 'for each white reachable node,
  there exists a propagation path leading to it.'" "P3: 'only the last edge
  placed by the mutator may lead from a black node to a white one.'"
- **Free list as reachable** (§3, p. 968): viewing free nodes "as part of the
  data structure" by a special root "is again no mere coding trick".
- **Ghost variables** (§6, Note 6, p. 973): the set of C-edges is defined
  "for our benefit", "not explicitly updated".
- **In Retrospect** (p. 974): "It was only too easy to design what
  looked—sometimes even for weeks and to many people—like a perfectly valid
  solution, until the effort to prove it to be correct revealed a
  (sometimes deep) bug." "to believe that such solutions can be found
  without a very careful justification is optimism on the verge of
  foolishness."

### Assumptions
A fixed number of nodes, each with at most two out-edges; a fixed root set;
the mutator never makes garbage reachable again (it redirects only toward
reachable nodes, once the free list is a root's); atomic reads and writes of
single variables; one mutator and one collector. Informal proof, which the
authors "do not regard as an adequate substitute for a formal correctness
proof".

### Concepts
mutator; collector; on-the-fly collection; grain of action (coarser,
finer); atomic operation; shading; white, gray, black; tricolor invariant
(P1); propagation path (P2); correctness criteria CC1, CC2; floating
garbage (not so named; the "D-nodes"); ghost variable (C-edges).

### Verdict on the LIT's registered summary
Accurate in outline. Correct "kept correct by the tricolor invariant": the
final solution keeps not P1 (no black-to-white edge), which the authors
found they could not maintain at fine grain, but the weaker P2 and P3 (a
propagation path to each white reachable node; at most the last placed edge
black-to-white). Add the correctness criteria and the unavoidable mutator
overhead.

### Bearing on the entries
- **CLAIM-1412: supports, by the premise it lacks.** The proof rests on the
  mutator leaving "garbage garbage": nothing unreachable is ever made
  reachable again. In a record a filer can cite any entry in the tree,
  reached or not; the record's mutator can reach garbage. No on-the-fly
  collector tolerates that, so a record's unreached entries are not
  garbage in the collector's sense, which is CLAIM-1412's "candidate for
  review and not for disposal" on a second ground.
- **CLAIM-1395: parallel.** The mutator's duty to shade the target of each
  new edge is the write barrier CLAIM-1395 proposes ("a new relation is
  added"). The paper proves some such duty is unavoidable when collection
  overlaps mutation (the A, B, C counterexample).
- **CLAIM-1389: none.** Monotone coloring to a fixed point is a parallel in
  form only.
- **CLAIM-1448, CLAIM-1427: none.**
- **QUESTION-552: bounds** pruning while filing continues (the lead's
  question for this work). If the record reviews while filing goes on, then
  (a) each filing that cites an entry must mark it, or a review in progress
  can miss it (the counterexample); (b) the review's safety must be argued
  as an invariant, not by inspection, since plausible designs failed for
  weeks; (c) an entry that becomes unreached during a pass can at best be
  caught by the next pass (CC1's one-cycle bound). It gives the form an
  answer should take: a safety criterion (CC2: the pass removes only what
  qualifies) and a completeness criterion with a bound (CC1).
- **LEAD-289: background.** The prototype runs on a fixed tree and changes
  nothing; the concurrency problem does not arise.
- **LEAD-315: supports "collect against a commit", and bounds it.**
  Collecting against a commit is the coarse-grained solution: the whole
  trace is one atomic step with respect to filings. "Revalidate before
  merge" is the mutator cooperation the paper proves necessary once the
  plan is applied to a tree that has moved on; the paper's bug is what
  happens when that revalidation is split from the change it guards.

### Toward a theory of productive forgetting
- **Criterion:** unreachable at the end of a marking that the mutator could
  not hide anything from.
- **Cost counted:** the mutator's added work per change (shading), the
  synchronization between the two, and the delay of garbage by at most one
  cycle; the paper minimizes exclusion and synchronization above all.
- **Guarantee:** CC2 (only garbage is removed) always; CC1 (all garbage is
  removed within two appending phases).
- **Failure guarded against:** a live node appended to the free list because
  the mutator moved its only reference behind the collector's scan.

### Limitations
Informal proof; a toy graph (two out-edges, fixed node count); a single
mutator; no costs measured; the authors doubt the approach's generality
("Whether our stepwise approach is more generally applicable, is at the
moment of writing still an open question") and suggest "constructions that
give rise to such tricky problems are not to be recommended". Its premise
that garbage cannot be revived is the very one a record breaks.

### Candidate THEORY
Sentence: "A collector can mark and reclaim concurrently with a program that
rewires the graph, removing only garbage and every piece of garbage within
two collection cycles, provided the program never makes garbage reachable
again and shades the target of each edge it redirects; some such
cooperation by the program is unavoidable, and maintaining a weaker
invariant than 'no black-to-white edge' (a gray-rooted path to each white
reachable node) suffices."
promote_when: "A mechanized or published formal proof of the final
algorithm (for instance one of the later verifications of the Dijkstra et
al. collector), or a second source confirming the correctness criteria,
the necessity of mutator cooperation and the P2/P3 invariant as stated."

---

## Recheck (after reading; grep -ri over record/, 2026-12-13)

Searched: tricolor, write barrier, remembered set, floating garbage,
snapshot-at, incremental update, mutator, reference count, trial deletion,
cycle collect, least/greatest fixed point, on-the-fly, deferred reference,
anti-root, train algorithm, macro-node, space-time trade, zero count table,
Bacon, Wilson.

- Held and on point: CLAIM-1395 and curation 2026/11/26/073100 (remembered
  set, write barrier); NOTE-tmp4rk7n (tricolor, from Crafting Interpreters);
  CLAIM-1412 (reference counting).
- Missed by the first search, related: **THEORY-380** ("Datalog provenance is
  formal power series"), which holds the least fixed point of a finite
  polynomial system; Bacon's eq. 1 is a fix-point equation of the same
  kind, and CLAIM-1389's join is too. A parallel the filer may want to note
  on CLAIM-1389, not evidence. **CLAIM-1361** (generations; in the lead,
  not this shard's list): Wilson §4 is its source (see above).
- Not held, and the readings surfaced them: floating garbage; snapshot-at-
  beginning vs incremental update; least vs greatest fix-point as the
  choice between tracing and counting; boundary counting under partition
  (Bacon §6.1) and cross-partition cycles; the mutator duty (Dijkstra).
  None was found under another name.
- Hits on "mutator", "incremental update", "Bacon", "train algorithm" and
  "greatest fixed point" elsewhere are other senses (mutation in other
  domains, the tuned lens, Francis Bacon, other works, common knowledge in
  THEORY-1732); not related.
- No "not held" verdict above is overturned.

## Neighbours
None needed: all three works were read in lawful copies. No other work was
read or quoted (Wilson's long draft was opened only to confirm its contents
list; nothing from it is quoted or relied on).

## For the shard: what the three together say for the lead
1. **Tracing vs counting is a choice of fix-point, and the difference is
   cycles** (Bacon). CLAIM-1412's point about obsolete self-citing clusters
   is right at its source; its "not how often entries are cited" contrasts
   tracing with popularity, which GC does not use.
2. **The GC guarantee rests on garbage staying unreachable** (Wilson §1.2;
   Dijkstra's "leaves garbage garbage"). A record's filers can revive any
   entry, so reachability gives review candidates, not disposals (CLAIM-1412,
   LEAD-289), on a ground the collectors themselves state.
3. **Partitioned collection counts at the boundary and leaks cross-boundary
   cycles** (Bacon §6.1, §6.4). Bears on TERM-186's tiers, CLAIM-1395 and
   LEAD-315's regional passes.
4. **Remembered sets record the rare direction** (Wilson §4.2; Bacon
   §4.3.1). CLAIM-1395's index records the common direction; the barrier
   carries over, the cheapness does not.
5. **Reviewing while filing needs a barrier on filing and an invariant**
   (Dijkstra); against a commit it is snapshot-at-beginning (Wilson §3.4).
6. **A theory's skeleton**: criterion (outside the least fix-point from
   declared roots), cost (per-pass κ, frequency φ, per-change µ, metadata σ;
   carrying cost as locality), guarantee (safety always, completeness within
   a bounded delay), failure (premature removal through an unseen root or a
   hidden rewiring; leaks through cycles and partitions).

## For the retro
- Going right: the course and co-author copies were found in one search per
  work, and the ACM DL challenge was hit once per work and not retried.
  Checking the Wilson copy's footnote distinguished the IWMM paper from the
  better-known long draft, which most mirrors carry and which OpenAlex does
  not separate; a reader taking the first "bigsurv" PDF would have read the
  wrong text.
- Worth a note for briefs: OCR scans (Lamport's copy) carry the preceding
  and following articles' pages; the reader must trim them.
- The reading most likely to change a claim is not one the lead aimed at
  that claim: Bacon's §6.1 (subset collection is counting) bears on
  CLAIM-1395 and LEAD-315 more than on CLAIM-1412, its assigned target.

---

## Filing (file-reading v2, 2026-12-13, in /home/user/nucleation on claude/lead-forgetting-theory; nothing committed there)

FILES CREATED
record/notes.d/NOTE-tmpc8jq2.md
record/notes.d/NOTE-tmp4uqhb.md
record/notes.d/NOTE-tmpha6tx.md
record/theory.d/THEORY-tmpdwqgx.md
record/theory.d/THEORY-tmp0lsym.md
record/theory.d/THEORY-tmp9m3cy.md
record/arguments.d/ARG-tmpu0zl4.md
record/arguments.d/ARG-tmpy5jte.md
record/arguments.d/ARG-tmpnjs8j.md

FILES EDITED
record/literature.d/LIT-tmp94ci9.md
record/literature.d/LIT-tmpel7o9.md
record/literature.d/LIT-tmpq9pph.md
record/claims.d/CLAIM-1412.md
record/claims.d/CLAIM-1389.md
record/claims.d/CLAIM-1448.md
record/claims.d/CLAIM-1395.md
record/claims.d/CLAIM-1361.md
record/claims.d/CLAIM-1403.md
record/claims.d/CLAIM-1440.md
record/terms.d/TERM-186.md
record/questions.d/QUESTION-552.md
record/leads.d/LEAD-289.md
record/leads.d/LEAD-315.md
record/theory.d/THEORY-380.md

(The created files show as modified in git status, not untracked: the
lead's work-in-progress commit 9f737bbf3f picked up the stubs `luria new`
made. Their content is mine.)

### What was filed
- **LIT-tmp94ci9 (Bacon et al.)**: Deferred to Active, v2; pages 50-68
  added; summary rewritten; body gives the citation and standing.
  NOTE-tmpc8jq2 (Read); THEORY-tmpdwqgx (Proposed, demonstrated).
- **LIT-tmpel7o9 (Wilson)**: Active, v2; history says the text read is the
  author's manuscript of the IWMM paper (LLNCS footnote quoted), not the
  ACM Computing Surveys draft (CHANGES 2); OpenAlex's 2005 explained,
  `published:` kept. NOTE-tmp4uqhb (Read; §2.5 and §§3.2-3.3 skimmed, said
  in its history); THEORY-tmp0lsym (Proposed, interpretive).
- **LIT-tmpq9pph (Dijkstra et al.)**: Active, v2; pages 966-975; summary
  corrected to say the final solution keeps P2/P3, not the strict tricolor
  P1 (CHANGES 1). NOTE-tmpha6tx (Read); THEORY-tmp9m3cy (Proposed,
  demonstrated on the authors' informal proof).
- **ARGs** (CHANGES 4):
  - ARG-tmpu0zl4, Proposed, analogy, THEORY-tmpdwqgx → CLAIM-1412: carries
    the cycle half (counting keeps self-citing clusters), not the contrast
    with citation frequency.
  - ARG-tmpy5jte, Proposed, contrast, THEORY-tmp0lsym + THEORY-tmp9m3cy →
    CLAIM-1412: the collectors' premise that garbage stays unreachable
    fails in a record, so reachability gives review candidates only.
  - ARG-tmpnjs8j, Rejected, analogy, THEORY-tmpdwqgx + THEORY-tmp0lsym →
    CLAIM-1395: remembered sets do not show a cheap cross-tier index
    (direction and purpose differ); the claim's own standing is untouched.
- **Dated notes** (appended, one heading per work): CLAIM-1412 (all three),
  CLAIM-1389 (Bacon), CLAIM-1448 (Bacon), CLAIM-1395 (all three),
  CLAIM-1361 (Wilson; CHANGES 3), TERM-186 (Bacon), CLAIM-1403 (Bacon,
  Wilson), CLAIM-1440 (Wilson), QUESTION-552 (all three), LEAD-289 (all
  three), LEAD-315 (all three), THEORY-380 (Bacon). None on LEAD-tmp7hpp8
  (CHANGES 5).
- Relations: each THEORY `bears_on: QUESTION-552`. No `corroborates` or
  `bounds`: every bearing on a claim is by analogy, carried by an ARG or a
  note (step 8: "An analogy gets a note and no edge").
- Directive added to THEORY-380 (`inactive-ok-file: CLAIM-1389`), the only
  edit above another filer's text there: one line under the frontmatter,
  needed because its new note cites a Proposed claim. Directives on the
  LITs for the Proposed codes their bodies cite.
- Titles and H1s checked for the 12 entries created or rewritten with
  `luria.lint.check_title`: all pass.

### Quotes the filing leans on (titles, THEORYs, ARGs, status changes)
- Bacon et al. §3.4: "while tracing computes the least fix-point ...
  reference counting computes the greatest fix-point. The set difference
  between these two solutions comprises the cyclic garbage."
- Bacon et al. §3.1: "Formally, in the absence of cycles, reference counting
  computes the graph complement of tracing."
- Bacon et al. §3.2: "Clearly, we wish to collect the garbage identified by
  the least fix-point."
- Bacon et al. §4: "the only fundamental differences between various
  collectors are in the division of storage, and in the assignment of
  responsibility for maintenance of reference counts in the different
  divisions to either tracing or reference counting."
- Bacon et al. §4.3.1: "The remembered set is in fact a set representation
  of non-zero reference counts"; "Since we do not keep track of pointers
  from the nursery into the mature space, the mature space can not be
  collected independently."
- Bacon et al. §6.1: "any algorithm that collects some subset of objects
  independently is fundamentally making use of reference counting."
- Bacon et al. §6.4: "cyclic garbage can permanently span multiple
  macro-nodes".
- Wilson §1.2, p. 3: "Any object that is not reachable from the root set is
  garbage, i.e., useless, because there is no legal sequence of program
  actions that would allow the program to reach that object."
- Wilson §2.7, p. 16: "All garbage collection strategies involve similar
  space-time tradeoffs—garbage collections are postponed so that garbage
  detection work is done less often, and that means that space is not
  reclaimed as quickly."
- Wilson §4.2, p. 29: "all references from old to new memory must be
  located at scavenge time"; "there are typically many more pointers from
  new to old than from old to new. This is a consequence of the way
  references are typically created—by creating a new object that refers to
  other objects which already exist."
- Wilson §3.1, p. 18; §3, p. 17: the tricolor invariant and floating garbage
  "guaranteed to be collected at the next cycle".
- Wilson manuscript footnote (p. 1): "This paper will appear in the
  proceedings of the 1992 International Workshop on Memory Management (St.
  Malo, France, September 1992) in the Springer-Verlag Lecture Notes in
  Computer Science series."
- Dijkstra et al. §3, p. 969: CC1 and CC2 (as quoted in the NOTE).
- Dijkstra et al. §4, p. 970: "A counterexample taught us that the goal 'no
  extra overhead for the mutator' is unattainable."
- Dijkstra et al. §4, p. 971: "M1 only redirects edges towards already
  reachable nodes and, hence, leaves garbage garbage."
- Dijkstra et al. §4, p. 972: "total absence of an edge from a black node to
  a white one was a stronger relation than we could maintain"; §5, p. 972:
  P2 and P3 as quoted.
- Dijkstra et al. p. 974: "do not regard as an adequate substitute for a
  formal correctness proof" (in the THEORY as "do not regard [it] as ...").

### promote_when met
None. No reading here meets a THEORY's promote_when; the three new THEORYs
each ask for a second source.

### Bearings left out, and why
- CLAIM-1427: none of the three bears on it (no condensation or correction
  in any of them).
- CLAIM-1389 from Wilson and Dijkstra; CLAIM-1448 from Wilson and Dijkstra:
  no bearing (Wilson's version omits weak pointers; Dijkstra's fixed-point
  colouring is a parallel in form only), said in the NOTEs.
- QUESTION-105, CLAIM-1365, CLAIM-1594, CLAIM-1368 (in SHARED): too loose to
  say anything from these readings.
- No ARG for CLAIM-1389: the claim's own text already asks for monotonicity
  in the source and iteration from the bottom, so Bacon sharpens it rather
  than narrowing its support; a dated note carries it. No ARG for LEAD-315
  (an ARG concludes only a CLAIM or TERM): dated note instead.
- No counter CLAIM was needed: each ARG concludes a held claim.

### Works quoted that I could not identify
None. No second-hand work is quoted or relied on (the works the three
papers cite, such as the train algorithm or Yuasa's collector, are
mentions); no new LIT registered.
