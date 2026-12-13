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
