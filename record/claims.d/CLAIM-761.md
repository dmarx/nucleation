---
number: 761
status: Active
formerly:
- CLAIM-tmpqpd2p
title: 'Stabilized constraints as stored work'
short_label: "Constraints store work"
statement: >-
  A stabilized constraint can be stored work: by replacing later work with
  cheaper operations it changes which activities are realizable within a
  fixed per-task budget, so amortization becomes capability expansion
  without any added degrees of freedom or resources; the expansion is
  conditional on the costs of constructing, keeping, retrieving, verifying
  and revising the constraint and on the distribution of later demands, and
  the persistence that buys it can entrench
version: 9
history:
- version: 2
  date: '2026-11-20'
  note: >-
    Promoted at the status review's ruling (the owner delegated these
    rulings; ADR-057). Its premises CLAIM-303, CLAIM-475 and CLAIM-582 are
    Active and nothing objects to it. The step from amortization to
    capability was re-checked: if a task is feasible when its least
    per-task cost, retrieval and verification included, is within the
    budget B, then stored work that cuts that cost from 12 to 3 makes the
    task feasible at B = 5 whatever the 100 its construction cost, and B is
    unchanged. CLAIM-475, Active, gives the instance the record already
    holds, a stabilized specification that makes questions cheaper to ask,
    and its entrenchment. Nothing meets the defeated_if. In the witnesses
    offered the acquired organization lowers the least cost; the gain is
    not CLAIM-582's reliability under a fixed mechanism, since the claim
    counts a cost-lowering constraint as a change of mechanism, as
    CLAIM-582 does; and the third disjunct, read as a gain that could be
    had without the work of forming the constraint, is not met, since
    each witness stipulates that the framework is acquired at a cost.
    CLAIM-755, which the body cites for the two separations, stays
    Proposed and is not a premise. Interpretive. The title is unchanged.
- version: 9
  date: '2026-12-05'
  note: metadata
role: thesis
warrant: interpretive
defeated_if: >-
  The claim says this can happen, so one case without stored work does
  not refute it. It is defeated by an operational failure in every
  witness offered: the acquired organization does not lower the least
  cost of executing the task, retrieval and verification included,
  enough to change what is feasible under the declared per-task budget;
  or the gain is CLAIM-582's improvement of reliability under a fixed
  mechanism rather than a lower least cost; or it is had equally from a
  constraint imposed with no history. It is not defeated by an economic
  failure, lifetime savings that never repay construction and upkeep:
  that defeats only the stronger reading that the investment was
  worthwhile, which the claim does not make. Not defeated by a constraint
  that persists and saves nothing (CLAIM-443), which the claim allows.
  (Rewritten at ChatGPT's reviews of 2026-11-19, forwarded by the owner:
  first to match the claim's quantifier, then to separate operational
  from economic failure.)
tags:
- complex-systems
- information-theory
- learning-theory
- novelty-unchecked
date: '2026-11-19'
line:
- realizability
- learned-structure
- distributed-agency
works:
- atlas
- governance-of-possibility
- cost-structure-of-possibility
- governance-of-becoming
- from-obstruction-to-reorganization
- organizational-origins-of-misalignment
rests_on:
- CLAIM-303
- CLAIM-475
- CLAIM-582
complements:
- CLAIM-478
- CLAIM-443
- CLAIM-675
- CLAIM-352
- CLAIM-576
- CLAIM-755
bears_on:
- QUESTION-095
- QUESTION-392
summary: >-
  The owner's thesis, in A's wording. At U17 of the exchange "Topological
  protection explained" (2026-11-18) the owner called A37's sentence,
  "Selective contraction can expand capabilities when the stabilization of
  some relationships reduces the resources needed to realize valuable
  alternatives, or makes possible new forms of coordinated action", "an
  excellent formalization of something else Nucleation has tried to
  develop: a theory of how constraint can relate to amortization of work,
  and the tradeoff between memory (amortizing a value) and computation
  (rederiving it just in time)". A39 then stated it as "Constraints as
  amortized realizations". The record held the parts: filing moves work
  across time ([CLAIM-303](CLAIM-303.md)), the owner's stored inquiry ([CLAIM-475](CLAIM-475.md)), the
  owner's conjecture that retrieval is amortized computation ([QUESTION-095](../questions.d/QUESTION-095.md)),
  and the limit that an added hard constraint enlarges nothing under a
  fixed mechanism ([CLAIM-582](CLAIM-582.md)). No claim joined constraint, amortization and
  capability.
---
<!-- pattern-ok-file: retired-citations THEORY-2663 — Proposed; the reading of Crafting Interpreters filed with this entry, and the entries it bears on, cited with their standing -->
<!-- pattern-ok-file: retired-citations CLAIM-1693, CLAIM-1694, CLAIM-1740 — Proposed, Rejected or new; entries this filing cites as open -->
<!-- pattern-ok-file: retired-citations CLAIM-755 — Proposed; cited in this filing of 2026-11-19 -->

# CLAIM-761: Stabilized constraints as stored work

## The claim

The owner, at U17 of the exchange "Topological protection explained"
(https://chatgpt.com/share/6afe6dd0-9d78-83ea-9782-f55680665dcf), on A37's
sentence:

> this is an excellent formalization of something else Nucleation has tried to develop: a theory of how constraint can relate to amortization of work, and the tradeoff between memory (amortizing a value) and computation (rederiving it just in time).

A39 §10, "Constraints as amortized realizations — proposed hypothesis":

> A stable constraint may embody a history of costly learning, coordination, or computation. When maintained across repeated use, it can replace future work with cheaper operations, thereby changing which activities are realizable within a given resource budget. This can expand effective capabilities without increasing the system's fundamental degrees of freedom or available physical resources.

## The step from amortization to capability

A39 §1's example: a question costs 12 units to formulate and investigate
from scratch and 3 with an acquired framework. With a per-task budget of
5 the first is out of reach and the second within it. "This is the point
where amortization becomes capability expansion." [CLAIM-303](CLAIM-303.md) prices
amortization by totals, worth it when reuse covers the cost. With a
per-task ceiling the same stored work does something else: it moves a
task across the budget line, whether or not its construction has yet
been repaid (A62 §2). That is [CLAIM-571](CLAIM-571.md)'s point that a threshold is a
peak, not a total.

## Guards it keeps

- **[CLAIM-582](CLAIM-582.md).** An added hard constraint, under a fixed dynamical model,
  cannot enlarge what is reachable or lower the least cost of reaching it.
  A stabilized constraint that does lower the cost has changed the
  mechanism: it supplies cheaper operations (a procedure, an index, a
  framework) and not only a restriction. This claim is about those.
- **[CLAIM-443](CLAIM-443.md).** Persistence is not amortization. A constraint amortizes
  only when keeping and using it costs less than re-solving.
- **Conditions.** The gain depends on construction, retention, retrieval,
  verification and revision costs, on what is later demanded, and on use
  outside the conditions it was formed in (A39 §10, second paragraph). A
  stabilized specification "can make other questions harder" ([CLAIM-475](CLAIM-475.md)),
  and A39 §7 notes that the cost of revision can keep a classification in
  use despite evidence against it. [CLAIM-755](CLAIM-755.md) separates this economic
  separation of time scales from the dynamical one.
- **Which costs bear on what.** Two failures are kept apart. Whether the
  stored work expands what is feasible depends on the cost of using it,
  retrieval and verification included, against the per-task budget, and
  on its upkeep being met so that it is still there. Whether it was worth
  acquiring depends also on its construction cost, its revision cost and
  how often it will be used: [CLAIM-303](CLAIM-303.md)'s break-even. A procedure that
  costs 100 to acquire and cuts a task from 12 to 3 makes the task
  feasible under a budget of 5 whether or not the 100 is ever repaid
  (ChatGPT's example at its second review, forwarded by the owner).

## The stronger reading it invites and does not support

That every emergent organization is such an investment (A39's closing
sentence, "An emergent organization can be understood as a historically
accumulated investment that changes the cost structure of future
possibility", which the owner asked to develop at U18). Some persistent
structure saves no work ([CLAIM-443](CLAIM-443.md), [CASE-116](../cases.d/CASE-116.md)'s unread slow register). That
the expansion is an expansion of freedom: whether newly affordable
operations widen substantive freedom, and for whom, is [CLAIM-352](CLAIM-352.md)'s
question, and A37 itself kept it open.

## Note of 2026-11-22: the separation, applied to three cases

[LEAD-108](../leads.d/LEAD-108.md)'s model keeps feasibility, lifetime cost and who pays apart, as
this claim does, and the three cases show them parting ([CASE-326](../cases.d/CASE-326.md)). A
LEGO bin for a kind held in twenty copies is not needed to meet the
deadline but still pays over ten uses. The cockpit's bugs make final
approach feasible whether or not their lifetime saving is positive.
[CLAIM-891](CLAIM-891.md) adds a third route besides reuse and feasibility: a store
can pay by moving work to a moment when work is cheaper, with total work
unchanged. No status change.

## Note of 2026-11-22: learned scroll parameters as amortized coordination, from the exchange "Explain First Contact RL"
<!-- pattern-ok-file: retired-citations CASE-419, CLAIM-1122, ARG-240 — Proposed or Rejected; filed 2026-11-22 from the exchange "Explain First Contact RL" -->
<!-- pattern-ok-file: retired-citations CLAIM-2040 — Proposed; named in the note of 2026-12-17 -->
<!-- pattern-ok-file: retired-citations CASE-459 — Proposed; K-Tokeniser, named in the note of 2026-12-05 -->

A8 §4 of that exchange reads the parameters an adaptive scroll interface
learns ([CASE-419](../cases.d/CASE-419.md)) through this claim: repeated interaction exposes a
mismatch, the interface learns a mapping, the mapping becomes a stable
constraint, and later interactions are easier "without fresh inference",
"a small piece of **amortized sensorimotor coordination**". A11 §5 says the
same of the cached controller. This is an analogy, so no edge: the claim's
step needs a fixed per-task budget whose feasible set the stored constraint
enlarges, and a scroll interface works without it at any parameter value,
so the reading is of cost lowered, not of capability expanded ([ARG-240](../arguments.d/ARG-240.md), Rejected as support). The
separation of fast loop and slow learning that the analogy rests on is
[CLAIM-1122](CLAIM-1122.md) (A's). No status change.

## Note of 2026-11-26: the exchange "Alignment consequences brainstorm" (ChatGPT, U17–A34)

A34's H3, filed as [CLAIM-1455](CLAIM-1455.md), applies this claim to condensation:
"Condensation that preserves relevant operational and corrective capabilities
can expand the developmental frontier under a fixed resource budget." A
condensed representation is a stabilized constraint in this claim's sense,
replacing the work of reaching a cluster's full justification with a cheaper
operation. Its preservation condition is a way of meeting this claim's
condition on "the costs of ... verifying and revising" the constraint. H3
rests on this claim; this claim does not rest on H3. [LEAD-293](../leads.d/LEAD-293.md) would test
it on one cluster. No status change.

## Note of 2026-11-26: the exchange "Alignment consequences brainstorm" (ChatGPT, U14–A25), "stored consequentiality"

A25 §1 calls the governed record "a concrete realization of Nucleation's account of stored work" in this claim: a rejected hypothesis whose standing changes in the record makes "dependent uses become reviewable", so "some of that significance becomes recoverable at lower cost", which A names "stored consequentiality". As an instance of this claim's thesis it shows the first half only, as [ARG-240](../arguments.d/ARG-240.md) found for another of A's instances: the record lowers the cost of finding what a rejection affects, and names no per-task budget within which the finding was infeasible before. A case where an inquiry could not have traced a retraction's dependants within a fixed budget without the record would be the instance this claim needs; [CASE-086](../cases.d/CASE-086.md) (the retracted finding and its descendants) is the nearest held case. The claim A25 does add is about the rules, not stored work ([CLAIM-1451](CLAIM-1451.md)). An analogy; no edge. The note is the assistant's (Claude, in this session). No status change.

## Note of 2026-12-02: the exchange "Propose Executive Summaries", A21 §2–3

A21 of the exchange "Propose Executive Summaries" (ChatGPT, 2026-11-30),
answering the owner's U10 on why Luria is worth operationalizing, applies
this claim to the record. It cites the claim as Active and gives its 12/3/5
example correctly. Two applications are new.

- **Agent sessions (A21 §2).** Understanding a norm of inquiry "does not
  establish a maintained capacity to satisfy them over thousands of
  entries, hundreds of sessions and changing contexts. Without an
  apparatus, every reasoning session must reconstruct some portion of that
  governance for itself. Luria moves part of this work from transient
  reasoning into persistent organizational structure."
- **Finding what a correction must touch (A21 §3).** "A researcher might
  have enough resources to reconsider five identified downstream claims,
  but not enough resources to reread the entire corpus to discover which
  five claims matter." "It externalizes not just memory, but part of the
  work of reasoning about memory."

The second comes closer than A25's "stored consequentiality" (the note of
2026-11-26) to the instance this claim needs. It names a per-task budget,
enough to reconsider five claims and too little to find them, rather than
only a lower cost. It is still a construction, not a case. No inquiry is
recorded whose budget was set and which failed without the record. [CASE-086](../cases.d/CASE-086.md)
remains the nearest held case. The first application states a premise A
does not supply, that rebuilding governance per session costs more than
keeping the record. This claim's guards ([CLAIM-443](CLAIM-443.md), and the retrieval and
verification costs in its conditions) say that premise needs showing.
Filed from the same exchange, [CLAIM-1596](CLAIM-1596.md) (operationalizing a distinction
frees its use from recalling why), [CLAIM-1609](CLAIM-1609.md) (a grammar amendment can
move the inquiry frontier) and [CLAIM-1595](CLAIM-1595.md) (an organization can learn
while its model stays fixed) rest on this claim. The quotations are A's.
The note is the assistant's (Claude, in this session). No status change.

## Note of 2026-12-02: the exchange "Philosophical Discourse on Care Transfer", A12 §2

A12 §2, on the owner's U7, applies this claim to automation and names it
"the most direct theoretical foundation" ("This claim develops your
observation", which is right: the thesis is the owner's). It gives a
ladder of where the work is realized: "A person repeatedly performs a task"
(individual activity at each occasion); "The person writes instructions"
(activity guided by stored knowledge); "The person trains colleagues"
(distributed learned competence); "The person writes an automation"
("Executable constraints maintained in an artifact"); "The organization
maintains and governs the automation" ("A reproducible sociotechnical
capability"). "The original agent's labor does not simply disappear. Some
of it becomes sedimented into an arrangement capable of realizing a
particular outcome without requiring the original act of judgment on
every occasion." A reads [DP-003](../../docs/design-principles.md#dp-3)'s ladder (prose, convention, mechanism,
guarantee) as the same move for norms, and the claim's capability step
correctly: amortization "can change which activities become possible
within a finite budget".

Bearing: a worked example, A's. It drops this claim's conditions (the
costs of constructing, keeping, retrieving, verifying and revising the
constraint) and its entrenchment clause; the exchange's [CLAIM-1690](CLAIM-1690.md)
(execution transferred without judgment) and [CLAIM-1693](CLAIM-1693.md) (whom the
externalized capability empowers) are where those return. The ladder's
order is asserted, not derived. [CLAIM-1694](CLAIM-1694.md), filed from the same turn,
rests on this claim. No change to this entry is proposed. The note is the
assistant's (Claude, in this session), reporting A's (ChatGPT's) text.

## Note of 2026-12-04: the synthesis on the governance of becoming, and its two turns on configuration and inductive priors

A draws a design principle from this claim. Compile the recurring
regulatory operation, not the assumption that executing it settles the
question that motivated it ([CLAIM-1740](CLAIM-1740.md)). A then asks when a
compiled procedure keeps a product of earlier work while losing the
intelligence that produced it ([QUESTION-572](../questions.d/QUESTION-572.md)).

## Note of 2026-12-05: the exchange "Universal Memory Schema Argument", A3 §5 and A5 §4.2

Two passages of the exchange "Universal Memory Schema Argument" (ChatGPT,
2026-12-05) give outside instances of this claim.

A5 §4.2 gives K-Tokeniser ([CASE-459](../cases.d/CASE-459.md), filed from it). On A's report,
clinical ontologies are built into a tokenizer's vocabulary and the
initial embeddings of its new tokens, and less training data is then
needed to match a baseline. A: "Organizational work performed by human
experts is incorporated into the representation, reducing the amount of
task-specific learning subsequently required." Its caveat matters here:
"This is not learning from nothing. The prior domain knowledge and
embedding initialization are themselves inputs to the adaptation
process." So the case is stored work made by others and moved to where it
replaces later learning. This claim's guards apply: the expansion is
conditional on the costs of constructing the stored work, and here those
were paid by the ontologies' makers.

A3 §5 names two older antecedents, both unread here. The first is chunking
in Soar (Laird, Rosenbloom and Newell, 1986): "Soar's chunking mechanism
retains the results of problem-solving activity for subsequent use. Its
learned chunks function as reusable productions, and the learning occurs
incrementally during problem-solving." The second is DreamCoder (Ellis and
colleagues): it "learns a library of reusable program components and a
neural search policy. The library and search policy iteratively improve
one another", and it "learns new abstractions that extend the language in
which subsequent programs are expressed". A calls Soar "strikingly close to
Nucleation's conception of memory as retained organizational work". That
phrase is A's, not the record's; the record's nearest entries are this
claim and [CLAIM-475](CLAIM-475.md)'s stored specification. Soar is this claim's
amortization inside one problem solver. DreamCoder adds what this claim
does not state: the stored work changes the language later work is
expressed in, as well as what that work costs. Neither is a reading yet;
both would be grounds once read. No change proposed. The note is the
assistant's (Claude, in this session); adopting it is the owner's call.

## Note of 2026-12-09: the exchange "Paper Neighborhood Overview", A10 §4 and §8

A10 §4 of the exchange "Paper Neighborhood Overview" (ChatGPT,
2026-12-09) reports Chen, Papadimitriou and Peng, "Memory Bounds for
Continual Learning" (FOCS 2022, arXiv 2204.10830, unread here): "worst-case
memory requirements grow at least linearly with the number of tasks, even
when improper learning is permitted". A calls it "a particularly important
qualification of the stored-work thesis. A system cannot necessarily
consolidate an indefinitely growing repertoire into a bounded
representation while preserving all prior competences."

That overstates its bearing on this claim. This claim does not say a
growing repertoire fits in bounded memory; its guards make the gain depend
on construction, retention, retrieval, verification and revision costs.
The bound marks a limit of scope: where tasks lack the structure A says
decides it ("Whether it can depends on structural relations among the
tasks"), stored work for every past task must grow with the tasks. Once
read, the work would be a reading that `bounds` this claim, not one that
it `denies`.

A10 §8 adds two works on how stored work forms, both unread here. On
Wong, Ellis, Tenenbaum and Andreas (ICML 2021): "an interaction may
transmit more than a solution. It may change the recipient's future
search space." On Palmarini and colleagues (ICML 2024): "The authors
distinguish the reduction of search breadth through amortized knowledge
from the reduction of search depth through reusable abstractions." The
second split is a finer cut of this claim's "cheaper operations" than the
claim makes. No change proposed. The note is the assistant's (Claude, in
this session), reporting A's (ChatGPT's) text.

## Note of 2026-12-13: Nystrom, Crafting Interpreters, read

Crafting Interpreters ([LIT-4172](../literature.d/LIT-4172.md), [NOTE-2566](../notes.d/NOTE-2566.md)) is a working
instance, so [THEORY-2663](../theory.d/THEORY-2663.md) `corroborates` this claim. jlox's resolver
computes each local's scope distance once instead of re-resolving it on
every evaluation; clox assigns slots at compile time ("One of the biggest
hammers in the optimizer's toolbox is pulling work forward into the
compiler"), copies inherited methods down at declaration, and fuses
property access and call into one instruction. Each carries the costs the
claim's guards name: the resolver and interpreter must be kept in step (a
verifying cost the author paid in bugs), copy-down is valid only while
classes stay closed (a revising cost), and superinstructions are limited by
the opcode space.

## Note of 2026-12-17: the ladder's direction of travel, relayed from simple-substrate

The note of [DP-3](../../docs/design-principles.md#dp-3)'s ladder above found its order asserted, not derived.
[CLAIM-2040](CLAIM-2040.md) takes the order as given and argues the direction: a norm
can sit too high as well as too low, repeated workaround is the signal to
come down as repeated correction is the signal to climb, and coming down
needs grounds because weakening a constraint is what an optimizer has
reason to want ([CLAIM-1598](CLAIM-1598.md)). [CASE-508](../cases.d/CASE-508.md) is one record's descent. No
change to this entry is proposed. The note is the assistant's (Claude, in
this session).
