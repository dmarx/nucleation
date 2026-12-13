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
  solutions"; cycle collection is finding S with "(S ∩ R = ∅)" and no edges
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
