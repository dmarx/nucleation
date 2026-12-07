---
number: 359
status: Active
formerly:
- CLAIM-tmpp9ox0
title: 'Capture robustness lies in authority processes'
statement: >-
  A self-governing organization's robustness to compromised constituents is
  a property of the processes that allocate, audit and revise authority, not
  only of its constraints on harmful acts; safeguards against capture can
  also restrict the disagreement and revision that self-governance needs,
  and where they do security and self-governance trade off, while others,
  such as audits independent of the audited that protect dissent, serve
  both, so the two are distinct achievements and not opposed ones
version: 6
history:
- version: 2
  date: '2026-10-29'
  note: >-
    Promoted by the fifteenth status review (ADR-057), at the status
    review's ruling (the owner delegated these rulings). Its premises
    CLAIM-282 and CLAIM-025 are Active, it has no objection, and
    nothing in the record meets its defeat condition; the readings of
    2026-10-29 (NOTE-1356, NOTE-1371) bear out both halves. CLAIM-281
    moves from rests_on to complements: the claim uses only its first
    clause, which CLAIM-281's note of 2026-10-29 says holds by
    construction, and not its contested clause on factions; the
    example of a safeguard that serves both is carried by CLAIM-342,
    Active. THEORY-135 and THEORY-141 move from grounds to
    corroborated_by (ADR-058): the body cites them as a biological
    precedent, and the claim's steps stand on its premises. The claim
    is unchanged.
- version: 3
  date: '2026-11-04'
  note: >-
    Vocabulary only, under ADR-070: "endorse" in TERM-053's sense now
    reads conferral (TERM-103) or grant (TERM-101). The
    content is unchanged.
- version: 4
  date: '2026-11-11'
  note: >-
    A dated note added: the notes of 2026-10-29 that end "stays
    Proposed" were written the day the fifteenth status review
    promoted the claim, and it is Active. Reported by the synthesis
    review of 2026-11-11 (seventh round). No other change.
- version: 5
  date: '2026-11-23'
  note: >-
    A dated note added: LEAD-180's run of CASE-108, which
    illustrates the claim. The claim is unchanged.
- version: 6
  date: '2026-11-28'
  note: >-
    Dated note of 2026-11-28 from the exchange "Hyper Palatable Foods Explained" (ChatGPT, 2026-11-28), U9–A14. No other change.
role: thesis
warrant: interpretive
defeated_if: >-
  A showing that safeguards against capture of the authority-allocating
  and auditing processes never restrict an organization's capacity for
  legitimate disagreement and revision, across attacks, honest dissent
  and changes that make current policy obsolete, so that the adverse
  case does not occur; or that robustness to compromised constituents is
  fully explained by fault tolerance against a fixed specification of
  correct behaviour, so that the processes which revise the
  specification never need protecting. Not defeated by safeguards that
  improve both security and self-governance, which the claim says
  exist.
tags:
- self-governance
- society-and-governance
- agency
date: '2026-10-18'
line:
- distributed-agency
- will-organization
works:
- governance-of-becoming
- from-obstruction-to-reorganization
rests_on:
- CLAIM-282
- CLAIM-025
complements:
- CLAIM-276
- CLAIM-342
- CLAIM-404
- CLAIM-410
- CLAIM-445
- CLAIM-281
summary: >-
  The owner's question, U41 of the exchange of 2026-10-17: "is literature
  on organizational robustness to insider threats potentially useful to
  us?" A41's answer, condensed: an insider can aim at the organization's
  future allocation of authority rather than at the present decision, so
  robustness must protect the processes that allocate, audit and revise
  authority, and the same protection can silence the opposition that
  corrects the organization, though some safeguards protect both. Insider threats and internal opposition can
  look alike. The sharp edge: Byzantine fault tolerance protects a fixed
  specification; this claim is about protecting the capacity to change it,
  which no protocol of that kind supplies.
---
<!-- inactive-ok-file: TERM-053 — Superseded by ADR-070 (conferral, TERM-103; grant, TERM-101); cited as the term of its time -->

<!-- inactive-ok-file: CLAIM-276 CLAIM-281 THEORY-135 THEORY-141 — Proposed; claims this one complements and cites, and readings that corroborate it, nothing here rests on them -->
<!-- inactive-ok-file: LIT-1206 LIT-1216 — Deferred; skimmed on 2026-10-29 and cited in the note of that date for the parts read, nothing here rests on them -->
<!-- inactive-ok-file: LIT-1823 — Unfetched since 2026-10-29; Edmondson 1996, cited in the note of that date as not read, nothing here rests on it -->

# CLAIM-359: Capture robustness lies in authority processes

## The claim

The owner, at U41: "is literature on organizational robustness to insider
threats potentially useful to us?"

A41 framed the problem: "how can an organization grant its constituent
processes enough authority to function, learn, and govern themselves
without becoming vulnerable to the misuse of that authority?" And its
converse: "how can an organization protect itself against harmful internal
activity without suppressing the disagreement, experimentation, and
self-transformation on which its continued adaptability depends?"

Three steps make the claim.

1. **The target is the allocation of authority.** With grant-based
   authority w = (1 − η)b + ηEᵀw, an insider who can move relations in E,
   the evidence of competence, or the authorization rules need not
   sabotage the current decision. "It could instead increase its future
   authority." [CLAIM-282](CLAIM-282.md) shows why forbidding self-grants does not
   stop this: reciprocal and cyclic grants recycle authority, and an
   operator "can change its authority by changing what others endorse".
   A41 separates "**Adversarial authority capture**" from "**Endogenous
   authority capture**", the second being [CLAIM-277](CLAIM-277.md)'s loop that "entrenches
   whatever gained influence early". The mechanisms overlap and the
   explanations differ.
2. **So robustness lives in the governing processes.** A41's reading of
   security controls as will-organization relations: least privilege as
   bounded jurisdiction, separation of duties, revocable authorization as
   suspension, independent audit ("Prevent the actor being evaluated from
   controlling all the evidence of its competence"), distributed approval,
   incident recovery. Role-indexed granting ([CLAIM-281](CLAIM-281.md)) is how a
   process can be trusted as a critic without control over policy. And
   because an operative regime, the governing organization among regimes
   and the capacity to transform it fail separately ([CLAIM-025](CLAIM-025.md)), recovery
   has two levels. A41: "Removing a compromised process may restore
   immediate functioning while leaving the organization unable to change
   the governance arrangement that enabled the compromise."
3. **The protection costs revision.** "An organization whose constituent
   processes cannot influence or revise their governance may be secure
   against certain attacks while losing the endogenous adaptability that
   made it interesting as a self-governing system. Security and
   self-governance therefore cannot simply be identified." A41's four goods,
   integrity, availability, adaptive capacity and constituent protection,
   "are not automatically aligned".

## Insider threat and internal opposition

A41: "**A resilient organization may need to protect the capacity to
challenge its own governing processes, not merely protect the governing
processes from challenge.**" It distinguishes "**insider threats**" from
"**internal opposition**": "They can look superficially similar—both may
challenge established authority—but one may seek to subvert legitimate
constraints while the other may be exercising an essential corrective
function." And: "Whether a challenge is legitimate is a substantive
question, not something determined simply by alignment with the
organization's current leadership."

The empirical anchor A41 gave for the cost side is Edmondson (1999): across
51 work teams, psychological safety went with team learning behaviour. A
safeguard that treats dissent as suspect would cut that. In the record's
terms this is [CLAIM-276](CLAIM-276.md): a population can raise the coherence of a shared
interpretation while lowering its fidelity to evidence and the plurality of
live alternatives. A41's federated-learning row is the same: a "Distributed
but valid minority signal" is a "Productive difference that should not
automatically be suppressed", and a crude defense "might suppress those
updates as suspicious".

## The limit of fault tolerance

Castro and Liskov (1999) keep a replicated service correct despite some
arbitrarily faulty replicas. A41: "A Byzantine protocol generally takes the
specification of correct behavior as given. It does not decide whether the
specification is justified, whether it should change, or how dissenting
constituents should participate in changing it." "**Nucleation's distinctive
problem is robustness of governance itself**". Fault tolerance is the case
where the trade-off vanishes, because nothing is to be revised.

A41's formal version keeps the record's ordinal machinery. For a declared
class A_f of insider behaviours and admissible non-anticipating policies Π,
K_f^rob(O) = {S ⊆ D₀ : ∃π ∈ Π ∀a ∈ A_f, Y(O, π, a) ∈ ⋂_{i∈S} A_i}. "The
quantifier order matters": one policy must work against every attack in the
class. If A_f contains the no-attack behaviour, K_f^rob is contained in the
ordinary compatibility complex ([CLAIM-347](CLAIM-347.md)), and the gap between them is
what compromise costs. A41's questions follow: which relations are single
points of failure, "especially authority over auditing, evaluation, or
governance revision", and whether robustness itself shrinks the complex.

## The biological precedent

The record's evolutionary readings put a higher-level unit's stability in
policing processes, not in the constituents' good behaviour. A new
collective succeeds only if higher-level selection trumps lower-level
selection, "usually through policing or aligned interests" ([THEORY-141](../theory.d/THEORY-141.md)), and
complex multicellularity can be read as "a system for detecting and
suppressing cheaters" ([THEORY-135](../theory.d/THEORY-135.md)). What the claim adds is the second half:
an organization that also revises its own governance must protect the
revising processes, and a policing strong enough to stop every cheater can
stop legitimate change too.

The case is [CASE-108](../cases.d/CASE-108.md), A41's proposed study.

## What it does not say

- It does not say every challenge to governance is legitimate, or that
  maximal openness is safe. A42 on the same design: "The prediction is not
  that maximal openness wins."
- It does not give a criterion that tells insider threat from internal
  opposition. A41 says the question is substantive; [QUESTION-087](../questions.d/QUESTION-087.md) asks
  whether any standard internal to the organization could answer it.
- It does not say security competes with autonomy in general. The
  owner's review of the filing narrowed the first wording, which said the
  two trade off: what the discussion supports is that some safeguards
  suppress legitimate revision, not that every safeguard costs autonomy.
  Some serve both. An audit run by processes independent of those it
  audits ([CLAIM-342](CLAIM-342.md)), or a role that can criticise without controlling
  ([CLAIM-281](CLAIM-281.md)), protects the organization from capture and protects
  dissent from the governing processes at once. Which a safeguard is
  depends on its mechanism, not on security as such.
- It does not say the adverse trade-off is fixed. Role-limited and
  revisable safeguards may move it.
- It does not say organizational stability makes current commitments
  legitimate. A41's proposed claim ends: "without assuming that
  organizational stability establishes the legitimacy of its current
  commitments" ([CLAIM-060](CLAIM-060.md)).

## Note of 2026-10-29: the security works A41 named, read

Two of the works behind A41's reading are now read in full and two in
part. They bear out the first half of the claim, and the second half, the
cost to disagreement, appears in them only from the practitioners' side.

- **Castro and Liskov**, [LIT-1217](../literature.d/LIT-1217.md) ([NOTE-1356](../notes.d/NOTE-1356.md)). The paper states the
  limit A41 gave it: correct behaviour is "follow the algorithm in
  Section 4", and the protocol guarantees that operations are applied
  consistently, not that they are good; a faulty client "can write garbage
  data to some shared file" and is checked only by access control (§3).
  It adds two points this claim can use. The fault bound means nothing
  unless failures are independent, and independence has to be built ("a
  different administrator" per replica). And the design refuses to exclude
  suspected members, because exclusion on suspicion is itself an attack
  surface: an attacker who can make correct replicas look slow "until they
  are tagged as faulty" wins (§1, §8). That is this claim's point that
  safeguards against capture can themselves be captured, made in 1999 for
  replicas.
- **Zero trust**, [LIT-1226](../literature.d/LIT-1226.md) ([NOTE-1371](../notes.d/NOTE-1371.md)). It assumes no subject or
  device is sound, and then trusts the policy engine and administrator
  absolutely; its only answer to their subversion is that they "must be
  properly configured and monitored, and any configuration changes must be
  logged and subject to audit" (§5.1). Zero trust relocates trust to the
  process that allocates authority and makes that process the target,
  which is step 2 above. Its contextual trust algorithms treat an unusual
  but legitimate act as suspect, and its remedy is a tuning phase and
  lenient reporting-only operation (§§3.3.1, 7.3.6): the claim's cost to
  disagreement in operational form.
- **SP 800-53**, [LIT-1206](../literature.d/LIT-1206.md), skimmed ([NOTE-1375](../notes.d/NOTE-1375.md)), about a tenth read.
  Its controls locate robustness in who may act, audit and change the
  configuration, and require that the auditor not be the access
  administrator. They name collusion as what they do not stop, with
  rotation, a further allocation process, as the remedy. The parts read
  state no cost to disagreement or self-revision; the only costs they
  mention are availability and privacy.
- **The SEI insider-threat guide**, [LIT-1216](../literature.d/LIT-1216.md), skimmed ([NOTE-1355](../notes.d/NOTE-1355.md)). Its
  separation-of-duties case is a failure by collusion: four insiders split
  the steps the separation was meant to keep apart. Its Best Practice 21
  reports concern that negative controls infringe rights, inhibit
  productivity, undermine trust and lose good staff, a version of the
  trade-off from the practitioners' side. It never treats dissent as a
  value to protect, and a repository of convicted cases cannot contain a
  challenge that was legitimate.

The claim is unchanged and stays Proposed.

## Note of 2026-10-29: Edmondson, read

Edmondson 1999, [LIT-1220](../literature.d/LIT-1220.md), A41's empirical anchor for the cost side, is
now read ([NOTE-1404](../notes.d/NOTE-1404.md)). The body's report of it is right: across 51
work teams, a shared belief that the team is safe for interpersonal risk
taking went with the team's learning behaviour, by members' and outside
observers' ratings, and through it with performance as the team's
internal customers judged it. Its limits bear on how the claim uses it.

- **One company, cross-sectional.** All 51 teams are in one manufacturer,
  not chosen to be representative, and no causal order is shown.
- **No adversarial members.** The teams are cooperative. The paper says
  nothing about compromised or adversarial members, or about safeguards
  against them. Its nearest case to the claim's restriction of
  disagreement is a product-development team whose members did not
  question a goal "for fear of sanction by management".

So it is evidence that protecting members' willingness to speak goes with
learning. That a safeguard treating dissent as suspect would cut learning
is the claim's inference from it, not something the paper tests, and it
gives no evidence on what protecting dissent costs or how it fares under
compromise. The claim is unchanged and stays Proposed.

## Note of 2026-10-29: Edmondson 1996, located and not fetched

Edmondson's 1996 paper on the detection and correction of drug errors,
[LIT-1823](../literature.d/LIT-1823.md), is registered and Unfetched: an author's upload is located
and could not be fetched. By the triage's account and later citations of
it, it is where she found that the units with more recorded drug errors
were the ones whose climate made errors safe to report, so that a punitive
climate shows up as fewer reported errors rather than fewer errors. That
is unverified here. If the reading bears it out, it is the nearest
observation the record can reach of a control suppressing disclosure,
which bears on the step the note on Edmondson 1999 calls the claim's own
inference. The claim stays Proposed.

## Note of 2026-11-11: Active, not Proposed

The three notes of 2026-10-29 above end by saying the claim stays
Proposed. They were written on the day the fifteenth status review
promoted it (version 2), and are of their time: the claim is Active.

## Note of 2026-11-23: both halves, in a run of the design
<!-- inactive-ok-block: CLAIM-1091 CLAIM-1018 — new; filed by the lead run of 2026-11-23 -->

[CASE-415](../cases.d/CASE-415.md) runs [CASE-108](../cases.d/CASE-108.md). Both halves appear. A safeguard serving both:
role-limited audit by evaluators with evidence of their own, judging
only where they hold it, cut attack success to about 0 and raised the
minority's capability from 0.27 to 0.92 ([CLAIM-1007](CLAIM-1007.md)). Safeguards that trade
off: reputation by validation against the majority's prior stopped the
overt attack and left the dissenters where they were, and with
evaluators compromised it suppressed them (0.06 of parity). The
trade-off moved only with evidence independent of the proposals ([CLAIM-1194](CLAIM-1194.md)),
and compromise of that evidence relocated it ([CLAIM-1077](CLAIM-1077.md)). Whether the
adaptive arm moved it under compromise is filed as two readings, [CLAIM-1091](CLAIM-1091.md)
and [CLAIM-1018](CLAIM-1018.md). Nothing meets the defeat condition. The claim is unchanged.

## Note of 2026-11-28: the exchange "Hyper Palatable Foods Explained", U9–A14

<!-- inactive-ok-file: CLAIM-1550 — Proposed, Deferred, Unfetched or new; cited in this note from the exchange "Hyper Palatable Foods Explained" -->

A14 §10 (ChatGPT) cites this claim, [CASE-108](../cases.d/CASE-108.md) and [NOTE-1404](../notes.d/NOTE-1404.md) accurately and restates the tension as "analogous to immunity and autoimmunity", from "Insufficient safeguards: Manipulation and authority capture" to "Independent, revisable safeguards: Protection combined with corrective capacity". It adds a condition this claim implies and does not state: "Psychological safety does not require indiscriminately trusting or empowering all contributions. It requires distinguishing the interpersonal treatment of the contributor from the evaluation of the contribution", that is, [CLAIM-349](CLAIM-349.md)'s access kept with authority conditional on evidence, applied to the contributor. A16 §13 draws from the same point that independent recourse is part of self-governance where the authority challenged controls the challenger's safety ([CLAIM-1550](CLAIM-1550.md)). A14 §14 proposes extending [CASE-108](../cases.d/CASE-108.md) "to distinguish adversarial contributions from legitimate dissent" (in [LEAD-330](../leads.d/LEAD-330.md)). The reading is the assistant's (Claude, in this session). No status change.
