# LEAD-112: progress

- Lead: LEAD-112
- Branch: claude/lead-112-readings (cut from origin/staging on 2026-12-08)
- Earlier branch (first run, 2026-11-22): claude/lead-112-dissociation-search, merged
- Skill: .claude/skills/run-lead/SKILL.md (readings by read-and-file steps 5-9)

## Task as understood (run of 2026-12-08)

Read the Deferred works the lead's note of 2026-11-22 lists as remaining:
Phillips 2021 (LIT-3097, PsyArXiv) first; then Canales-Johnson et al. 2023
(LIT-3092), Overgaard et al. 2008 (LIT-3093), Lau & Passingham 2006 (LIT-3088),
Dwarakanath et al. 2023 (LIT-3090, bioRxiv, one try), Bayne et al. 2024
(LIT-3096). Persaud et al. 2011 (LIT-3095) only if a lawful copy turns up.
For each: lawful copy, NOTE, THEORY, LIT update, dated notes on QUESTION-048,
QUESTION-061, CLAIM-039, CLAIM-003 and the theories they name, ARGs for
load-bearing support judgements. The question for each: does it show access and
experience coming apart, with one kind of evidence following one of them?

## Done

- Phillips 2021 (LIT-3097): located and read the accepted manuscript on PsyArXiv
  through the OSF API (api.osf.io/v2/preprints/gdk6m -> primary file
  "Blindsight is qualitatively degraded conscious vision (accepted version).pdf",
  download https://osf.io/download/xrha2/, 100 pp., (c) APA 2020, author copy),
  2026-12-08. Read pp. 1-59 (whole text); references and figure captions skimmed.

- Overgaard et al. 2008 (LIT-3093): Europe PMC fullTextXML for PMC2507770 returned
  HTTP 503 (nginx "Service Temporarily Unavailable", 2026-12-08, a server error, not a
  check). Read instead from PLOS's own article XML
  (journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0003028&type=manuscript),
  CC BY: whole text and Table 1.
- Canales-Johnson et al. 2023 (LIT-3092): read from Europe PMC fullTextXML of
  PMC10194963 (isOpenAccess Y): abstract, Introduction, Results, Discussion, Methods
  (participants, stimulus, design, EEG); analysis methods skimmed; supplement not read.
- Lau & Passingham 2006 (LIT-3088): Europe PMC search says isOpenAccess N, inEPMC Y;
  fullTextXML returned 503 then 500 (2026-12-08); NCBI efetch db=pmc id=1693736 returned
  front matter only ("does not allow downloading of the full text in XML form");
  ORA Oxford record uuid:a4a2c78f-... holds no file, only the publisher link;
  https://www.pnas.org/doi/pdf/10.1073/pnas.0607716103 returned 403 with a Cloudflare
  "Just a moment" challenge, 2026-12-08. Stopped. Located lawful copy (PMC1693736) not
  read: Unfetched. Phillips (pp. 15-16) restates it.

- Dwarakanath et al. (LIT-3090): bioRxiv API listed 4 versions; the v1 source.xml
  https://www.biorxiv.org/content/early/2020/01/30/2020.01.29.924928.source.xml
  answered 403 Cloudflare challenge, 2026-12-08. One try. Unfetched.
- Bayne et al. 2024 (LIT-3096): read from the publisher's OA version (CC BY-NC)
  in AIR, University of Milan
  (air.unimi.it/bitstream/2434/1057808/2/1-s2.0-S136466132400010X-main.pdf),
  pp. 454-466 in full. cell.com not tried. Europe PMC search API timed out that morning.
- Filed: NOTE/THEORY for Phillips (NOTE-tmpc057s, THEORY-tmp8d1h7), Overgaard
  (NOTE-tmp8bz6h, THEORY-tmplsac6), Canales-Johnson (NOTE-tmpvrlfx,
  THEORY-tmpdr1tu), Bayne (NOTE-tmpm4hxc, THEORY-tmpbt723); the four LITs Active;
  LIT-3088 and LIT-3090 Unfetched; three Deferred LITs Phillips quotes
  (LIT-tmp6nwt0 Azzopardi & Cowey 1998, LIT-tmp6eldj Stoerig & Barth 2001,
  LIT-tmp90k2a Jannati & Di Lollo 2012); ARG-tmpbbaxq to CLAIM-643; dated notes
  on QUESTION-048, QUESTION-061, CLAIM-003, CLAIM-039, CLAIM-643, CLAIM-411,
  CLAIM-1418, THEORY-091, THEORY-094, THEORY-298, LEAD-112; changelog fragment.
- Checks: scratchpad tools check.py (YAML, title, H1) and quotes.py (quotes against
  the downloaded text) on every changed file.

## Next

- Done for this run; the report goes to the lead.
- Remains: LIT-3088, LIT-3090 (owner's copies or hosts allowing the client),
  LIT-3095, Pinto 2017 first-hand, Frässle 2014, wider search, architectural kind.

## Choices made

- Persaud et al. 2011 left untouched (subscription; not looked for, as briefed).
- CLAIM-643 (not in the lead's advances) given the corroborates edges and the ARG,
  since it is the claim whose defeater the lead's cases would meet.
- One ARG with four grounds rather than four ARGs: each reading supports one limb
  of the same claim in the same way (ADR-061 allows one verdict filed once).
- No ARG to THEORY-091/094/298 or QUESTIONs: an ARG concludes only a CLAIM or TERM;
  those judgements are in dated notes.
- Excuses for new in-force entries (Read NOTEs, Active LITs) omitted, as in the
  first run's filings.
