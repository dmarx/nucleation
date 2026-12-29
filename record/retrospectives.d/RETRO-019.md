---
number: 19
status: Draft
formerly:
- RETRO-tmpaqqjj
title: 'The session of 2026-12-08: an exchange filed, two reading batches, and fourteen LEAD runs by delegated workers'
short_label: "Session of 8 Dec"
tags:
- record
- mechanism
date: '2026-12-08'
reviews:
- ADR-068
- ADR-141
- ADR-163
- ADR-074
- ADR-101
- ADR-053
- ADR-114
- ADR-189
- ADR-054
- ADR-121
- ADR-185
- ADR-072
- ADR-136
- ADR-139
pull_requests:
- https://github.com/dmarx/nucleation/pull/1039
- https://github.com/dmarx/nucleation/pull/1040
- https://github.com/dmarx/nucleation/pull/1042
- https://github.com/dmarx/nucleation/pull/1043
- https://github.com/dmarx/nucleation/pull/1044
- https://github.com/dmarx/nucleation/pull/1045
- https://github.com/dmarx/nucleation/pull/1046
- https://github.com/dmarx/nucleation/pull/1047
- https://github.com/dmarx/nucleation/pull/1048
- https://github.com/dmarx/nucleation/pull/1049
- https://github.com/dmarx/nucleation/pull/1050
- https://github.com/dmarx/nucleation/pull/1051
- https://github.com/dmarx/nucleation/pull/1052
- https://github.com/dmarx/nucleation/pull/1053
- https://github.com/dmarx/nucleation/pull/1054
- https://github.com/dmarx/nucleation/pull/1055
- https://github.com/dmarx/nucleation/pull/1056
- https://github.com/dmarx/nucleation/pull/1057
- https://github.com/dmarx/nucleation/pull/1058
- https://github.com/dmarx/nucleation/pull/1059
- https://github.com/dmarx/nucleation/pull/1060
- https://github.com/dmarx/nucleation/pull/1061
discussions:
- https://claude.ai/code/session_01HcmtbuZEFKDUTMvbcRHLbX
summary: >-
  At the owner's word of 2026-12-08 ("retro"), after a batch closed
  ([ADR-110](../decisions.d/ADR-110.md) as divided by [ADR-115](../decisions.d/ADR-115.md)). It reviews one session: the "Susan
  Hurley Themes" exchange filed, the 35 works it named read in two
  batches, and fourteen LEADs carried out by delegated workers under the
  run-lead skill. About 85 works were read, every quote the filings lean
  on was checked against the source text, and every pull request merged
  green into staging. What went right was the verification: quote checks,
  hand checks of two claims that a published result is wrong, and
  readings that corrected what the record had said of a work before
  reading it. What went wrong was predictable: rules the workers' brief
  did not state, found by CI one at a time; hosts that challenge this
  client, which decided a third of what could be read; and conflicts
  between parallel runs on shared entries.
---
<!-- pattern-ok-file: retired-citations ARG-292 — Rejected; named as a reading's verdict -->
<!-- pattern-ok-file: retired-citations ARG-299 — Rejected; named as a reading's verdict -->
<!-- pattern-ok-file: retired-citations ARG-305 — Rejected; named as a reading's verdict -->
<!-- pattern-ok-file: retired-citations ARG-312 — Rejected; named as a reading's verdict -->
<!-- pattern-ok-file: retired-citations CLAIM-037 — Proposed; named as an entry a reading corrected -->
<!-- pattern-ok-file: retired-citations CLAIM-1387 — Proposed; named as an entry a reading corrected -->
<!-- pattern-ok-file: retired-citations CLAIM-441 — Proposed; named as the claim a lead tested -->
<!-- pattern-ok-file: retired-citations RETRO-018 — Draft; the previous retrospective -->
<!-- pattern-ok-file: retired-citations THEORY-2586 — Rejected; named as a status choice put to the owner -->

# RETRO-019: The session of 2026-12-08: an exchange filed, two reading batches, and fourteen LEAD runs by delegated workers

## What it covers

One session of 2026-12-08, from [#1039](https://github.com/dmarx/nucleation/issues/1039) to [#1061](https://github.com/dmarx/nucleation/issues/1061), in order:

- **The exchange filed** ([#1039](https://github.com/dmarx/nucleation/issues/1039)). ChatGPT's "Susan Hurley Themes"
  synthesis was filed under [ADR-068](../decisions.d/ADR-068.md), with questions, claims and leads, and
  35 works registered Deferred.
- **The first reading batch** ([#1040](https://github.com/dmarx/nucleation/issues/1040), back-merged in [#1042](https://github.com/dmarx/nucleation/issues/1042)). The fifteen
  works the owner named were read by fifteen readers and filed by fifteen
  filers. Works the readings quote were registered in a sweep.
- **The second reading batch** ([#1043](https://github.com/dmarx/nucleation/issues/1043)). The owner asked to read the
  Deferred works, then narrowed it: "if the 26 are all books, we can find
  better stuff to read". A count found six books. The twenty that are not
  were read, eleven in full and five through a stand-in ([ADR-114](../decisions.d/ADR-114.md)).
- **A survey of LEADs** for the reading candidates that are not books,
  ranked by urgency, priority and whether a copy could be reached.
- **Two batches of LEAD runs** under the run-lead skill ([ADR-141](../decisions.d/ADR-141.md)):
  - [LEAD-047](../leads.d/LEAD-047.md), [LEAD-112](../leads.d/LEAD-112.md) and [LEAD-288](../leads.d/LEAD-288.md) at the owner's "get started working
    through the prioritized LEADs" ([#1045](https://github.com/dmarx/nucleation/issues/1045)–[#1047](https://github.com/dmarx/nucleation/issues/1047));
  - [LEAD-062](../leads.d/LEAD-062.md), [LEAD-130](../leads.d/LEAD-130.md), [LEAD-182](../leads.d/LEAD-182.md), [LEAD-362](../leads.d/LEAD-362.md), [LEAD-395](../leads.d/LEAD-395.md) and [LEAD-025](../leads.d/LEAD-025.md) at
    "launch some more LEAD runs" ([#1048](https://github.com/dmarx/nucleation/issues/1048)–[#1053](https://github.com/dmarx/nucleation/issues/1053));
  - [LEAD-313](../leads.d/LEAD-313.md), [LEAD-054](../leads.d/LEAD-054.md), [LEAD-393](../leads.d/LEAD-393.md), [LEAD-361](../leads.d/LEAD-361.md), [LEAD-399](../leads.d/LEAD-399.md), [LEAD-343](../leads.d/LEAD-343.md) and
    [LEAD-106](../leads.d/LEAD-106.md) at "next batch" ([#1054](https://github.com/dmarx/nucleation/issues/1054)–[#1060](https://github.com/dmarx/nucleation/issues/1060)).

  Each worker cut its own branch, persisted its progress and reported. The
  lead checked the quotes, opened the pull request and merged it on green
  ([ADR-121](../decisions.d/ADR-121.md)).
- **The devlog notes of the LEAD batches** ([#1061](https://github.com/dmarx/nucleation/issues/1061)).

All of it waits on the owner in the promotion pull request, [#1044](https://github.com/dmarx/nucleation/issues/1044).

## What went well, and why

1. **Every quote a filing leans on was checked against the source text,
   and the check was cheap.** The lead ran a normalizing match over each
   worker's downloaded text before opening each pull request (read-and-file
   step 7). It covered about two hundred quotes in batch 2 and about 150 in
   the LEAD runs. It found one real slip, a dropped word in a Kirchhoff
   quote, fixed before commit. Every other miss was two-column layout, a
   page break, hyphenation, a bracketed adaptation or the regex catching a
   title. Each took a look by eye. A scanned PDF with no text layer
   (Koseska) was checked on its page image.
2. **Claims that a published result is wrong were checked by hand before
   they were filed.** Two workers reported one each. [LEAD-362](../leads.d/LEAD-362.md) found STOC
   Lemma 30 of Dwork et al. false as stated. [LEAD-182](../leads.d/LEAD-182.md) found that the faces
   study of Bruza, Lee & Hoyte cannot be contextual, because its s_odd is
   2, not 3. Each claim was recomputed from the source text: the lemma's
   bound against the exact second moment, and the odd-sign sum of four −1
   correlations. Both held. The record now says something it can stand
   behind (devlog 2026-12-08 15:40:33).
3. **Reading corrected what the record had said of works before reading
   them, again and again.** In the first batch, eight of fifteen
   descriptions taken from the exchange were wrong or partial (devlog
   06:43:59). The LEAD runs found more:
   - [CLAIM-1387](../claims.d/CLAIM-1387.md) misreported Perez on RLHF;
   - [LIT-3101](../literature.d/LIT-3101.md)'s bearing on [CLAIM-037](../claims.d/CLAIM-037.md) was overstated;
   - [LIT-3083](../literature.d/LIT-3083.md) was called "the likeliest to hold the test", and is not;
   - Koseska's DOI was credited to other authors;
   - Faulkner's chapter was misdescribed;
   - Akhtar's age effect was overstated;
   - Andrews's controls were said to be unexposed, and were exposed;
   - Blekic's PTSD contrast was reported as significant, and against the
     exposed controls it is not.

   The workers were told to say where the description was wrong, and did.
   Each correction is in a LIT's history or a dated note.
4. **A flaw in a brief, once found, reached the work already running.**
   [LEAD-047](../leads.d/LEAD-047.md)'s red build showed the run-lead skill did not say an empirical
   THEORY needs `defeated_if`. The rule went into the skill in that pull
   request ([ADR-163](../decisions.d/ADR-163.md)) and into a message to the five workers still running.
   None of them repeated it. The second flaw, history order, went into the
   shared instructions before the next batch, and no run of that batch hit
   it (devlog 15:40:32).
5. **Honest negative results were filed as results.** Most leads found
   that the evidence they hoped for does not exist yet:
   - [LEAD-025](../leads.d/LEAD-025.md): no withdrawal episode meets [CLAIM-600](../claims.d/CLAIM-600.md);
   - [LEAD-062](../leads.d/LEAD-062.md) and [LEAD-106](../leads.d/LEAD-106.md): no study is the test;
   - [LEAD-054](../leads.d/LEAD-054.md): no exit of [CLAIM-441](../claims.d/CLAIM-441.md) is supported;
   - [LEAD-130](../leads.d/LEAD-130.md): no original could be read lawfully.

   Each said so plainly, with what remains. None stretched a near miss
   into support. Where a reading carried less than a claim was cited for,
   an ARG said so: [ARG-299](../arguments.d/ARG-299.md), [ARG-292](../arguments.d/ARG-292.md), [ARG-305](../arguments.d/ARG-305.md) and
   [ARG-312](../arguments.d/ARG-312.md), all Rejected.
6. **Repository interfaces and authors' own copies reached what web hosts
   blocked** (devlog 06:43:55, 08:24:32). Most of what was reached came
   from these routes:
   - Europe PMC REST and NCBI efetch;
   - the OSF, Figshare and DSpace APIs;
   - the PMC open-access bucket;
   - HAL deposits;
   - authors' own pages;
   - theses.

   The reader brief's "known routes and traps", added in [#1043](https://github.com/dmarx/nucleation/issues/1043), carried
   this to the LEAD workers. They used these routes first and stopped at
   challenges without retrying.
7. **Overlap between leads was left to the lead that owned it.** [LEAD-393](../leads.d/LEAD-393.md)'s
   worker found four of its candidate works belonged to [LEAD-399](../leads.d/LEAD-399.md), which
   was reading them at the same time, and dropped them ([ADR-185](../decisions.d/ADR-185.md)). One
   reading of each, not two.

## What did not go well

1. **The workers' brief did not state the lint rules a worker can break,
   so CI found them one per batch** (devlog 15:40:32). An empirical THEORY
   without `defeated_if` failed [#1045](https://github.com/dmarx/nucleation/issues/1045). History versions out of order
   failed [#1050](https://github.com/dmarx/nucleation/issues/1050). Each cost a red build, a diagnosis from the log and a
   rerun of about fifteen minutes. Both rules are per-file checks a worker
   could run on its own files, without the full lint [ADR-054](../decisions.d/ADR-054.md) rules out.
2. **Hosts that challenge this client decided much of what could be
   read.** A third of batch 2's works had their only located copies
   behind Cloudflare or a similar challenge (devlog 08:24:32). [LEAD-130](../leads.d/LEAD-130.md)
   read none of its four articles. Every lead left works Unfetched behind
   the same hosts:
   - Springer, Wiley, Taylor & Francis, SAGE and Elsevier;
   - PhilArchive, SSRN and ResearchGate;
   - UK Pure and EPrints repositories.

   The rule to stop at a challenge held throughout. The cost is that the
   owner is now asked for about a dozen copies, scattered across eight
   pull requests.
3. **Parallel runs that write to the same entries conflict on merge**
   (devlog 15:40:34). [LEAD-399](../leads.d/LEAD-399.md) conflicted with [LEAD-393](../leads.d/LEAD-393.md) on three entries,
   and [LEAD-112](../leads.d/LEAD-112.md) with batch 2 on one. A conflicted pull request gets no
   CI, so the conflict showed only as a missing check until the lead
   looked. Each hunk was two appended dated notes, resolved by keeping
   both.
4. **Briefs left a status choice to the worker that is the owner's.**
   [LEAD-182](../leads.d/LEAD-182.md)'s worker filed [THEORY-2586](../theory.d/THEORY-2586.md) as Rejected at once, on its own
   recheck. The record's practice is a new THEORY Proposed, with the
   verdict in an ARG or a dated note. The lead put the choice to the owner
   rather than change it. Nothing in run-lead says it.
5. **The quote list was pulled from the filed entries by regex.** That
   caught fragments between two quotes and the record's own titles, so
   every run's misses had to be sorted by hand. The workers' reports list
   the quotes with pages, but as prose, not as a file the check can read.
6. **Promotions pile up faster than they are decided.** About twenty
   THEORYs now meet their `promote_when` through an independent reading,
   among them [THEORY-2462](../theory.d/THEORY-2462.md), 2463, 2225, 2420, 2475, 2507, 2498, the seven of
   [LEAD-343](../leads.d/LEAD-343.md) and the three of [LEAD-313](../leads.d/LEAD-313.md). Each sits as one line among many in
   [#1044](https://github.com/dmarx/nucleation/issues/1044)'s choices section, which runs to some forty items.
7. **Two points from earlier in the session are still open.**
   - [ADR-002](../decisions.d/ADR-002.md) does not say which date governs when the print month comes
     before Crossref's first full date (devlog 05:14:03).
   - The session's stop hook asked each turn to commit filers' unfinished
     drafts, which [ADR-139](../decisions.d/ADR-139.md) has the lead commit only once each filer reports
     (devlog 08:24:31).

## Recommendations

1. **Give run-lead a file-scoped check to run before each push.** It
   should cover the rules that have failed: `defeated_if` on an empirical
   THEORY, history oldest first, titles free of codes, and the excuse
   lines. It should run on the worker's changed files only, which [ADR-054](../decisions.d/ADR-054.md)
   allows as a narrow command. A change to the skill and a small script.
2. **Have workers write their quotes to a file.** Run-lead's report step
   should ask for a `quotes.tsv` beside PROGRESS.md: source text path,
   quote, page or section. Then the lead's check reads the worker's own
   list, and a miss means a miss. A change to the skill.
3. **Say in run-lead that a new THEORY is filed Proposed.** The verdict
   goes in an ARG or a dated note, and a status the reading would justify
   goes to the owner. A change to the skill.
4. **Run leads that share `advances` in sequence, or plan the merge.**
   Before launching a batch, list the entries two leads both advance. Run
   those leads one after the other, or expect one conflict per shared
   entry and resolve it by keeping both notes. A step for the lead when
   choosing a batch.
5. **Gather the copies the owner is asked for into one list.** One
   section of the promotion pull request should list every work left
   Unfetched behind a challenge, with its host and the lead that wants it.
   The owner can then supply copies or rule on a host once, not pull
   request by pull request. The question whether to allow
   link.springer.com and web.archive.org, already on [#1044](https://github.com/dmarx/nucleation/issues/1044), belongs
   there too.
6. **Run a promotion review of the THEORYs whose `promote_when` is met.**
   The promotion-review skill ([ADR-187](../decisions.d/ADR-187.md)) already sorts and puts such
   entries to the owner. A pass over those named in point 6 above would
   clear them from [#1044](https://github.com/dmarx/nucleation/issues/1044)'s list. A question for the owner, since [ADR-187](../decisions.d/ADR-187.md)
   is about manuscript-cited entries and these mostly are not.
7. **Mark an unread work's description as someone else's.** A LIT
   registered from an exchange or a citing paper should say whose
   description its summary is, until a NOTE exists. Point 3 above shows
   such descriptions are wrong about half the time. A question for the
   owner, since it touches the LIT template.

## The devlog notes it answers

- **05:14:01** (searching by mechanism; opening codes): kept. It is the
  practice that found [CLAIM-528](../claims.d/CLAIM-528.md) and caught [LIT-2269](../literature.d/LIT-2269.md), [LIT-478](../literature.d/LIT-478.md) and [LIT-1356](../literature.d/LIT-1356.md).
  Nothing to change.
- **05:14:02** (register-works at 1,040 branches): answered by
  register-works v5 and v6, already in the brief.
- **05:14:03** ([ADR-002](../decisions.d/ADR-002.md)'s dates): open, and with the owner on [#1044](https://github.com/dmarx/nucleation/issues/1044). Point
  7 of what did not go well.
- **06:43:55** (repository interfaces): kept. Carried into the reader brief
  and the LEAD workers' instructions. Point 6 of what went well.
- **06:43:57** (bot checks on open-licence works): recommendation 5.
- **06:43:59** (descriptions wrong eight times in fifteen): recommendation
  7, with the LEAD runs' further cases.
- **06:44:00** (an unpersisted brief contradicted itself): answered by
  `file-reading` v1 and v2. Its point on report length is not acted on:
  the LEAD reports kept to their limit.
- **06:55:47** (second-hand works registered): answered by register-works
  v6.
- **08:24:31** (filers and the lead's shorthand): answered by
  `file-reading` v2. The stop hook against [ADR-139](../decisions.d/ADR-139.md) remains open, point 7.
- **08:24:32** (a third behind bot checks): recommendation 5. The LEAD
  survey's ranking by reachability is kept.
- **15:40:32** (two brief flaws found by docs-check): recommendation 1.
- **15:40:33** (hand checks of published errors; regex quote lists):
  point 2 of what went well kept; recommendation 2.
- **15:40:34** (parallel runs conflict): recommendation 4.

Eight earlier notes are not answered here, because they concern other
work: those of 2026-12-07 after [RETRO-018](RETRO-018.md), and 2026-12-08 02:24:22 and
03:08:27. The next retrospective that covers that work should take them
up.

## What it does not say

It does not weigh the readings' findings. The NOTEs, THEORYs and ARGs
hold those, with the choices for the owner in [#1044](https://github.com/dmarx/nucleation/issues/1044). Nor does it judge the
decisions it reviews as rules. It says how the work under them went.
