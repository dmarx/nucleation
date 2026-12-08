# Reader's notes: lewis-martin-2022 (LIT-tmp6s0go)

Lewis-Martin, J. (2022). What kinds of groups are group agents? Synthese 200, 283. doi:10.1007/s11229-022-03766-z (CC BY 4.0).

## Copies (all attempts 2026-12-08)

1. https://link.springer.com/content/pdf/10.1007/s11229-022-03766-z.pdf, publisher's open-access PDF (CC BY). Returned an HTML "Client Challenge" page (bot check, JavaScript required). Stopped; host not retried. Crossref's text-mining links (same PDF and https://link.springer.com/article/10.1007/s11229-022-03766-z/fulltext.html) are on the same host and were not tried.
2. https://ro.uow.edu.au/test2021/5558, Wollongong Research Online record (OpenAlex: submittedVersion, no PDF url). HTTP 202 with `x-amzn-waf-action: challenge` (AWS WAF). Stopped.
3. https://pdfs.semanticscholar.org/7f9e/5f520284b20c66c536a01afa501f584dc954.pdf (Semantic Scholar PDF; the S2 API itself lists only the Springer PDF as openAccessPdf). Refused by the session's permission system (auto-mode classifier, "Unauthorized Access") before any request. Not worked around.
4. CORE API (https://api.core.ac.uk/v3/search/works?q=doi:...): Cloudflare challenge page. Stopped.
5. PhilPapers search: HTTP 403. Stopped.
6. https://independent.academia.edu/JimmyLewisMartin (author's uploads): HTTP 403. Stopped.
7. https://ouci.dntb.gov.ua/works/4NrD3NV4 (index record): HTTP 403. Stopped.
8. Europe PMC REST search by DOI: 0 hits (not in PMC).
9. Crossref API (no email sent): metadata and the published abstract only.

So the article itself is Unfetched (open copy exists; bot check / refusal at every route), not Unavailable.

## Neighbour located

- Lewis-Martin, J. (2023). *The Halls Have Eyes: How the Groups We Make Motivate and Constrain Us*. PhD thesis, University of Wollongong. Record https://ro.uow.edu.au/articles/thesis/The_Halls_Have_Eyes_How_the_Groups_We_Make_Motivate_and_Constrain_Us/27666027 ; fetched through the Figshare API that serves Research Online (https://api.figshare.com/v2/articles/27666027 -> https://ndownloader.figshare.com/files/50383809), the repository's documented machine interface (ADR-101), since the website showed a WAF challenge. Institutional open repository copy of the author's own thesis; the repository's notice: "You may print or download ONE copy of this document for the purpose of your own research or study." Licence: Copyright, all rights reserved. Chapter 1 (pp. 31-65) is "What Kinds of Groups are Group Agents?", with the note "A version of this chapter is published in Synthese, 2022. 200(283)."

(Progress 2026-12-08: thesis ch. 1, pp. 31-65, read in full including footnotes and references. Ch. 1's abstract (p. 33) matches the Crossref abstract of the Synthese article word for word.)
