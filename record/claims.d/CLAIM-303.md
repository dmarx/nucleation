---
number: 303
status: Active
formerly:
- CLAIM-tmpygqjz
title: 'Filing is worth it only when reuse covers cost'
statement: >-
  Filing an argument moves work across time: it is paid for now, in filing,
  indexing, tracking dependencies and checking it is still current, against
  reconstruction later, so it is worth its cost only when expected reuse
  covers it, and where reuse can be forecast, recurrence is evidence of
  reuse, not the criterion
version: 7
history:
- version: 2
  date: '2026-11-18'
  note: >-
    CLAIM-308's objection conceded and written in (ADR-059), at the status
    review of 2026-11-18, at the status review's ruling (the owner
    delegated these rulings; ADR-057), when CLAIM-308 went Active. Where
    reuse cannot be forecast, CLAIM-308's break-even rule, a function of
    past recurrences weighted by reconstruction cost, is within
    2 − (c_a + u)/c_r of the hindsight optimum, and no deterministic rule
    without foresight guarantees materially better; recurrence so
    weighted is then the criterion. The last clause is restricted to reuse
    that can be forecast, the first of the two answers CLAIM-308 offered
    it, and "What it does not say" says so. Version 1's title read:
    'Filing an argument moves work across time: it is paid for now, in
    filing, indexing, tracking dependencies and checking it is still
    current, against reconstruction later, so it is worth its cost only
    when expected reuse covers it, and recurrence is evidence of reuse,
    not the criterion'. The status stays Proposed.
- version: 3
  date: '2026-11-18'
  note: >-
    Promoted at the status review's ruling (the owner delegated these
    rulings; ADR-057). Its grounds, THEORY-386 and THEORY-389, are
    Active; its one objection, CLAIM-308, is conceded and written in
    (version 2). Nothing meets its defeated_if: CLAIM-308 makes
    recurrence weighted by reconstruction cost the criterion only where
    reuse cannot be forecast, which the title now excepts, and it does
    not show the second-occurrence rule filing as well as any rule using
    cost estimates; CLAIM-630 shows the two parting once filing costs
    twice a reconstruction's overpayment. QUESTION-098 moves from
    answers to bears_on: as narrowed, the claim answers only where
    reuse can be forecast, as CLAIM-308 answers only where it cannot,
    and the question asks what the second-occurrence rule approximates
    and when it fails. Interpretive. The title is unchanged.
- version: 4
  date: '2026-11-18'
  note: >-
    Answers QUESTION-489, the part of QUESTION-098 split off
    under ADR-049 at the status review's ruling (the owner delegated
    these rulings): when a structure is worth filing, staleness set
    aside, under fixed known costs. It keeps bears_on QUESTION-098 for
    the open remainder.
- version: 5
  date: '2026-11-19'
  note: >-
    Joins the work cost-structure-of-possibility (ADR-106), the
    owner's manuscript from the exchange "Topological protection
    explained": A43 §3.1 states its proposition in general form, with
    §3.3 the costs of keeping. No other change.
- version: 6
  date: '2026-11-25'
  note: >-
    Joins the work luria-beyond-software (ADR-145): Article 2 of A45
    in the exchange "Hyper article interpretation" states its proposition
    without citing it, in §7. No other change.
- version: 7
  date: '2026-11-26'
  note: >-
    A dated note: the exchange 'Alignment consequences brainstorm' (ChatGPT,
    2026-11-26), A27 §§1, 4 and 7 (see the note). No other change.
role: thesis
warrant: interpretive
defeated_if: >-
  A record in which the second-occurrence rule is shown to file at least as well
  as any rule using estimates of reconstruction cost and staleness, so that recurrence
  is the criterion and not merely evidence for it. Or an accounting of the record's
  own filings in which upkeep and stale reuse are negligible, so that only the reuse
  count matters.
tags:
- design-rationale
- epistemology
date: '2026-10-15'
line: nucleating-argument
works:
- luria-beyond-software
- cost-structure-of-possibility
- governance-of-becoming
- from-obstruction-to-reorganization
- organizational-origins-of-misalignment
answers:
- QUESTION-489
bears_on:
- QUESTION-098
complements:
- CLAIM-185
- CLAIM-182
grounds:
- THEORY-386
- THEORY-389
summary: >-
  A11, at the owner's request for "content to the effect of computation-storage
  tradeoffs". A11's four expenditures (materialization, indexing, dependency tracking,
  refresh) and its break-even condition. The arithmetic is trivial. The thesis is
  about the record: that its second-occurrence rule ([ADR-032](../decisions.d/ADR-032.md)) and the nucleation
  threshold of [CLAIM-185](CLAIM-185.md) are approximations to this trade, and can fail in both
  directions.
---
<!-- inactive-ok-file: ADR-145 CLAIM-1065 CLAIM-1117 CLAIM-1672 CLAIM-630 CLAIM-1829 QUESTION-489 TERM-218 THEORY-2432 — Proposed, Rejected or new; entries this filing cites as open -->
<!-- inactive-ok-file: THEORY-2023 — Proposed; cited in this filing of 2026-11-19 -->
<!-- inactive-ok-file: CLAIM-603 CLAIM-731 — Proposed; cited in this filing of 2026-11-19 -->
<!-- inactive-ok-file: CLAIM-182 CLAIM-185 — Proposed; open claims and accounts cited as open, nothing here rests on their being settled -->

# CLAIM-303: Filing is worth it only when reuse covers cost

## The claim

A11: "Memory does not merely preserve information. It allocates work
across time. Filing an argument performs computation now to avoid
uncertain future reconstruction; indexing makes the result accessible;
dependency tracking makes it revisable; verification manages the risk of
reusing stale conclusions."

For a fixed workload: upfront cost F, reconstruction c_r per use, access
and verification c_a per use, upkeep u per use, n uses. Filing is cheaper
when F + n(c_a + u) < n·c_r, that is, when c_r > c_a + u and
n > F/(c_r − c_a − u). [CASE-088](../cases.d/CASE-088.md) works one case. A11 added the term that makes
this more than caching: "the cost of incorrectly reusing an obsolete
argument may exceed the cost of recomputing it", and "persistence can
preserve errors as efficiently as valid discoveries."

## What it bears on

[ADR-032](../decisions.d/ADR-032.md) files a thing the second time it turns up, as a throttle on
capture by agents. A11 reads recurrence as evidence of reuse: "But
frequency alone is not a sufficient filing rule: a rare,
expensive-to-reconstruct argument might deserve persistence more than an
often-repeated trivial observation." [CLAIM-185](CLAIM-185.md) calls the threshold
"whatever makes a structure persist"; this says what makes persisting
worth it. [CLAIM-182](CLAIM-182.md) is not touched: A11's null case, an argument filed for
20 units that never recurs, is an anchor that works and does not pay.

## What it does not say

- Not that the record's filing pays off. A11: "I would keep that last
  statement as a proposed economic account of nucleation, not an
  established explanation of how this particular repository performs."
- Not that recurrence is only evidence where reuse cannot be forecast.
  There [CLAIM-308](CLAIM-308.md)'s break-even rule, which files once the reconstruction
  overpaid so far would pass the cost of filing, is within
  2 − (c_a + u)/c_r of the hindsight optimum on every sequence of uses,
  and recurrence weighted by reconstruction cost is the criterion.
  [CLAIM-308](CLAIM-308.md)'s objection is conceded, and the title's last clause is
  restricted to reuse that can be forecast.
- Not that saved effort is better reasoning. A filed answer to an
  objection can be wrong, and can stop being right.

## Note of 2026-11-19: the exchange "Topological protection explained"

Two qualifications, both A's. (a) Deadline feasibility. This claim's break-even prices total work. With a per-task budget, stored work can move a task across the budget line before it has repaid its cost: "A learned capability can be operationally enabling before it has economically repaid its acquisition cost" (A62 §2; A39 §1 gives 12 units fresh against 3 with a framework, at a budget of 5). That is [CLAIM-571](CLAIM-571.md)'s point that a peak, not a total, can bind. It is filed in [CLAIM-761](CLAIM-761.md), which rests on this claim.

(b) Across agents. A fall in one party's operating cost may be work transferred, to past training, to maintenance or to other agents, not work saved. A62 §9 separates "work saved", "work transferred" and "valuable capability expanded", with a bureaucracy cheap for administrators because claimants do the work of fitting its categories; A41 §9 adds a recommender cheap for viewers that burdens creators "to remain legible to its classifications". This claim's accounting is one agent's. Neighbours: [CLAIM-060](CLAIM-060.md), [CLAIM-603](CLAIM-603.md), [CLAIM-676](CLAIM-676.md), [CLAIM-731](CLAIM-731.md). It is not filed as a claim, being close to definitional; the owner may want it.

No status change.

## Note of 2026-11-19: readings for the exchange "Topological protection explained"

Lu and Kankanhalli ([THEORY-2023](../theory.d/THEORY-2023.md)), read, apply this claim's criterion to test-time-trained skills and learn it: a skill pays adaptation compute now and is kept when expected reuse covers it, and of 100 reuses of earlier skills 61 helped and 1 harmed. Under a compute penalty the policy builds fewer costly skills without loss of utility. That supports the claim, for parameter skills, with an independent measured case. It leaves the defeat condition about the second-occurrence rule untouched, and the paper prices neither upkeep nor a stale skill.

No status change.

## Note of 2026-11-19: Howard and Ruder, read
An analogy ([NOTE-2141](../notes.d/NOTE-2141.md)): Howard and Ruder's pretraining "only needs to be performed once" and serves many tasks, stored work repaid by reuse, though they do no accounting.

## Note of 2026-11-22: a general model this claim is a case of
<!-- inactive-ok-file: CLAIM-891 — new; filed by LEAD-108's run of 2026-11-22 -->

[LEAD-108](../leads.d/LEAD-108.md)'s cost model ([CASE-326](../cases.d/CASE-326.md)) reduces to this claim's inequality,
and to [CASE-088](../cases.d/CASE-088.md)'s 45 against 34, when predictability is 1, staleness,
erosion and spill are 0, work has one price throughout and one party pays.
Each of those, at illustrative values, can take [CASE-088](../cases.d/CASE-088.md)'s saving to
nothing, and whose costs count decides its sign ([CLAIM-891](CLAIM-891.md)). No status
change.

## Note of 2026-11-23: the work transferred to claimants, filed

The point in (b) of the note of 2026-11-19, a bureaucracy cheap for
administrators because claimants do the work of fitting its categories,
left unfiled as close to definitional, came back at A56 §4 of the exchange
"Explain First Contact RL" (2026-11-23) with content of its own: who must
pay to make a proposal legible steers which questions an institution
pursues. It is filed as [CLAIM-1117](CLAIM-1117.md), in A's voice, on the owner's U29
([CLAIM-1065](CLAIM-1065.md)). No status change. The note is the assistant's (Claude, in
this session); adopting it is the owner's call.

## Note of 2026-11-24: the exchange 'Memes, Contracts, and Systemic Normativity', A34 §7, a miscitation

A34 §7 gives an amortization condition for automating a manual recovery,
F + TU + nρ < nc (construction F, upkeep U per period over T periods, ρ
per automated invocation against c per manual one), and says: "This is
directly captured by Nucleation's CLAIM-303, [CLAIM-569](CLAIM-569.md) and [CLAIM-761](CLAIM-761.md)." The
condition has this claim's form, work paid now against work saved later,
but this claim is about filing an argument in the record, not about
automation; [CLAIM-569](CLAIM-569.md) (construction, maintenance and transition costs)
and [CLAIM-761](CLAIM-761.md) (a stabilized constraint as stored work) are the entries
that state it in general. "Directly captured" overstates this claim's
scope. A34's next sentences, that automation "can also introduce new
dependencies, obscure underlying failure mechanisms and reduce human
recovery competence", are the costs the note of 2026-11-22 on this claim
lists as staleness, erosion and spill. No status change. The wording of this note is the assistant's (Claude, in this session), reporting A's (ChatGPT's) text; adopting what it reports is the owner's call.

## Note of 2026-11-26: the exchange "Alignment consequences brainstorm" (ChatGPT, U15–A27), from admission to availability
<!-- inactive-ok-file: CLAIM-1403 ARG-262 CLAIM-1440 CLAIM-314 — Proposed; filed from the same exchange on 2026-11-26, and a held claim -->

A27 §1 cites this claim first among the entries that "are almost directly specifications" for controlled forgetting: "Retention should be evaluated against expected reconstruction and ongoing maintenance costs." A27 §7 extends it into a cost for each availability tier, adding the attention an entry costs where it is not needed, the loss when it cannot be recovered in time, and the cost of moving it ([CLAIM-1403](CLAIM-1403.md), which rests here). [ARG-262](../arguments.d/ARG-262.md) supports the extension with one narrowing: this claim prices one entry at a time, and the attention term is not additive over entries ([CLAIM-314](CLAIM-314.md)), so the extended rule has to be stated over the set kept in easy reach. The owner's U15 ([CLAIM-1440](CLAIM-1440.md)) is the case this claim does not cover: what it prices is filing, and an entry once filed is never priced again. The note is the assistant's (Claude, in this session). No status change.

## Note of 2026-12-02: the exchange "Philosophical Discourse on Care Transfer", A5 §4

A5 §4 of the exchange "Philosophical Discourse on Care Transfer" (ChatGPT, 2026-12-02), at the owner's U3, sets an ethical account of documentation beside the instrumental one this claim states: "Documentation is ordinarily justified on instrumental grounds", and the ethical account "explains why documentation can remain obligatory even when its immediate economic benefit is uncertain." Its table pairs, for instance, "Documentation reduces key-person dependency" with "Others should not be unnecessarily dependent upon one's continued presence". It also moves the standard: "The relevant question is not simply whether a record exists, but whether the record adequately equips others to exercise judgment."

The two meet at this claim's criterion. Here filing is worth it "only when expected reuse covers" its cost, a cost to whoever files and a saving to whoever reconstructs. On A's account ([CLAIM-1672](CLAIM-1672.md)) part of what is weighed is owed, not merely saved, and the reconstruction burden falls on others ([TERM-218](../terms.d/TERM-218.md)), so filing can be required where expected reuse does not cover cost. A says the ethical account "does not displace the instrumental one"; it does not say how the two are weighed when they disagree. A scope note on this claim, that it prices filing for the record's own reuse and not what is owed to others, would settle the tension; that waits on the owner. The note is the assistant's (Claude, in this session). No status change.

## Note of 2026-12-04: readings from the exchange on developmental active learning

Russell and Wefald's value of computation ([THEORY-2432](../theory.d/THEORY-2432.md)) defers what
this claim prices: work whose value lies in later reuse, "utility over
lifetimes". The exchange's claim that a lemma or notation is valued for
reorganizing later computation ([CLAIM-1829](CLAIM-1829.md)) is this claim's case
applied to computation.

## Note of 2026-12-05: the exchange "Universal Memory Schema Argument", A5 §10

A5 §10 of the exchange "Universal Memory Schema Argument" (ChatGPT,
2026-12-05) restates this claim for a new representational primitive, a
token or a schema category: with a one-time cost A, upkeep m per use and
saving s per use, the net benefit after n uses is G(n) = n(s − m) − A, and
where s > m the break-even is n* = A/(s − m). A's reading: "This
elementary model explains why recurrence can motivate consolidation
without being a sufficient criterion for it", and "The actual criterion
concerns the consequences of retaining the organization, not merely the
frequency with which its constituents co-occur." That is this claim's
"recurrence is evidence of reuse, not the criterion", nearly word for word.

A's model has a limit A does not notice. A adds: "A rarely used primitive
can justify substantial organizational investment if its use enables an
otherwise unrealizable activity." The linear model cannot represent that
case. A primitive that enables an activity has no finite per-use saving s,
since without it the activity is not performed at any cost within the
budget, so n* says nothing about it. [CLAIM-761](CLAIM-761.md) (Active) already keeps the
two apart: whether stored work makes a task feasible depends on its cost of
use against the per-task budget, and whether it was worth acquiring is this
claim's break-even. A procedure "makes the task feasible under a budget of
5 whether or not the 100 is ever repaid". A's example belongs to
[CLAIM-761](CLAIM-761.md)'s first question, not to this claim. No change proposed. The note
is the assistant's (Claude, in this session); adopting it is the owner's
call.
