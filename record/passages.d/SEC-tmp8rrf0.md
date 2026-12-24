---
status: Active
title: Known routes and traps
date: '2026-12-24'
---

# SEC-tmp8rrf0: Known routes and traps

Gathered from past runs: the "Susan Hurley Themes" batches of 2026-12-08,
*Crafting Interpreters* and the forgetting lead of 2026-12-13, and the
persistence readings of 2026-12-14.

**Routes.**

- Try the repositories' machine interfaces first ([ADR-101](../decisions.d/ADR-101.md)):
  - Europe PMC REST,
    `https://www.ebi.ac.uk/europepmc/webservices/rest/<PMCID>/fullTextXML`
    (check `isOpenAccess`);
  - NCBI efetch;
  - the Figshare API, for university repositories;
  - DSpace 7 REST, when an item page is a script-only shell:
    `server/api/pid/find?id=hdl:<handle>`, then the item's bundles, then
    the bitstream's `content` (Calhoun for Kildall 1973, MIT for A.I. Memo
    569A).
- Look early for the author's or a co-author's own copy: their site,
  often linked from their ORCID record, or a faculty page. A thesis in
  the author's university repository often carries a draft of the work.
- Course reading folders hold many classic papers: one web search for the
  title with "pdf" and a course word usually finds one.
- A whole book is often hosted by a course: search for a phrase from the
  book, not only its title.
- A lab site built on WordPress may hold files its pages do not link:
  `/wp-json/wp/v2/media?search=<author or year>`.
- An author's lab host may expose an open directory listing of its
  papers: read the listing before guessing file names, and check each
  download's title page, since near-names are other papers (OntoClean,
  loa.istc.cnr.it/old/Papers/, 2026-12-14).
- Cambridge Core serves open-access chapters of a CUP book as PDFs, one
  per chapter, when DOAB and OAPEN do not (Bramsen 2023).
- An author's site may offer one chapter of a closed book as a sample, a
  draft whose pages are its own (Godfrey-Smith 2009, chapter 4).
- A paper's open HTML on its publisher's site can be read when the PDF
  route is challenged; locate quotes by section (Pellis et al. 2018 on
  Ovid).
- When a closed work cannot be reached, find open works that quote it
  with page numbers (OpenAlex `cites:` with `is_oa:true`), and file what
  they quote as second-hand, with their pages (Gould via Mascini 2006;
  Luhmann via Pellis et al. and Gonnet). The Semantic Scholar API's
  `abstract` field gives a publisher's abstract verbatim.
- A journal's own static site may serve a text when its aggregators
  (SciELO, Redalyc) and its OJS host challenge (Cinta de Moebio).

**Traps.**

- A mirror or second address of a challenged service is the same host:
  PhilArchive and PhilPapers, Edinburgh's research portal and its Pure
  host.
- Expect challenges at dl.acm.org, cell.com and sciencedirect.com,
  link.springer.com, tandfonline, Wiley, SAGE, PhilPapers and
  PhilArchive, ResearchGate, academia.edu, CORE, PMC's web pages, UK Pure
  and EPrints repositories, and Ergo's host. CiteSeerX's PDF links
  redirect to web.archive.org, which this session cannot reach.
- CORE's API answers a search and then gives no text ("Not available for
  public API users"); DOAB shows a bot check, and the DOAB and OAPEN REST
  APIs refuse this session or rate-limit it (429). Unpaywall needs an
  email address: do without it ([ADR-008](../decisions.d/ADR-008.md)).
- A university course copy can be blocked off-site (403, "Off-site access
  blocked", TU Eindhoven): the copy is located, so the work is Unfetched.
- An author's site behind mod_security may answer curl with 406. Do not
  change headers to get past it. Another fetcher that is served the same
  files without a challenge is not a workaround (the owner's ruling,
  2026-12-14, on Godfrey-Smith's site): read from it, and record both
  responses.
- A second-hand quotation can state the view its author rejects: say in
  the filing which direction the author's sentence runs, or do not rely
  on it (Operti et al. quoting Gould 1999, p. 358).
- A course copy behind a login wall, whose content cannot be seen, is
  not a located copy until the owner rules on it (Gould 1999 on a USP
  Moodle).
- A "captcha" string in a page's HTML may be a form setting, not a
  challenge; a challenge is a refused or interstitial response.
- Check that the copy is the registered text and not another version: a
  survey's long draft circulates more widely than the paper (Wilson
  1992), and a memo or preprint differs from the journal text. A footnote,
  venue line or page range usually tells them apart.
- Scans: an image-only PDF needs OCR (tesseract; rotate first, run pages
  in parallel with `xargs -P` and `OMP_THREAD_LIMIT=1`). A scan of journal
  pages carries the neighbouring articles: trim them. Underlining and
  marginalia defeat OCR at the passages that matter most: read those
  pages as images.
- pdftotext drops modal operators and other symbols silently (□, ◇, ~):
  read formulas, constraints and marks from page images (Guarino and
  Welty, EKAW 2000 and DKE 2001).
- A converted text (HTML or PDF to text) can drop or cut what follows a
  markup character: check the conversion before reading from it, for
  instance that code-block markers balance, or prefer the author's own
  sources where they exist.
