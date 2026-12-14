# Reader bw: Bramsen and Wæver 2025; Bramsen 2023, chapters 1 and 5

Run: persistence (LEAD-tmp5wc3y). Brief: read-work v1. Date of all fetches: 2026-12-14.
No email address was sent to any service (ADR-008): Unpaywall was queried
without one and refused (422, "Email address required"); it was not retried.

Status: in progress.

## LIT-tmpfig5q: Bramsen and Wæver 2025, "Conflictualization"

### Copies located (2026-12-14)

| Address | Kind | Outcome |
|---|---|---|
| https://journals.sagepub.com/history/a6818b56-960e-4ca2-aa7e-001a9f1d91a8/00108367251382794.29324823.pdf | publisher's PDF, CC BY 4.0 (Crossref licence from 2025-11-27) | Cloudflare challenge, HTTP 403 "Just a moment..."; stopped |
| https://journals.sagepub.com/doi/full-xml/10.1177/00108367251382794 and .../doi/pdf/... (Crossref text-mining links) | publisher, same host | not tried: same challenged host |
| https://researchprofiles.ku.dk/da/publications/0de9140b-fce6-4671-ae60-87b20bca9a6a | University of Copenhagen repository (Pure), published version, CC BY per OpenAlex | Cloudflare challenge, HTTP 403; stopped |
| https://lup.lub.lu.se/search/publication/37ebab44-cbde-4014-891d-887b3a550cb8 | Lund University Publications record | fetched; record and abstract only, no file attached |
| https://portal.research.lu.se/en/publications/conflictualization-theorizing-how-relations-societies-and-issues-c | Lund research portal (Pure) | Cloudflare challenge, HTTP 403; stopped |
| CORE API v3, work 313663956 (https://api.core.ac.uk/v3/search/works/?q=doi:...) | aggregator's documented API (ADR-101) | answered; `fullText`: "Not available for public API users."; no downloadUrl. Output records then returned empty bodies (rate limit 10 per window shown in headers); stopped |
| Semantic Scholar API | scholarly third party | openAccessPdf points to the same SAGE URL; no copy of its own |

Status for the filer: **Unfetched** (ADR-053): two lawful copies were
located at exact addresses (SAGE publisher PDF, KU repository) and both
were stopped by Cloudflare challenges.

## LIT-tmppg24p: Bramsen 2023, The Micro-Sociology of Peace and Conflict

### Copies located (2026-12-14)

| Address | Kind | Outcome |
|---|---|---|
| https://directory.doabooks.org/handle/20.500.12854/142980 | DOAB record | bot check ("Making sure you're not a bot!", HTTP 403); stopped. DOAB REST API: "You address is not allowed to access this API." |
| https://library.oapen.org/rest/search | OAPEN REST API | same refusal: "You address is not allowed to access this API." |
| https://www.cambridge.org/core/books/microsociology-of-peace-and-conflict/9208EBE6FAE669844F7F4F91C9072232 | publisher, whole book open access, CC BY-NC 4.0 (copyright page) | fetched; chapter PDFs linked |
| .../content/view/55E3B59DEDCA567062F3B59F7DD0AA00/9781009282697c1_18-52.pdf/the-theory-of-micro-sociology.pdf | publisher PDF, chapter 1, pp. 18-52 | **read** |
| .../content/view/CC2CD86FAADB6249C6C3F845456E01AF/9781009282697c5_132-158.pdf/microsociology_of_conflict_transformation.pdf | publisher PDF, chapter 5, pp. 132-158 | **read** |

(Cambridge paths are under https://www.cambridge.org/core/services/aop-cambridge-core.)
