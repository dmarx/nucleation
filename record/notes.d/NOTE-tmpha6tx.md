---
status: Read
paper: LIT-tmpq9pph
title: 'Dijkstra, Lamport, Martin, Scholten and Steffens — On-the-fly garbage collection: an exercise in cooperation'
version: 1
history:
- version: 1
  date: '2026-12-13'
  note: >-
    Read in full by a delegated reader for LEAD-tmp7hpp8, from co-author
    Lamport's own site (ADR-074): https://lamport.azurewebsites.net/pubs/garbage.pdf,
    a scan of CACM 21(11), pp. 966-975, with OCR text, including the
    Glossary of Names. The scan's first page carries the end of the
    preceding article and its last pages ACM's calendar; both were skipped.
    OCR errors were corrected from context in the quotations below; none
    changed a reading. EWD 630 in the EWD archive at
    https://www.cs.utexas.edu/~EWD/ewd06xx/EWD630.PDF holds the same CACM
    text as images, prefaced "© 1978 Association for Computing Machinery.
    Reprinted by permission." (a rights-holder statement, ADR-102); it was
    opened only to confirm that. The earlier drafts EWD 496A/B, 520 and 595
    were not read. The publisher's copy at dl.acm.org served a Cloudflare
    challenge on 2026-12-13 and was not retried.
date: '2026-12-13'
summary: >-
  A collector marks and reclaims on a second processor while the program
  rewires the graph; correctness is two criteria, only garbage is
  reclaimed and every garbage node within two appending phases, kept by
  a weakened tricolor invariant and a mutator that shades the target of
  each edge it redirects. Mutator cooperation is shown to be unavoidable,
  and a plausible finer-grained design was wrong. Read for [LEAD-tmp7hpp8](../leads.d/LEAD-tmp7hpp8.md),
  on pruning a record while filing continues.
---
<!-- inactive-ok-file: ARG-tmpy5jte CLAIM-1448 THEORY-tmp9m3cy — Proposed; readings and arguments of the forgetting lead (LEAD-tmp7hpp8), cited with their standing -->
<!-- inactive-ok-file: CLAIM-1412 CLAIM-1395 CLAIM-1389 — Proposed; the forgetting line's claims this reading bears on -->

# NOTE-tmpha6tx: Dijkstra, Lamport, Martin, Scholten and Steffens — On-the-fly garbage collection: an exercise in cooperation

## Contribution

A collector argued correct while running alongside the program
that changes the graph, and, as the authors stress, an exercise in proving
fine-grained concurrent programs: "no practical significance is claimed for
our solution". It gives the correctness criteria for collecting during
mutation, the tricolor marking and its invariant, and the result that the
program must cooperate ([THEORY-tmp9m3cy](../theory.d/THEORY-tmp9m3cy.md)).

## Key results

- **Two simplifications** (§3, p. 968). A NIL root, and the free list made
  reachable from a special root, which "is again no mere coding trick": the
  mutator is left one operation, "redirect an outgoing edge of a reachable
  node towards an already reachable one".
- **Correctness criteria** (§3, p. 969): "CC1: Every garbage node is
  eventually appended to the free list. More precisely, every garbage node
  present at the beginning of an appending phase will have been appended by
  the end of the next appending phase. CC2: Appending a garbage node to the
  free list is the collector's only modification of (the shape of) the data
  structure."
- **Promptness required** (§1, p. 968): "we have rejected solutions in which
  garbage created during a marking phase was guaranteed not to be appended
  during the next appending phase" (and Note 1, p. 970).
- **Cooperation is unavoidable** (§4, p. 970): "A counterexample taught us
  that the goal 'no extra overhead for the mutator' is unattainable." A node
  kept reachable alternately through A and through B may never be seen
  reachable by a collector that "observes nodes one at a time"; "We
  therefore expect that the mutator may have to mark in some way the target
  nodes of edges it redirects."
- **The invariant and termination** (§4, p. 970): "P1: 'no edge points from
  a black node to a white one.'" and "during the marking phase no node will
  become lighter."
- **Garbage stays garbage** (§4, p. 971): the mutator cannot make "a (white)
  garbage node into nongarbage ... because M1 only redirects edges towards
  already reachable nodes and, hence, leaves garbage garbage."
- **The bug** (§4, p. 972). Splitting the mutator's shade-and-redirect into
  two atomic steps let a reachable node be "erroneously appended to the
  free list" (found by Stenning and Woodger). Hence "total absence of an
  edge from a black node to a white one was a stronger relation than we
  could maintain", and gray is kept "as representing an unfulfilled marking
  obligation".
- **The weaker invariant** (§5, p. 972): "P2: 'for each white reachable
  node, there exists a propagation path leading to it.'" and "P3: 'only the
  last edge placed by the mutator may lead from a black node to a white
  one.'" The mutator shades the target of its previous redirection before
  the next (M2).
- **In Retrospect** (p. 974): "It was only too easy to design what
  looked—sometimes even for weeks and to many people—like a perfectly valid
  solution, until the effort to prove it to be correct revealed a
  (sometimes deep) bug." "to believe that such solutions can be found
  without a very careful justification is optimism on the verge of
  foolishness."

## Assumptions

A fixed number of nodes with at most two out-edges each; a fixed root set;
a mutator that never makes garbage reachable again; atomic reads and writes
of single variables; one mutator and one collector. The proof is informal,
which the authors "do not regard as an adequate substitute for a formal
correctness proof".

## Concepts

Mutator; collector; on-the-fly collection; grain of action; atomic
operation; shading; white, gray and black; the invariants P1, P2 and P3;
propagation path; the correctness criteria CC1 and CC2; ghost variable
(the C-edges, defined "for our benefit"). What later literature calls
floating garbage appears here as the D-nodes, black garbage at the start of
an appending phase.

## Bearing on the record

- **[CLAIM-1412](../claims.d/CLAIM-1412.md): supports, by contrast.** The proof needs the mutator to
  leave "garbage garbage". A record's filers can cite any entry in the
  tree, reached or not; the record's mutator can revive garbage, which no
  on-the-fly collector tolerates. So the entries no root reaches are not
  garbage in the collector's sense ([ARG-tmpy5jte](../arguments.d/ARG-tmpy5jte.md)).
- **[CLAIM-1395](../claims.d/CLAIM-1395.md): a parallel.** The mutator's duty to shade the target of
  each new edge is the write barrier the claim proposes on adding a
  relation; the paper proves some such duty unavoidable when collection
  overlaps mutation.
- **[QUESTION-552](../questions.d/QUESTION-552.md): bounds pruning while filing continues.** If review runs
  while filing goes on, each filing that cites an entry must mark it or a
  review in progress can miss it; the review's safety must be argued as an
  invariant, since plausible designs failed for weeks; and an entry that
  becomes unreached during a pass can be caught at best by the next. The
  paper also gives the form an answer should take: a safety criterion
  (CC2) and a completeness criterion with a bound (CC1).
- **[LEAD-315](../leads.d/LEAD-315.md): supports "collect against a commit", and bounds it.** A
  review of a fixed commit is the coarse-grained solution, the whole trace
  one atomic step with respect to filings. "Revalidate ... before that plan
  is merged" is the cooperation the paper proves necessary once a plan
  meets a tree that has moved on; its bug is what follows when that check
  is split from the change it guards.
- **[LEAD-289](../leads.d/LEAD-289.md): background.** The prototype runs on a fixed tree and changes
  nothing, so the problem does not arise.
- **[CLAIM-1389](../claims.d/CLAIM-1389.md): none**; monotone colouring to a fixed point is a parallel
  in form only. **[CLAIM-1448](../claims.d/CLAIM-1448.md), [CLAIM-1427](../claims.d/CLAIM-1427.md): none.**

## Limitations

An informal proof on a toy graph, with one mutator and no costs measured.
The authors doubt the approach's reach ("Whether our stepwise approach is
more generally applicable, is at the moment of writing still an open
question") and suggest "constructions that give rise to such tricky
problems are not to be recommended". Its premise that garbage is never
revived is the one a record breaks.
