---
number: 11
status: Current
formerly:
- EXEC-tmpczqyn
title: 'Scholarly publishing over governed records'
short_label: "Scholarly publishing"
version: 3
date: '2026-12-02'
history:
- version: 2
  date: '2026-12-02'
  note: status
- version: 3
  date: '2026-12-21'
  note: >-
    "Its standing" became "Where it is weak" (the decision making the
    summary say where its line is weak); wording the promotion review of
    2026-12-07 had made false is corrected. The manuscript protocol
    (ADR-143) is no longer called Proposed, the status review names only
    the derived claims still Proposed, and dmarx/nucleation#920 is merged.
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
<!-- pattern-ok-file: retired-citations TERM-175, CLAIM-1283, CLAIM-1292, CLAIM-1306, CLAIM-1258, CLAIM-1344, CLAIM-1304, CLAIM-1330, CLAIM-1291, CLAIM-1346, CLAIM-1572, CLAIM-1573, CLAIM-1273, CLAIM-1224, CLAIM-1223, CLAIM-1323, CLAIM-1325, CLAIM-1229, CLAIM-1215, CLAIM-1534, DISTINCTION-009, CLAIM-1542, CLAIM-1483, ARG-272, CLAIM-1485, CLAIM-1539, CLAIM-1226, CLAIM-1242, CLAIM-1228 — not in force; the entries the summary cites where it reports them, its weak points among them, and the members its Membership section names -->

# EXEC-011: Scholarly publishing over governed records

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
([QUESTION-542](../questions.d/QUESTION-542.md), the model's words, made a question by the owner), and
whether a publishing system can itself learn, that is, recognize failures
in its own categories, revise them accountably and show that it then
identifies valuable research better ([QUESTION-534](../questions.d/QUESTION-534.md), the model's).

## Where it has got to

The line starts from a claim the record made about itself before it
thought about publishing. A manuscript should be a view over the
argument and not its only copy ([CLAIM-178](../claims.d/CLAIM-178.md)). The evidence is one exchange
in which a manuscript drafted straight from a worked-out argument changed
its thesis with no turn arguing the change, and dropped 24 of the
argument's items without saying so ([CLAIM-324](../claims.d/CLAIM-324.md)). Only against a record in
which each claim carries its credence and its inclusion separately did
the losses become visible.

The owner carried this from the record's own manuscripts to scientific
publishing. Publishing should publish the work and not only the paper:
a hyperarticle, a living, versioned body of a work's claims, evidence,
methods, objections and revisions, each addressable and attributed, of
which any conventional article is one view ([TERM-175](../terms.d/TERM-175.md); [CLAIM-1283](../claims.d/CLAIM-1283.md)). A
record that holds one tangle of interrelated ideas removes the reason to
split it into a flood of interrelated papers: the whole tangle can be
offered for evaluation, with a view for each audience ([CLAIM-1292](../claims.d/CLAIM-1292.md), the
owner's). Two views should count as separate contributions only when
they have different central claims needing different evidence; that
audiences want different presentations is a reason for different views,
not different papers ([CLAIM-1306](../claims.d/CLAIM-1306.md)). And the gap between the form in which
knowledge is developed and the form in which institutions can see it is
a design choice of the publishing apparatus, which a record that
generates manuscripts as views would narrow ([CLAIM-1258](../claims.d/CLAIM-1258.md)).

The second step unbundles the publisher. The owner proposed a journal as
a feed over editors: a maintained view over work kept elsewhere, whose
editors attach attributable judgements to that work wherever it lives,
as labellers on a social network label posts they do not host
([CLAIM-1344](../claims.d/CLAIM-1344.md)). An editorial tag should then be an authored, versioned
record linking an editor to a particular version of a work, with a stated
meaning and reason, so that a journal must declare what inclusion in its
feed means ([CLAIM-1304](../claims.d/CLAIM-1304.md)). Ordinary web hosts can do the rest of what a
publisher did ([CLAIM-1330](../claims.d/CLAIM-1330.md), the owner's), since publishing is a set of
separable guarantees, of access, identifiers, versions, metadata,
attribution, discovery and preservation, and the identity of a scholarly
object must not depend on its host ([CLAIM-1291](../claims.d/CLAIM-1291.md)). The assistant (Claude)
checked that split against the usual four functions of scholarly
communication: hosting supplies only access, which serves awareness;
the owner's design gives certification to editors and journals and
archiving to custodians, and leaves registration, a date and an author
for each version that no host can alter, to whatever makes versions
verifiable ([CLAIM-1346](../claims.d/CLAIM-1346.md)). What such a curated collection must keep is
the provenance of its selections, not only what it showed ([CLAIM-1572](../claims.d/CLAIM-1572.md)),
and where the feed is a deterministic query only the judgements, such as
an editor's tag, need keeping as events ([CLAIM-1573](../claims.d/CLAIM-1573.md)).

The third step concerns credit and evaluation. Credit should attach to
the work at the level where the contribution occurred, a claim, a method
or a critique, so that a citation can name the inference and version it
relied on ([CLAIM-1273](../claims.d/CLAIM-1273.md)). A contribution is a change in the state of
knowledge, and a paper only a communication artifact; corrections,
narrowings, newly found dependencies and retirements become visible as
contributions once claims have identities apart from papers
([CLAIM-1224](../claims.d/CLAIM-1224.md)). But replacing the paper count with a count taken from the
record reproduces the proxy problem, because researchers will shape the
record to the count ([CLAIM-1223](../claims.d/CLAIM-1223.md)). A record used to evaluate research
should make legible the distinctions the evaluating decision needs
([CLAIM-1323](../claims.d/CLAIM-1323.md)), and two evaluators facing the same decision can need
incomparable views of it ([CLAIM-1325](../claims.d/CLAIM-1325.md)). The model's own correction of
[QUESTION-542](../questions.d/QUESTION-542.md) is that what deserves reward is a contribution to a
community's maintained capacity for inquiry, since a record can grow
while that capacity stays the same ([CLAIM-1229](../claims.d/CLAIM-1229.md)). Behind all of this
stands the record's held claim that its tooling is an apparatus that
fixes what counts as an object in the record ([CLAIM-469](../claims.d/CLAIM-469.md)); carried to
publishing, a publishing system fixes which kinds of labour count as
contributions, and must govern revisions of its own rules
([CLAIM-1215](../claims.d/CLAIM-1215.md)).

The line's second exchange, on 2026-11-28, turned to review. The owner
proposed that where language models make candidate work cheap to
produce, conference submissions and code alike, the work of showing that
the problem was solved passes from the producer to a reviewer whose
bandwidth is bounded ([CLAIM-1530](../claims.d/CLAIM-1530.md)). In a model checked by script, more
submissions under a fixed review budget let more inadequate work
through by three mechanisms that multiply: more artifacts, a lower share
adequate and less scrutiny each, with no change in reviewers' competence
([CLAIM-1534](../claims.d/CLAIM-1534.md)). The owner separated quality assurance, which decides what
is available at all, from curation, which favours some of what is
available ([DISTINCTION-009](../distinctions.d/DISTINCTION-009.md); [TERM-202](../terms.d/TERM-202.md)). When producers displace assurance
onto reviewers, the reviewers' time goes to establishing elementary
adequacy and the curation they were also to do is crowded out
([CLAIM-1542](../claims.d/CLAIM-1542.md)); under a fixed budget with assurance taken first, richer
appraisal vanishes once production passes a threshold ([CLAIM-1483](../claims.d/CLAIM-1483.md),
[ARG-272](../arguments.d/ARG-272.md), [CLAIM-1485](../claims.d/CLAIM-1485.md)). Trust in producers is shared capital that
displaced assurance draws down ([CLAIM-1528](../claims.d/CLAIM-1528.md)), and a reinforcing loop can
follow in which shallower review makes diligence less rewarding
([CLAIM-1539](../claims.d/CLAIM-1539.md), which the model offering it called a hypothesis). The owner
took this to be one broader curatorial problem, shared with journalism
under the attention economy ([CLAIM-1540](../claims.d/CLAIM-1540.md)).

Finally, the line tests the proposal against this record. Nucleation is
a reference implementation of a governed research record and of views
generated over it, not of hyperarticle publishing: it has no editorial
network and no archival guarantees beyond its repository ([CLAIM-1226](../claims.d/CLAIM-1226.md)).
Its citations by code resolve to an entry's current version, not to the
version cited ([CLAIM-1290](../claims.d/CLAIM-1290.md)), and kept in git it passes a migration test
for its sources but not for what lives only on its host, such as pull
request discussions ([CLAIM-1242](../claims.d/CLAIM-1242.md)).

The two exchanges were filed as separate strands, and no entry joins
them. This summary reads them as one design and its stress test: in the
unbundled design, hosts make everything available, so quality assurance
no longer gates availability and survives only as editors' attributable
judgements, which then meet the same bounded review budget. That reading
is the writer's, not the record's.

## Where it is weak

- **Its starting claim generalizes from one exchange, and is under
  objection.** That a manuscript should be a view over the argument
  ([CLAIM-178](../claims.d/CLAIM-178.md), interpretive, 13 entries resting on it) rests on one
  exchange's manuscript ([CLAIM-324](../claims.d/CLAIM-324.md), empirical, fourteen), reconstructed
  by the record's own readers, with no source on the record beyond that
  reconstruction. It is objected to by the claim that the record fixes
  the grammar an argument is expressed in ([CLAIM-181](../claims.d/CLAIM-181.md)). The comparison
  its defeat condition names, a draft written against the record beside
  one written straight from an exchange, would test it, and an answer to
  [CLAIM-181](../claims.d/CLAIM-181.md) would strengthen it.
- **Its publishing design is argued, not tested, and its novelty is
  unchecked.** The hyperarticle ([TERM-175](../terms.d/TERM-175.md), [CLAIM-1283](../claims.d/CLAIM-1283.md)), the journal as a
  feed over editors ([CLAIM-1344](../claims.d/CLAIM-1344.md), [CLAIM-1304](../claims.d/CLAIM-1304.md)), hosts as the rest of the
  publisher ([CLAIM-1330](../claims.d/CLAIM-1330.md), [CLAIM-1291](../claims.d/CLAIM-1291.md)) and the check against the four
  functions ([CLAIM-1346](../claims.d/CLAIM-1346.md)) are interpretive, and the record has read none
  of the prior art they rebuild. Reading Octopus, DORA and CoARA
  ([LEAD-266](../leads.d/LEAD-266.md)) and the accounts of the functions and the overlay journals
  ([LEAD-282](../leads.d/LEAD-282.md)) would say what the design adds.
- **The review-displacement account is the owner's reading, with toy
  models under it.** That cheap generation moves the work of showing a
  problem solved to the reviewer ([CLAIM-1530](../claims.d/CLAIM-1530.md), interpretive, six), that
  assurance is shared capital ([CLAIM-1528](../claims.d/CLAIM-1528.md)) and that review, code review
  and journalism are one curatorial problem ([CLAIM-1540](../claims.d/CLAIM-1540.md)) are
  interpretive. The models under them ([CLAIM-1534](../claims.d/CLAIM-1534.md), [CLAIM-1483](../claims.d/CLAIM-1483.md)) are
  demonstrated for a stipulated budget, and the reinforcing loop
  ([CLAIM-1539](../claims.d/CLAIM-1539.md)) is labelled a hypothesis by the model that offered it,
  which reported two studies finding no fall in effort. The matched-task
  experiment ([LEAD-327](../leads.d/LEAD-327.md)) would test all three.
- **The credit and evaluation step is interpretive throughout.** Credit
  at the level of the contribution ([CLAIM-1273](../claims.d/CLAIM-1273.md)), contributions as
  changes of knowledge ([CLAIM-1224](../claims.d/CLAIM-1224.md)), the proxy problem ([CLAIM-1223](../claims.d/CLAIM-1223.md)) and
  the reward for maintained capacity ([CLAIM-1229](../claims.d/CLAIM-1229.md)) are argued, and the
  root questions they bear on have no answer offered ([QUESTION-542](../questions.d/QUESTION-542.md), and
  [QUESTION-534](../questions.d/QUESTION-534.md), which only [CLAIM-1228](../claims.d/CLAIM-1228.md) bears on). A study of what an
  evaluator decides from a record against a paper count, of the kind
  [LEAD-258](../leads.d/LEAD-258.md) proposes for instructors, would give it evidence.
- **The test against this record is one checkout.** That git passes
  migration for sources but not for host data ([CLAIM-1242](../claims.d/CLAIM-1242.md), empirical) is
  counted from the record's own checkout on one day; that Nucleation is
  a reference implementation of a governed record ([CLAIM-1226](../claims.d/CLAIM-1226.md)) is
  interpretive. A version-pinned citation in luria ([LEAD-340](../leads.d/LEAD-340.md)) would meet
  the demonstrated citation result ([CLAIM-1290](../claims.d/CLAIM-1290.md)) and narrow the gap.
- **It leans on what the record does not yet hold.** Two Proposed
  entries have five or more entries resting on them: one tangle need not
  be a flood of papers ([CLAIM-1292](../claims.d/CLAIM-1292.md), eight) and legible form split from
  productive form ([CLAIM-1258](../claims.d/CLAIM-1258.md), six), both resting on [CLAIM-178](../claims.d/CLAIM-178.md). A status
  review would settle whether the record holds them.

## What is open

- **Both root questions.** [QUESTION-542](../questions.d/QUESTION-542.md) has the Proposed claims of the
  third step bearing on it and no answer offered. [QUESTION-534](../questions.d/QUESTION-534.md) has
  only [CLAIM-1228](../claims.d/CLAIM-1228.md) bearing on it, and no answer offered.
- **Whether the owner's split of publisher, journal and editor is new.**
  It rebuilds a decoupling with prior art: the four-function account of
  scholarly communication, overlay journals, and research records such as
  Octopus. The record has read none of it.
- **Whether review saturation happens.** The models show a mechanism.
  The developmental loop ([CLAIM-1539](../claims.d/CLAIM-1539.md)) is labelled a hypothesis by the
  model that offered it, which reported two studies finding no fall in
  effort after adoption.
- **What would make a version citable.** [CLAIM-1290](../claims.d/CLAIM-1290.md) says a citation that
  must reach the version it relied on has to name a commit; nothing yet
  does.

## What would move it next

- **A comparison for [CLAIM-178](../claims.d/CLAIM-178.md)** (see "Where it is weak"). The record now
  writes manuscripts from its argument, under a decision ([ADR-143](../decisions.d/ADR-143.md)), so
  the material exists; no lead asks for it yet.
- **Reading** the prior art ([LEAD-266](../leads.d/LEAD-266.md), [LEAD-282](../leads.d/LEAD-282.md); see "Where it is weak").
- **An experiment** on a shared review budget ([LEAD-327](../leads.d/LEAD-327.md); see "Where it is
  weak").
- **A status review** of the derived claims [CLAIM-1483](../claims.d/CLAIM-1483.md), [CLAIM-1534](../claims.d/CLAIM-1534.md) and
  [CLAIM-1573](../claims.d/CLAIM-1573.md), and of the load-bearing entries "Where it is weak" names.

## Where to read more

The root questions are [QUESTION-542](../questions.d/QUESTION-542.md) and [QUESTION-534](../questions.d/QUESTION-534.md). The starting claim
is [CLAIM-178](../claims.d/CLAIM-178.md), with its evidence [CLAIM-324](../claims.d/CLAIM-324.md); the owner's proposals are
[CLAIM-1283](../claims.d/CLAIM-1283.md), [CLAIM-1292](../claims.d/CLAIM-1292.md), [CLAIM-1344](../claims.d/CLAIM-1344.md), [CLAIM-1330](../claims.d/CLAIM-1330.md) and [CLAIM-1530](../claims.d/CLAIM-1530.md); the terms
are [TERM-175](../terms.d/TERM-175.md) (hyperarticle) and [TERM-202](../terms.d/TERM-202.md) (quality assurance), with
[DISTINCTION-009](../distinctions.d/DISTINCTION-009.md). The models are [CLAIM-1534](../claims.d/CLAIM-1534.md) and [CLAIM-1483](../claims.d/CLAIM-1483.md). The test
against this record is [CLAIM-1226](../claims.d/CLAIM-1226.md), [CLAIM-1290](../claims.d/CLAIM-1290.md) and [CLAIM-1242](../claims.d/CLAIM-1242.md). The leads
are [LEAD-266](../leads.d/LEAD-266.md), [LEAD-282](../leads.d/LEAD-282.md) and [LEAD-327](../leads.d/LEAD-327.md).

## Membership

**Applied.** The four links this summary's review of the line's members
proposed were made in dmarx/nucleation#920, merged on 2026-12-02:
`CLAIM-1524 complements CLAIM-1530`, `CLAIM-1215 bears_on
QUESTION-534`, `CLAIM-1572 complements CLAIM-1344` and `CLAIM-1323 uses
TERM-064`. No line was added.

**Waiting on the owner.** Six drops of this line remain proposals. All
six members are held, so each drop is the owner's, and each keeps
another line.

- [CLAIM-523](../claims.d/CLAIM-523.md) and [TERM-064](../terms.d/TERM-064.md): how any organization comes to act on a
  discrepancy, not publishing.
- [CLAIM-469](../claims.d/CLAIM-469.md) and [CASE-131](../cases.d/CASE-131.md): the record's own machinery, which belongs to
  record-as-apparatus.
- [CLAIM-299](../claims.d/CLAIM-299.md) and [CASE-084](../cases.d/CASE-084.md): what a record of inquiry keeps, which belongs
  to records-of-inquiry.

No judgement about support was proposed.

**Lines not yet made.** No member is proposed for a line the record
does not yet have.
