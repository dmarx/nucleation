---
status: Proposed
title: 'Scholarly publishing over governed records'
date: '2026-12-02'
tags:
- epistemology
- society-and-governance
- software-engineering
- design-rationale
line:
- scholarly-publishing
bears_on:
- QUESTION-542
- QUESTION-534
---
<!-- inactive-ok-file: CLAIM-1228 ADR-143 ARG-272 CLAIM-1215 CLAIM-1223 CLAIM-1224 CLAIM-1226 CLAIM-1229 CLAIM-1242 CLAIM-1258 CLAIM-1273 CLAIM-1283 CLAIM-1290 CLAIM-1291 CLAIM-1292 CLAIM-1304 CLAIM-1306 CLAIM-1323 CLAIM-1325 CLAIM-1330 CLAIM-1344 CLAIM-1346 CLAIM-1483 CLAIM-1485 CLAIM-1524 CLAIM-1528 CLAIM-1530 CLAIM-1534 CLAIM-1539 CLAIM-1540 CLAIM-1542 CLAIM-1572 CLAIM-1573 CLAIM-178 DISTINCTION-009 TERM-175 TERM-202 — Proposed; cited where the summary reports it or proposes a change to it -->

# EXEC-tmpczqyn: Scholarly publishing over governed records

## The question

What should scholarly publishing become once the work itself, and not
only the paper, can be kept as a maintained, versioned record? A paper
today does several jobs at once: it communicates a result, registers who
made it and when, preserves it, certifies it through review, and serves
as the unit by which researchers are counted. The line asks what happens
when those jobs are separated, and what a research record must keep for
each to be done well. It has two open questions at its root, both from
an exchange with another language model (ChatGPT) on 2026-11-22: what
would follow if the academic incentive were to maintain a valuable body
of knowledge rather than to repackage it as often as possible
(QUESTION-542, the model's words, made a question by the owner), and
whether a publishing system can itself learn, that is, recognize failures
in its own categories, revise them accountably and show that it then
identifies valuable research better (QUESTION-534, the model's).

## Where it has got to

The line starts from a claim the record made about itself before it
thought about publishing. A manuscript should be a view over the
argument and not its only copy (CLAIM-178). The evidence is one exchange
in which a manuscript drafted straight from a worked-out argument changed
its thesis with no turn arguing the change, and dropped 24 of the
argument's items without saying so (CLAIM-324). Only against a record in
which each claim carries its credence and its inclusion separately did
the losses become visible.

The owner carried this from the record's own manuscripts to scientific
publishing. Publishing should publish the work and not only the paper:
a hyperarticle, a living, versioned body of a work's claims, evidence,
methods, objections and revisions, each addressable and attributed, of
which any conventional article is one view (TERM-175; CLAIM-1283). A
record that holds one tangle of interrelated ideas removes the reason to
split it into a flood of interrelated papers: the whole tangle can be
offered for evaluation, with a view for each audience (CLAIM-1292, the
owner's). Two views should count as separate contributions only when
they have different central claims needing different evidence; that
audiences want different presentations is a reason for different views,
not different papers (CLAIM-1306). And the gap between the form in which
knowledge is developed and the form in which institutions can see it is
a design choice of the publishing apparatus, which a record that
generates manuscripts as views would narrow (CLAIM-1258).

The second step unbundles the publisher. The owner proposed a journal as
a feed over editors: a maintained view over work kept elsewhere, whose
editors attach attributable judgements to that work wherever it lives,
as labellers on a social network label posts they do not host
(CLAIM-1344). An editorial tag should then be an authored, versioned
record linking an editor to a particular version of a work, with a stated
meaning and reason, so that a journal must declare what inclusion in its
feed means (CLAIM-1304). Ordinary web hosts can do the rest of what a
publisher did (CLAIM-1330, the owner's), since publishing is a set of
separable guarantees, of access, identifiers, versions, metadata,
attribution, discovery and preservation, and the identity of a scholarly
object must not depend on its host (CLAIM-1291). The assistant (Claude)
checked that split against the usual four functions of scholarly
communication: hosting supplies only access, which serves awareness;
the owner's design gives certification to editors and journals and
archiving to custodians, and leaves registration, a date and an author
for each version that no host can alter, to whatever makes versions
verifiable (CLAIM-1346). What such a curated collection must keep is
the provenance of its selections, not only what it showed (CLAIM-1572),
and where the feed is a deterministic query only the judgements, such as
an editor's tag, need keeping as events (CLAIM-1573).

The third step concerns credit and evaluation. Credit should attach to
the work at the level where the contribution occurred, a claim, a method
or a critique, so that a citation can name the inference and version it
relied on (CLAIM-1273). A contribution is a change in the state of
knowledge, and a paper only a communication artifact; corrections,
narrowings, newly found dependencies and retirements become visible as
contributions once claims have identities apart from papers
(CLAIM-1224). But replacing the paper count with a count taken from the
record reproduces the proxy problem, because researchers will shape the
record to the count (CLAIM-1223). A record used to evaluate research
should make legible the distinctions the evaluating decision needs
(CLAIM-1323), and two evaluators facing the same decision can need
incomparable views of it (CLAIM-1325). The model's own correction of
QUESTION-542 is that what deserves reward is a contribution to a
community's maintained capacity for inquiry, since a record can grow
while that capacity stays the same (CLAIM-1229). Behind all of this
stands the record's held claim that its tooling is an apparatus that
fixes what counts as an object in the record (CLAIM-469); carried to
publishing, a publishing system fixes which kinds of labour count as
contributions, and must govern revisions of its own rules
(CLAIM-1215).

The line's second exchange, on 2026-11-28, turned to review. The owner
proposed that where language models make candidate work cheap to
produce, conference submissions and code alike, the work of showing that
the problem was solved passes from the producer to a reviewer whose
bandwidth is bounded (CLAIM-1530). In a model checked by script, more
submissions under a fixed review budget let more inadequate work
through by three mechanisms that multiply: more artifacts, a lower share
adequate and less scrutiny each, with no change in reviewers' competence
(CLAIM-1534). The owner separated quality assurance, which decides what
is available at all, from curation, which favours some of what is
available (DISTINCTION-009; TERM-202). When producers displace assurance
onto reviewers, the reviewers' time goes to establishing elementary
adequacy and the curation they were also to do is crowded out
(CLAIM-1542); under a fixed budget with assurance taken first, richer
appraisal vanishes once production passes a threshold (CLAIM-1483,
ARG-272, CLAIM-1485). Trust in producers is shared capital that
displaced assurance draws down (CLAIM-1528), and a reinforcing loop can
follow in which shallower review makes diligence less rewarding
(CLAIM-1539, which the model offering it called a hypothesis). The owner
took this to be one broader curatorial problem, shared with journalism
under the attention economy (CLAIM-1540).

Finally, the line tests the proposal against this record. Nucleation is
a reference implementation of a governed research record and of views
generated over it, not of hyperarticle publishing: it has no editorial
network and no archival guarantees beyond its repository (CLAIM-1226).
Its citations by code resolve to an entry's current version, not to the
version cited (CLAIM-1290), and kept in git it passes a migration test
for its sources but not for what lives only on its host, such as pull
request discussions (CLAIM-1242).

The two exchanges were filed as separate strands, and no entry joins
them. This summary reads them as one design and its stress test: in the
unbundled design, hosts make everything available, so quality assurance
no longer gates availability and survives only as editors' attributable
judgements, which then meet the same bounded review budget. That reading
is the writer's, not the record's.

## Its standing

None of the line's own argument is held. Its four Active claims are
premises it borrows from other lines: the apparatus claim (CLAIM-469,
demonstrated), the documented manuscript case (CLAIM-324, empirical), and
two that nothing in the line yet uses (CLAIM-523, CLAIM-299). The rest
was filed in two days of November 2026, 2026-11-25 and 2026-11-28, from
the two exchanges above, and is Proposed, that is, offered on evidence
that is suggestive rather than settling. Most of it is interpretive.

Four Proposed entries have five or more entries resting on them,
counted through the chain. They are functionally held and the first
candidates for promotion at the next status review: CLAIM-178, on which
twelve rest; CLAIM-1292, the owner's, seven; CLAIM-1258, five; and
CLAIM-1530, the owner's, five. What holds CLAIM-178 back, in its notes
of 2026-10-29 and 2026-11-18, is that it generalizes from one exchange,
and the comparison its defeat condition names, a draft written against
the record checked beside one written straight from an exchange, has not
been made.

Four claims are derived but not yet adopted, demonstrated and Proposed:
the two review-budget models (CLAIM-1483, CLAIM-1534), the citation
result (CLAIM-1290) and the record-of-a-feed decomposition (CLAIM-1573).
The essay-level proposals, the hyperarticle and the journal as a feed,
are the owner's and are argued, not tested.

## What is open

- **Both root questions.** QUESTION-542 has the Proposed claims of the
  third step bearing on it and no answer offered. QUESTION-534 has
  only CLAIM-1228 bearing on it, and no answer offered.
- **Whether the owner's split of publisher, journal and editor is new.**
  It rebuilds a decoupling with prior art: the four-function account of
  scholarly communication, overlay journals, and research records such as
  Octopus. The record has read none of it.
- **Whether review saturation happens.** The models show a mechanism.
  The developmental loop (CLAIM-1539) is labelled a hypothesis by the
  model that offered it, which reported two studies finding no fall in
  effort after adoption.
- **What would make a version citable.** CLAIM-1290 says a citation that
  must reach the version it relied on has to name a commit; nothing yet
  does.

## What would move it next

- **A comparison for CLAIM-178**: a manuscript drafted against the record
  set beside one drafted straight from an exchange, counting dropped
  commitments and unannounced changes of thesis. The record now writes
  manuscripts from its argument, under a decision still Proposed
  (ADR-143), so the material exists; no lead asks for it yet.
- **Reading.** LEAD-266 reads Octopus and the research-assessment
  statements DORA and CoARA as prior art for QUESTION-542; LEAD-282 reads
  the accounts of scholarly communication's functions and the overlay
  journals against CLAIM-1344, CLAIM-1330 and CLAIM-1346.
- **An experiment.** LEAD-327 would run matched software tasks under a
  shared review budget with displaced, retained and automated assurance,
  testing CLAIM-1530, CLAIM-1534 and CLAIM-1539.
- **A status review** of CLAIM-178 and the four derived claims.

## Where to read more

The root questions are QUESTION-542 and QUESTION-534. The starting claim
is CLAIM-178, with its evidence CLAIM-324; the owner's proposals are
CLAIM-1283, CLAIM-1292, CLAIM-1344, CLAIM-1330 and CLAIM-1530; the terms
are TERM-175 (hyperarticle) and TERM-202 (quality assurance), with
DISTINCTION-009. The models are CLAIM-1534 and CLAIM-1483. The test
against this record is CLAIM-1226, CLAIM-1290 and CLAIM-1242. The leads
are LEAD-266, LEAD-282 and LEAD-327.

## Membership

**Applied.** The four links this summary's review of the line's members
proposed were made in dmarx/nucleation#920, not yet merged when this was
written: `CLAIM-1524 complements CLAIM-1530`, `CLAIM-1215 bears_on
QUESTION-534`, `CLAIM-1572 complements CLAIM-1344` and `CLAIM-1323 uses
TERM-064`. No line was added.

**Waiting on the owner.** Six drops of this line remain proposals. All
six members are held, so each drop is the owner's, and each keeps
another line.

- CLAIM-523 and TERM-064: how any organization comes to act on a
  discrepancy, not publishing.
- CLAIM-469 and CASE-131: the record's own machinery, which belongs to
  record-as-apparatus.
- CLAIM-299 and CASE-084: what a record of inquiry keeps, which belongs
  to records-of-inquiry.

No judgement about support was proposed.

**Lines not yet made.** No member is proposed for a line the record
does not yet have.
