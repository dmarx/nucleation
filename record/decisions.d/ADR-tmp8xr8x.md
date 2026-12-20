---
status: Proposed
title: 'The record declares what its statuses mean, as luria 2.2 carried them'
version: 1
tags:
- record
date: '2026-12-20'
summary: >-
  On luria 2.2.0 no status word has a built-in meaning ([LU-ADR-167](https://github.com/dmarx/luria/blob/main/record/decisions.d/ADR-167.md)). The
  record now declares the two checks luria used to build in as patterns of
  its own: `retired-citations` (a citation of a document not `citable`) and
  `retired-premises` (a dependence on a retired premise, which takes only a
  dated acknowledgement), as luria's upgrades wrote them, with luria's
  meanings unchanged. Each `inactive-ok` became `pattern-ok:
  retired-citations`, and the briefs and skills now tell workers to write
  that. The gate on retired rules cited from briefs, skills and view
  templates, which a script held, is the `retired_in_working_document`
  pattern in `lint.fail_on`, which reads each scheme's `retired` group. The `unbounded-acknowledgements` failure becomes a
  baseline of 36 on `retired-premises`. The identifier check moves to the
  `luria-sources` extension. The old keys `active`, `also_citable` and
  `retires_on` stay until the bump past 2.2.0, since 2.2.0 still reads
  them. Narrowing `retired-citations` to retired
  statuses, the successor exception and the contents of the `retired`
  groups are left to the owner. Rejected: deciding those three here,
  porting the script to luria's new API, listing the gated statuses by
  hand, deleting the old keys on 2.2.0, and staying on 2.0.0.
---

# ADR-tmp8xr8x: The record declares what its statuses mean, as luria 2.2 carried them

## Context

luria 2.1 and 2.2 took the meaning of status words out of core
([LU-ADR-167](https://github.com/dmarx/luria/blob/main/record/decisions.d/ADR-167.md)). Two checks the record leaned on were built in and are gone:

- `retired-citations`, a warning on any citation of a document whose status
  is neither the scheme's `active` word nor one of its `also_citable`. The
  record answered each site with `inactive-ok`, 11,589 directives in 7,945
  files.
- `unbounded-acknowledgements`, in `lint.fail_on` since [ADR-057](ADR-057.md)'s
  mechanism 5 reached zero: an acknowledgement of a retired premise without
  `until <date>`.

`.github/scripts/retired_citations.py` read the first check's results
(`ref_status.flagged()`, also gone) to fail on a Superseded, Rejected,
Retracted or Dissolved entry cited from a brief, a skill or a view
template. That gate was the retrospective of 2026-12-07's recommendation
5, under [ADR-183](ADR-183.md).

The identifier check (`source-mismatch`, in `fail_on`) left core for the
`luria-sources` extension ([LU-ADR-164](https://github.com/dmarx/luria/blob/main/record/decisions.d/ADR-164.md)), and luria 2.2 refuses to load
`remotes.ARXIV.title_re`. luria's how-to, *How to move a record onto
declared status meanings*, gives the order: declare the citation check,
then the reliance check, then decide what the checks should mean, prune,
and declare the remaining built-in meanings.

## Decision

- **The two checks are the record's own patterns, as luria carried them.**
  `luria upgrade retired-citations` and `luria upgrade retired-premises`
  wrote a `scanned` role, a `citable` and a `retired` status group per
  scheme, and the two patterns. They report what the old checks
  reported: 3,840 citation pairs, and 36 dependences on a retired premise
  that no dated acknowledgement answers for. Each `inactive-ok: CODE` is now
  `pattern-ok: retired-citations CODE` with its scope, `until` and reason,
  and 14 dated ones name `retired-premises` too.
- **The remaining meanings are declared.** `luria upgrade
  declared-meanings` wrote an `undecided` group per scheme (Proposed and
  Deferred, as before) with `pending: undecided`, and a `required_when` on
  the successor fields of CLAIM, TERM and DISTINCTION. It also rewrote the two
  views' `in_force=True` calls to name an `in_force` group. Every finding,
  report and view reads as before.
- **The premise check is held under a falling baseline.** The upgrade
  turned `fail_on: [unbounded-acknowledgements]` into `baseline:
  {retired-premises: 36}`. The pattern reports dependences the old class
  never showed, which nobody had acknowledged at all. Lower the number as
  each is answered, and move the class back to `fail_on` at zero.
- **The working documents' gate is a declared pattern.** A `working` role
  names the briefs, skills and view templates, and
  `retired_in_working_document`, in `lint.fail_on`, reports a citation
  from one of them of an entry in its scheme's `retired` group. ADR, DP and
  ARG declare `retired` as Superseded and Rejected; NOTE, POSTMORTEM, RETRO,
  SYNTHESIS and EXEC as Superseded. The other schemes keep the groups the
  reliance upgrade wrote. It matches the four citations the script knew of.
  All four are acknowledged, so it reports none. The script and its test go, and so do
  their workflow steps.
- **Workers write the new directive.** Each brief and skill that said
  `<!-- inactive-ok-file: CODES — reason -->` now says
  `<!-- pattern-ok-file: retired-citations CODES — reason -->`. A dated
  acknowledgement of a premise names both patterns. On 2.2 an
  `inactive-ok` excuses nothing and is reported as stale.
- **The identifier check is the `luria-sources` extension.** The ARXIV
  title URL and pattern move to `extensions.sources.titles.ARXIV`, with
  `network: auto`, the default the record had. Every lint step installs the
  extension from luria's 2.2.0 tag, since it is not on PyPI and a lint
  without it fails.
- **The promotion's pre-merge lint also verifies the views.** The lint
  renders nothing on 2.2 ([LU-ADR-166](https://github.com/dmarx/luria/blob/main/record/decisions.d/ADR-166.md)). The generate action verifies by
  default, but the promotion workflow lints the merged tree before
  generating, so it now also runs `luria index --verify` there.

- **The old keys stay until the next bump.** luria's current how-to says
  to delete `active`, `also_citable` and `retires_on` once the upgrades
  have run, because the release after 2.2.0 refuses them. But 2.2.0 still
  reads them, and `active` has a default, `Active`. Deleting it here would
  set the in-force word of NOTE (`Read`), QUESTION and LEAD (`Open`),
  POSTMORTEM and RETRO (`Accepted`), and SYNTHESIS and EXEC (`Current`) to a
  word none of their vocabularies holds. The in-force facts the invariants
  read, `luria new`'s default status and the in-force flag of each document
  would all change. The keys are deleted in the same change as the pin past
  2.2.0, where nothing reads them.

## Alternatives considered

- **Decide what the checks should mean in the same change.** The how-to's
  step 3 offers three things. One is to narrow `retired-citations` to
  retired statuses, so that Proposed and Deferred citations, which are the
  pending report's business, stop being findings. Another is to exempt a
  file that also cites the retired entry's successor; on this record that
  takes 3,840 rows to 3,750. The third is to change what `retired` holds:
  luria's default counts an Answered or Dissolved question and a Done or
  Dropped lead as retired premises. Each changes what the record's warnings
  mean, which is the owner's call. Each is a short edit to `luria.yaml`,
  followed by the prune that CI's repair already runs. They are put to the
  owner instead.
- **List the gated statuses by hand in the pattern.** That was the first
  version of this change: `['Superseded', 'Rejected', 'Retracted',
  'Dissolved']`. `Retracted` is in no vocabulary here, and LEAD's `Dropped`
  was missing, so a brief citing a dropped lead passed. A list in the
  pattern drifts from the schemes ([LU-DP-003](https://github.com/dmarx/luria/blob/main/docs/design-principles.md#dp-3)). The owner caught both in
  review on 2026-12-20.
- **Port the script to luria's new API.** luria 2.2 returns a reported
  pattern's rows only as formatted strings. The port would parse them, and
  the code would still repeat in Python what the record can declare.
- **Stay on 2.0.0.** That would leave the record on a version whose
  meanings luria has already retired, and with each later bump the
  migration grows. The upgrades exist to be run while their authors still
  ship them.

## Consequences

- `luria.yaml` is longer, and every status meaning a check reads is in it.
  The upgrades also reflowed the file's folded blurbs onto single lines; the
  values are unchanged and the comments are kept.
- 36 directives name codes that luria 2.2 now reads for the first time (a
  prefix longer than ten letters, such as DISTINCTION's) but that excuse
  nothing. CI's repair prunes them.
- `active`, `also_citable` and `retires_on` still load and are still in the
  schemes, until luria#448 removes them. The `citable` groups now say what
  `also_citable` said.
- A brief or skill that cites a retired rule unacknowledged fails the lint
  itself, not a separate script, and its acknowledgement names
  `retired_in_working_document`.
- **The gate inherits what `retired` holds.** The reliance upgrade's groups
  count an Answered QUESTION, a Done LEAD, and an Unavailable or Unfetched
  LIT as retired. [ADR-192](ADR-192.md) holds that each of these is settled without
  being replaced, so a citation of one is sound. No brief, skill or view
  cites one today; the gate's matches are the same four. One that did would
  fail the gate. Which words `retired` holds is the third of the choices
  above, and settling it settles the gate too.
