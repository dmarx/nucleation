---
status: Active
status_note: 'Read in full 2026-12-13 ([NOTE-tmpha6tx](../notes.d/NOTE-tmpha6tx.md)), from co-author Lamport''s own copy of the CACM pages 966-975; the ACM Digital Library served a bot check.'
title: 'On-the-fly garbage collection: an exercise in cooperation'
version: 2
history:
- version: 1
  date: '2026-12-13'
  note: >-
    Filed, not read, at the owner's go-ahead ("make it so") on the
    assistant's proposed reading list for QUESTION-552. Metadata from Crossref (doi:10.1145/359642.359655); `published:` is its earliest date, to the month or year where Crossref gives no day.
- version: 2
  date: '2026-12-13'
  note: >-
    Read in full the same day by a delegated reader for LEAD-tmp7hpp8
    (NOTE-tmpha6tx, THEORY-tmp9m3cy); status Deferred to Active. Copy:
    https://lamport.azurewebsites.net/pubs/garbage.pdf, co-author Lamport's
    own site, a scan of the CACM pages. The registered metadata is right:
    CACM 21(11), November 1978, pp. 966-975 (received July 1977, revised
    February 1978); C.S. Scholten, not "Schölten" as OpenAlex has it. The
    registered summary said the collector is kept correct by the tricolor
    invariant; the final solution keeps the weaker invariants P2 and P3,
    the authors having found the strict one (no edge from black to white)
    more than they could maintain at fine grain. Corrected here.
tags:
- software-engineering
date: '2026-12-13'
published: '1978-11-01'
doi: '10.1145/359642.359655'
first_author: 'Dijkstra'
keywords:
- 'garbage collection'
- 'concurrency'
- 'tricolor invariant'
implementations: []
summary: >-
  Dijkstra, Lamport, Martin, Scholten and Steffens (CACM 21(11) 1978, pp.
  966-975): a collector that marks and reclaims on a second processor while
  the program rewires the graph, proved informally to reclaim only garbage
  and every garbage node within two appending phases. The mutator must
  shade the target of each edge it redirects, a cooperation the authors
  show unavoidable. The final solution keeps not the strict tricolor
  invariant (no edge from a black node to a white one), which they could
  not maintain at fine grain, but the weaker P2 and P3 (a path of
  white-targeted edges from a gray node to each white reachable node; at
  most the last placed edge black to white). Read in [NOTE-tmpha6tx](../notes.d/NOTE-tmpha6tx.md) for
  [LEAD-tmp7hpp8](../leads.d/LEAD-tmp7hpp8.md).
---
<!-- inactive-ok-file: ARG-tmpy5jte THEORY-tmp9m3cy — Proposed; readings and arguments of the forgetting lead (LEAD-tmp7hpp8), cited with their standing -->

# LIT-tmpq9pph: On-the-fly garbage collection: an exercise in cooperation

Dijkstra, E. W., Lamport, L., Martin, A. J., Scholten, C. S., and
Steffens, E. F. M. (1978). On-the-fly garbage collection: an exercise in
cooperation. *Communications of the ACM* 21(11), 966-975.

Read in full: [NOTE-tmpha6tx](../notes.d/NOTE-tmpha6tx.md). The record's account of it: [THEORY-tmp9m3cy](../theory.d/THEORY-tmp9m3cy.md).

## Standing in the record

Registered and read for [LEAD-tmp7hpp8](../leads.d/LEAD-tmp7hpp8.md), on [QUESTION-552](../questions.d/QUESTION-552.md), for pruning a
record while filing continues. It gives the correctness criteria for
collecting during mutation and proves the mutator's cooperation
unavoidable; its proof needs a mutator that never revives garbage, which a
record's filers are not ([ARG-tmpy5jte](../arguments.d/ARG-tmpy5jte.md)).
