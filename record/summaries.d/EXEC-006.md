---
number: 6
status: Current
formerly:
- EXEC-tmp4pept
title: 'Nucleating an argument'
short_label: "Nucleating an argument"
version: 3
date: '2026-12-02'
history:
- version: 2
  date: '2026-12-02'
  note: status
- version: 3
  date: '2026-12-21'
  note: >-
    "Its standing" became "Where it is weak": the line's weak points by
    warrant, evidence and objection, each with what would strengthen it
    (the decision making the summary say where its line is weak). The
    promotion review of 2026-12-07 had left its list of held and offered
    entries behind; the revision count is Done and dmarx/nucleation#920 is
    merged.
tags:
- design-rationale
- epistemology
- information-retrieval
line:
- nucleating-argument
bears_on:
- QUESTION-037
- QUESTION-038
- QUESTION-064
- QUESTION-098
- QUESTION-099
- QUESTION-109
- QUESTION-095
---
<!-- pattern-ok-file: retired-citations CASE-306, CLAIM-192, CLAIM-176, CLAIM-191, CLAIM-180, CLAIM-772, CLAIM-776, CLAIM-793, CLAIM-778, CLAIM-785, CLAIM-768, CLAIM-1362, ARG-267, CLAIM-1068, CLAIM-1023, CLAIM-630, CLAIM-314, CLAIM-179, CLAIM-301, CLAIM-183, CLAIM-1403 — Proposed; the entries the summary reports, cited where it reports them, and the members its Membership section names -->

# EXEC-006: Nucleating an argument

## The question

This record's argument has been developed over many sessions with
collaborators, language models, that remember nothing from one session to
the next. The line asks what makes such an argument settle into stable,
addressable structure rather than dissolve: what drifts, what anchors it,
and what anchoring costs. Its root question is when an argument
developed across sessions with collaborators who keep no memory settles
into a stable structure, and what a project memory can contribute
([QUESTION-037](../questions.d/QUESTION-037.md)). The next asks what turns a structure that persists into
an anchor later structure can be built on ([QUESTION-038](../questions.d/QUESTION-038.md)). What a record
of the argument keeps, and the record as its own apparatus, are lines of
their own.

## Where it has got to

**What goes wrong.** The line starts from the record's own history. In
its exchanges with memoryless collaborators the argument repeatedly lost
its identity: concepts were redefined silently, objections and readings
came back as though new, and the thesis changed without anyone arguing
for the change ([CLAIM-177](../claims.d/CLAIM-177.md)). In one exchange "will" was redefined five or
more times. A manuscript drafted straight from an exchange's current
state of argument, what the owner calls its crystallized argument
([TERM-052](../terms.d/TERM-052.md)), changed its thesis with no turn arguing the move and dropped
24 of that argument's items, none on request ([CLAIM-324](../claims.d/CLAIM-324.md)). The failure is
one of identity, not of structure, so the remedy is coding
what recurs, not mapping the argument ([CLAIM-483](../claims.d/CLAIM-483.md)). A coding of a later
exchange, move by move under a codebook fixed in advance, found identity
failures outnumbering structure failures about 43 to 5 ([CASE-306](../cases.d/CASE-306.md)). The
thesis of a multi-session argument can move with no participant arguing
for it, an instance of an organized whole's course coming apart from its
members' intentions ([CLAIM-192](../claims.d/CLAIM-192.md)).

**What anchors.** The owner's reframing, on 2026-10-11, gives the line its
name: the nucleation threshold of an argument is whatever makes a
structure persist, since a persistent structure can serve as an anchor
and more complex structure grows only on anchors ([CLAIM-185](../claims.d/CLAIM-185.md)). The record
was built around one trigger for persistence, recurrence: under its rule
of October 2026 an idea was coded the second time it turned up, which
catches the drift that defeats an argument without flooding the record
([CLAIM-176](../claims.d/CLAIM-176.md)). Since a decision of 2026-11-04 ([ADR-072](../decisions.d/ADR-072.md)) the record codes an
idea when it has content of its own and is not already held, and keeps
the second-time rule only for its own decisions and principles; the
claims that justify recurrence have not been revised for that change.
And it is not storage that anchors but addressability, the assistant
argued from two exchanges. Both were stored throughout, as shared
transcripts, and ideas were re-derived anyway; the same content becomes
an anchor once its parts can be pointed at ([CLAIM-182](../claims.d/CLAIM-182.md)). What counts as the same claim persisting
is fixed by an amendable decision, not discovered ([CLAIM-195](../claims.d/CLAIM-195.md)).

**How drift works.** Restating an argument across memoryless sessions is
iterated transport with only a weak channel back to the source, and
without anchors restatements drift toward the collaborators' own framings
rather than at random ([CLAIM-191](../claims.d/CLAIM-191.md)). A restatement close enough to an idea
retrieves it; one that has drifted too far is taken for new ([CLAIM-180](../claims.d/CLAIM-180.md)).
Drift tracks how fast new material arrives against how fast it is
anchored ([CLAIM-186](../claims.d/CLAIM-186.md)). The assistant's derivations of 2026-11-20 make
this exact for a linear model of restatement. A feature a step contracts
toward a convention keeps information about its start that falls
geometrically; one copied with random error keeps it falling only as one
over the number of steps; only exact copying keeps it ([CLAIM-779](../claims.d/CLAIM-779.md)). So
drift splits by how each feature is copied ([CLAIM-773](../claims.d/CLAIM-773.md)), and with ideas
arriving at rate λ and coded at rate κ, an idea's expected drift before
it is coded grows as 1/(κ − λ) ([CLAIM-777](../claims.d/CLAIM-777.md)). Asked by the owner to relate
this to the record's account of contraction, the assistant offered that
forgetting a source and anchoring to it are one contraction, told apart
by what each step conserves exactly ([CLAIM-772](../claims.d/CLAIM-772.md), argued in [ARG-124](../arguments.d/ARG-124.md)). An
entry's local degrees of freedom ([TERM-132](../terms.d/TERM-132.md)) are then the features still
copied with error. Two consequences are drawn: the ideas furthest from the
collaborators' framings are lost soonest ([CLAIM-776](../claims.d/CLAIM-776.md)), and whether slowing
an exchange helps as much as anchoring turns on whether drift accrues per
restatement or per unit of time ([CLAIM-782](../claims.d/CLAIM-782.md)). Two objections stand:
exact copying conserves staleness as faithfully as content ([CLAIM-789](../claims.d/CLAIM-789.md)),
and where each step rereads the stored source, an interpretation settles
at a fixed offset rather than drifting ([CLAIM-793](../claims.d/CLAIM-793.md)).

**How entries settle.** Each predicate an entry carries, a field, a
relation, a status, a quoted passage, can be read as a test its later
versions must pass ([TERM-134](../terms.d/TERM-134.md)), so adding predicates narrows what revision
can still change, as a prior narrows ([CLAIM-778](../claims.d/CLAIM-778.md), [CLAIM-785](../claims.d/CLAIM-785.md)). That an
entry has stopped changing does not show which of these stopped it
([CLAIM-768](../claims.d/CLAIM-768.md)). The record tested the settling claim on its own history and
found the opposite of the simple prediction: at matched age, claims that
others rest on were revised about 1.45 times as often as claims none rest
on ([CASE-307](../cases.d/CASE-307.md), [CLAIM-864](../claims.d/CLAIM-864.md)), and reliance and revision arrive together, half
the revisions after a first inbound relation falling within a day of it
([CLAIM-1362](../claims.d/CLAIM-1362.md), argued in [ARG-267](../arguments.d/ARG-267.md)). Whether edges lower the chance of
revision per audit rather than per day is not yet tested ([CLAIM-863](../claims.d/CLAIM-863.md)).

**Whether codes bypass retrieval.** The record also coded the
restatements its reconstructions of exchanges report. They report a
restatement almost only when it fails: 76 re-derived as new against one
retrieved by its code, and content the record held under a code was
re-derived without it in 20 of 48 reconstructions ([CASE-393](../cases.d/CASE-393.md)). One reading
is that codes did not bypass retrieval by content, since a collaborator
had to find the code by what it said ([CLAIM-1068](../claims.d/CLAIM-1068.md), an objection to
[CLAIM-180](../claims.d/CLAIM-180.md)); the other, granted, is that this is a failure to find the
code, which the anchoring account allows ([CLAIM-1023](../claims.d/CLAIM-1023.md)). Either way, the
reconstructions cannot measure whether a code protects content
([CLAIM-1056](../claims.d/CLAIM-1056.md)).

**What anchoring costs.** Filing an argument moves work across time: paid
for now, in filing, indexing, tracking dependencies and keeping it
current, against reconstruction later, so it is worth its cost only when
expected reuse covers it ([CLAIM-303](../claims.d/CLAIM-303.md)). Where reuse cannot be forecast,
recurrence weighted by reconstruction cost is the filing rule itself
([CLAIM-308](../claims.d/CLAIM-308.md)); where filing costs at least twice what one reconstruction
overpays, it waits past the second occurrence ([CLAIM-630](../claims.d/CLAIM-630.md)). Reuse has a
recognition cost a per-use price leaves out, since certifying that stored
answers cover a new question is NP-complete even in simple cases
([CLAIM-314](../claims.d/CLAIM-314.md)). When an agent does the filing, its cost falls on the party
that would otherwise re-derive, which removes the disparity that design
rationale systems were abandoned over ([CLAIM-179](../claims.d/CLAIM-179.md)). One cost model
covers a cockpit's speed bugs, a filed argument and a LEGO bin
([CLAIM-891](../claims.d/CLAIM-891.md), [CASE-326](../cases.d/CASE-326.md)).

**What anchors entrench.** The assistant's counter is that anchors can
lock in early framings ([CLAIM-184](../claims.d/CLAIM-184.md)), and iterative retrieval can turn a provisional framing into
a premise, the question drifting with the queries ([CLAIM-301](../claims.d/CLAIM-301.md); question
drift, [TERM-056](../terms.d/TERM-056.md)). The record holds that retrieval dependent on current
belief is not a bias in itself ([CLAIM-292](../claims.d/CLAIM-292.md)). Generated views of the record,
fed back into an exchange, become instruments of the argument
([CLAIM-183](../claims.d/CLAIM-183.md)), and a manuscript should be a view over it, not its only copy
([CLAIM-178](../claims.d/CLAIM-178.md)).

## Where it is weak

- **Its founding claim is argued, not shown.** The threshold ([CLAIM-185](../claims.d/CLAIM-185.md))
  is interpretive: neither a proof nor data settles it. A reading this
  summary proposes is that persistence and nucleating productivity vary
  independently ([CLAIM-595](../claims.d/CLAIM-595.md)), which the threshold equates (see
  Membership). A measure of productivity taken apart from persistence
  would test it.
- **The account of how drift works is interpretive past its
  derivations.** The derivations are demonstrated ([CLAIM-779](../claims.d/CLAIM-779.md), [CLAIM-773](../claims.d/CLAIM-773.md),
  [CLAIM-777](../claims.d/CLAIM-777.md)), but for a linear model of restatement. What applies them to
  the record is interpretive: recurrence as the trigger ([CLAIM-176](../claims.d/CLAIM-176.md)),
  drift toward the collaborators' framings ([CLAIM-191](../claims.d/CLAIM-191.md), twelve entries
  resting on it) and the contraction reading ([CLAIM-772](../claims.d/CLAIM-772.md), nine).
  Tracing ideas restated before they were coded ([LEAD-204](../leads.d/LEAD-204.md)) would show
  which kind of drift they follow.
- **Its evidence is the record's own history.** The motivating
  observation ([CLAIM-177](../claims.d/CLAIM-177.md)) is an observation of this record's exchanges,
  and both the identity failure ([CLAIM-483](../claims.d/CLAIM-483.md)) and addressability ([CLAIM-182](../claims.d/CLAIM-182.md))
  rest on it alone; addressability was argued from two exchanges. The one
  coding under a codebook fixed in advance ([CASE-306](../cases.d/CASE-306.md)) is of one more.
  Exchanges outside the project, rated blind ([LEAD-201](../leads.d/LEAD-201.md), [LEAD-214](../leads.d/LEAD-214.md),
  [LEAD-213](../leads.d/LEAD-213.md)), would widen it.
- **Settling meets its own evidence against it.** Claims others rest on
  are revised more often, not less ([CASE-307](../cases.d/CASE-307.md), [CLAIM-864](../claims.d/CLAIM-864.md), empirical), and
  reliance and revision arrive together ([CLAIM-1362](../claims.d/CLAIM-1362.md)). The settling claims
  that predict the opposite are interpretive ([CLAIM-778](../claims.d/CLAIM-778.md), [CLAIM-785](../claims.d/CLAIM-785.md),
  [CLAIM-768](../claims.d/CLAIM-768.md)), and the per-audit reading that could reconcile them
  ([CLAIM-863](../claims.d/CLAIM-863.md)) is interpretive and untested. A revision count per audit
  rather than per day would decide it.
- **The cost account is under objection at its root.** The filing rule
  ([CLAIM-303](../claims.d/CLAIM-303.md), interpretive, seven entries resting on it directly) is
  objected to by the demonstrated cost-weighted rule ([CLAIM-308](../claims.d/CLAIM-308.md)), which
  meets the recognition cost of reuse ([CLAIM-314](../claims.d/CLAIM-314.md), interpretive, twenty
  resting on it). The one cost model ([CLAIM-891](../claims.d/CLAIM-891.md)) is interpretive across
  three cases ([CASE-326](../cases.d/CASE-326.md)), and its check is open ([LEAD-108](../leads.d/LEAD-108.md)). The
  manuscript as a view ([CLAIM-178](../claims.d/CLAIM-178.md), interpretive, six) is objected to by
  the record fixing the grammar ([CLAIM-181](../claims.d/CLAIM-181.md)).
- **It leans on what the record does not yet hold.** Six Proposed entries
  have five or more entries resting on them: the recognition cost of
  reuse ([CLAIM-314](../claims.d/CLAIM-314.md), twenty), the priced tier ([CLAIM-1403](../claims.d/CLAIM-1403.md), eighteen),
  drift toward framings ([CLAIM-191](../claims.d/CLAIM-191.md), twelve), the contraction reading
  ([CLAIM-772](../claims.d/CLAIM-772.md), nine) and the settling claims [CLAIM-778](../claims.d/CLAIM-778.md) (six) and [CLAIM-785](../claims.d/CLAIM-785.md)
  (five). A status review would settle whether the record holds them.
- **Leads carried out wait on a ruling:** the move-by-move coding
  ([LEAD-079](../leads.d/LEAD-079.md), [CASE-306](../cases.d/CASE-306.md)), the restatement coding ([LEAD-107](../leads.d/LEAD-107.md), [CASE-393](../cases.d/CASE-393.md)) and a
  reading on scaffolding ([LEAD-176](../leads.d/LEAD-176.md)).

## What is open

- **Whether an anchor also needs endorsement**, whether unaccepted
  entries are built on less ([QUESTION-064](../questions.d/QUESTION-064.md)), is untested. What anchors is
  answered by addressability ([QUESTION-038](../questions.d/QUESTION-038.md), [CLAIM-182](../claims.d/CLAIM-182.md)).
- **When filing stops paying** once upkeep and staleness are counted
  ([QUESTION-098](../questions.d/QUESTION-098.md)); the fixed-cost part is answered ([QUESTION-489](../questions.d/QUESTION-489.md)).
- **Whether history can be lost with nothing deleted**, recoverable in
  principle but infeasible to reconstruct ([QUESTION-099](../questions.d/QUESTION-099.md)). A held result
  shows that a rendering can do this to a distinction ([CLAIM-304](../claims.d/CLAIM-304.md)).
- **When retrieval improves reasoning and when it entrenches**
  ([QUESTION-109](../questions.d/QUESTION-109.md), [QUESTION-107](../questions.d/QUESTION-107.md)).
- **Whether one account of stored work** covers bugs, arguments and
  reused inferences ([QUESTION-095](../questions.d/QUESTION-095.md)).

## What would move it next

- **Drift measured where it happens.** Trace ideas restated across
  sessions before they were coded, to tell which kind of drift they show
  ([LEAD-204](../leads.d/LEAD-204.md)); measure each settled claim's retention of the owner's
  originating turn, blind ([LEAD-201](../leads.d/LEAD-201.md)), with raters outside the project or
  triangulated probes ([LEAD-214](../leads.d/LEAD-214.md), [LEAD-213](../leads.d/LEAD-213.md)).
- **The anchoring measures run against drift judged blind** ([LEAD-028](../leads.d/LEAD-028.md)).
- **One cost model checked** on its three cases ([LEAD-108](../leads.d/LEAD-108.md)).
- **A status review** of the six load-bearing Proposed entries, and the
  owner's ruling on the three leads carried out.

## Where to read more

The questions are [QUESTION-037](../questions.d/QUESTION-037.md), [QUESTION-038](../questions.d/QUESTION-038.md), [QUESTION-098](../questions.d/QUESTION-098.md) and
[QUESTION-109](../questions.d/QUESTION-109.md). The anchoring account is [CLAIM-185](../claims.d/CLAIM-185.md), [CLAIM-176](../claims.d/CLAIM-176.md) and
[CLAIM-182](../claims.d/CLAIM-182.md); drift is [CLAIM-191](../claims.d/CLAIM-191.md) and the derivations [CLAIM-779](../claims.d/CLAIM-779.md), [CLAIM-773](../claims.d/CLAIM-773.md)
and [CLAIM-772](../claims.d/CLAIM-772.md); settling is [CLAIM-778](../claims.d/CLAIM-778.md), with [CASE-307](../cases.d/CASE-307.md) and [CLAIM-864](../claims.d/CLAIM-864.md) against
it; cost is [CLAIM-303](../claims.d/CLAIM-303.md) and [CLAIM-308](../claims.d/CLAIM-308.md). The record's studies of itself are
[CASE-306](../cases.d/CASE-306.md), [CASE-307](../cases.d/CASE-307.md) and [CASE-393](../cases.d/CASE-393.md). The line's chains of support are on the site's argument view
(https://dmarx.github.io/nucleation/#/graph/argument).

## Membership

Every member of the line was gone through when this summary was written,
by the test of [ADR-162](../decisions.d/ADR-162.md): a member belongs if it is about the line's
subject, how an argument settles into stable, addressable structure
(what drifts, what anchors it, what anchoring costs), judged by the
line's blurb and its questions.

**Applied.** The line additions and links the summary proposed were
applied in dmarx/nucleation#920: [QUESTION-172](../questions.d/QUESTION-172.md) gains
transient-support and [QUESTION-201](../questions.d/QUESTION-201.md) learned-structure, [QUESTION-237](../questions.d/QUESTION-237.md)
`refines` [QUESTION-095](../questions.d/QUESTION-095.md), and [CLAIM-863](../claims.d/CLAIM-863.md) `complements` [CLAIM-778](../claims.d/CLAIM-778.md).

**Waiting on the owner.**
- Drops still proposed, five members, each keeping another line:
  - [CLAIM-1269](../claims.d/CLAIM-1269.md) (biases as spurious sensitivity or invariance) and
    [CLAIM-1239](../claims.d/CLAIM-1239.md) (contract-like relations between processes): about
    biases against a standard and relations between processes, not an
    argument's anchors;
  - [LEAD-293](../leads.d/LEAD-293.md) (compacting the record's own clusters): the record's
    machinery, which the blurb sends to record-as-apparatus;
  - [QUESTION-172](../questions.d/QUESTION-172.md) and [QUESTION-201](../questions.d/QUESTION-201.md) (a bacterium's gene expression,
    Hopfield capacity): reading checks about neither arguments nor
    anchoring, to come off once their new lines are on.
- Support judgements: [CLAIM-595](../claims.d/CLAIM-595.md) `objects_to` [CLAIM-185](../claims.d/CLAIM-185.md) (persistence and
  nucleating productivity vary independently, which [CLAIM-185](../claims.d/CLAIM-185.md) equates; a
  reading of this summary's), and [CASE-306](../cases.d/CASE-306.md) `grounds` [CLAIM-483](../claims.d/CLAIM-483.md).

**Proposed for a line that does not yet exist.** None.
