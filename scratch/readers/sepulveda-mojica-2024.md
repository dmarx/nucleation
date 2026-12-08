# Reader's notes: sepulveda-mojica-2024 (LIT-tmpuvl1m)

Sepúlveda-Pedro & Mojica (2024), "Enactive behaviour settings: situating
agency, normativity and transformation", Phil. Trans. R. Soc. B 379(1910),
20230286, doi:10.1098/rstb.2023.0286, PMC11338577, PMID 39114990.

## Copies (checked 2026-12-08)

- Europe PMC REST fullTextXML,
  https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11338577/fullTextXML
  (repository's documented interface, ADR-101): HTTP 500 twice. Europe
  PMC's search API gives `isOpenAccess: "N"`, so the article is not in the
  open-access subset the route serves. Not a bot check; Unavailable by this route.
- PMC, https://pmc.ncbi.nlm.nih.gov/articles/PMC11338577/ (repository,
  published version; OpenAlex's only open location): "Checking your
  browser - reCAPTCHA". Stopped; not retried.
- Europe PMC website PDF render,
  https://europepmc.org/articles/PMC11338577?pdf=render: Cloudflare "Just a
  moment..." (403). Stopped; not retried.
- Publisher, https://royalsocietypublishing.org/doi/full/10.1098/rstb.2023.0286:
  Cloudflare "Just a moment..." (403). Stopped; not retried.
- NCBI E-utilities efetch, db=pmc id=11338577 (PMC's documented
  interface): HTTP 200, front matter only, with the comment "The publisher
  of this article does not allow downloading of the full text in XML
  form." Abstract and keywords read from it.
