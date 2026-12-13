# Findings: forget gc-a (LEAD-tmp7hpp8), reader shard of three GC works

Reader: Claude (delegated worker), 2026-12-13. Brief: lead's reader brief
(read-and-file skill, ADR-068). Status: copies located; reading in progress.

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
