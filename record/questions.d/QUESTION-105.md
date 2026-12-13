---
number: 105
status: Open
formerly:
- QUESTION-tmpga1fv
title: 'What is the least an evolving inquiry must retain, beyond its current conclusions and a closed belief set, which do not fix its revisions, to support a stated family of future revisions, and does the optimal retained state look like provenance, dependencies and defeated alternatives, or like something else?'
version: 5
history:
- version: 2
  date: '2026-10-27'
  note: >-
    Narrowed under ADR-049 at the status review of 2026-10-27. Whether
    current conclusions or a closed belief set are enough to retain, and
    what one AGM change of a closed theory needs besides the theory, is
    QUESTION-289, Answered by CLAIM-294, THEORY-347 and THEORY-353.
    This question keeps the least retained state for a family of
    revisions, and its shape.
- version: 5
  date: '2026-11-26'
  note: note
tags:
- epistemology
- information-theory
date: '2026-10-15'
line:
- records-of-inquiry
- pragmatic-transport
refines:
- QUESTION-003
summary: >-
  A5's first question, A2's closing question ("the minimal persistent representation
  that preserves an agent's epistemic competence") and A4's rate-distortion form,
  from the exchange of 2026-10-14. [QUESTION-003](QUESTION-003.md) asks the same thing of a translation
  and a fixed family of communicative decisions. This asks it of an inquiry whose
  decisions are revisions.
---
<!-- inactive-ok-file: THEORY-tmpmbuf0 THEORY-tmps0cc6 — Proposed; readings and arguments of the forgetting lead (LEAD-tmp7hpp8), cited with their standing -->

# QUESTION-105: What is the least an evolving inquiry must retain, beyond its current conclusions and a closed belief set, which do not fix its revisions, to support a stated family of future revisions, and does the optimal retained state look like provenance, dependencies and defeated alternatives, or like something else?

## Why it is a question

A4 and A5 posed it as a decision-relative compression problem. With H an
inquiry's history, M what is kept, and Q a family of future revision
decisions, find the least I(H; M) such that sup over q in Q of
R_q(M) − R_q(H) stays within ε. A5: "The question is whether this
optimization yields recognizable structures corresponding to evidence
provenance, premise dependencies, alternative hypotheses, and revision
histories."

It is [QUESTION-003](QUESTION-003.md)'s problem with a different decision family. The
exchange's own results bound it from both sides: [CLAIM-294](../claims.d/CLAIM-294.md) shows current
conclusions can fall short, and [CLAIM-300](../claims.d/CLAIM-300.md) shows a sufficient state makes
the rest redundant for a fixed family. Neither says what the optimum looks
like for a family of revisions.

An answer characterizes the optimal retained state for a non-trivial
family of synthetic inquiries and compares it with explicit record
formats. A5: "The interesting result might be that justification graphs
are sometimes approximately sufficient—or that they are systematically
missing crucial information. Either outcome would advance the theory."
The belief-revision literature has a one-step answer for full belief, and
it narrows the question rather than starting it. A closed belief set does
not fix its own revision: AGM adds a selection function or ordering
([LIT-1050](../literature.d/LIT-1050.md), read in [NOTE-874](../notes.d/NOTE-874.md)), and Hansson's survey shows two bases
with the same closure revising to opposite conclusions ([LIT-1072](../literature.d/LIT-1072.md), read
in [NOTE-866](../notes.d/NOTE-866.md)). Two retained states do the job there, a base marking
which beliefs are held in their own right, or an ordering on the closed
set. Neither is provenance, dependencies or defeated alternatives, which
are what this question asks about, and both results concern single
revisions. For iterated revision Hansson reports that "opinions differ
widely". The structures the question names are nearer to Doyle's truth
maintenance systems, which the survey mentions only historically.

**Database readings, 2026-10-15.** Three readings answer the question for
revisions given as changes to base facts under a fixed program. For
acyclic support, one count of derivations per conclusion suffices
(Gupta, Mumick and Subrahmanian 1993, [LIT-1114](../literature.d/LIT-1114.md), [NOTE-915](../notes.d/NOTE-915.md), [THEORY-362](../theory.d/THEORY-362.md)); for cyclic
support, nothing beyond base, rules and stored results is kept, and
support is rechecked at revision time ([THEORY-387](../theory.d/THEORY-387.md)). Provenance polynomials
(Green, Karvounarakis and Tannen 2007, [LIT-1110](../literature.d/LIT-1110.md), [NOTE-913](../notes.d/NOTE-913.md)) suffice for every
revision that re-scores existing inputs in a commutative semiring, for
positive queries ([THEORY-373](../theory.d/THEORY-373.md), [THEORY-380](../theory.d/THEORY-380.md)); why-provenance as a witness basis
(Buneman, Khanna and Tan 2001, [LIT-1104](../literature.d/LIT-1104.md), [NOTE-920](../notes.d/NOTE-920.md), [THEORY-367](../theory.d/THEORY-367.md)) keeps one witness per
derivation. None covers added facts, defeat or contraction, and none
proves minimality, so the question's optimum is still open. The
retained structures are provenance and dependencies, not defeated
alternatives.

## Note of 2026-10-27: the lower edge split off

The status review of this date split this question under [ADR-049](../decisions.d/ADR-049.md). Whether
current conclusions or a closed belief set are enough to retain is
[QUESTION-289](QUESTION-289.md), Answered No by [CLAIM-294](../claims.d/CLAIM-294.md) and [THEORY-347](../theory.d/THEORY-347.md); what a single
AGM change of a closed theory needs besides it, a selection function on
its remainders, is [THEORY-353](../theory.d/THEORY-353.md)'s part of that answer. This question keeps
what is still open: the least retained state for a family of revisions,
including added facts, defeat and iterated change, and whether it looks
like provenance, dependencies and defeated alternatives. [THEORY-362](../theory.d/THEORY-362.md),
[THEORY-373](../theory.d/THEORY-373.md) and [THEORY-387](../theory.d/THEORY-387.md) keep their links here: they give retained states
that suffice for changes to base facts, not least ones.

## Note of 2026-11-26: the exchange "Alignment consequences brainstorm" (ChatGPT, U15–A29), a partial answer for declared corrections
<!-- inactive-ok-file: TERM-182 — Proposed or Open; filed from the same exchange on 2026-11-26 -->

A27 §6 states this question's criterion for condensing a record R to R′: Loss_Q(R, R′) = sup over q in Q of d(q(R), q(R′)), with the family Q including "withdrawing evidence, reopening arguments, tracing provenance and detecting conflicts", since "A summary can preserve all the conclusions of a record while destroying its capacity for targeted correction." That is this question's sup over decisions at tolerance ε, applied to consolidation ([TERM-182](../terms.d/TERM-182.md)). [CLAIM-1427](../claims.d/CLAIM-1427.md), the assistant's gap fill for A29 §11, answers the question for one case: a declared, deterministic family of corrections and queries, at zero tolerance. The least retained state is the quotient of records by the largest equivalence that the queries respect and every correction preserves, the Myhill–Nerode construction with records as states; anything coarser merges two records some correction would later tell apart. The open part of this question remains: corrections not declared in advance, added facts and defeat as maps that depend on more than the record, nonzero tolerance, and the information-theoretic form I(H; M). [QUESTION-552](QUESTION-552.md) is the design question the same exchange opens on top of this one. The question stays Open.

## Note of 2026-12-02: the exchange "Philosophical Discourse on Care Transfer", A9 §15

A9 §15 adapts this question's decision-relative framing to service between agents. With H a service-relevant history, S the current state, M the retained justificatory representation, Q_B the decisions B may need to make and r_B B's resources, the value to B of keeping M for decision q is Δ_B(M,q) = R_B^{r_B}(S,q) − R_B^{r_B}(S,M,q), "the best attainable expected decision loss for B under the specified resource constraint". So "The value of preserving a representation is not an intrinsic property of its content. It depends on the recipient, their decision family, and their resources." It then splits the cost of M: K(M) = K_A^produce + K_org^maintain + K_B^retrieve + K_C^residual, borne by the original agent, the organization, the recipient and the beneficiary. "A minimal-cost representation need not allocate those costs justly. Two documentary arrangements might have identical aggregate costs while one systematically transfers burdens from more powerful agents to less powerful agents."

What it adds and leaves open. The question's retained state is indexed to a family of revisions. A indexes it to a recipient as well, through r_B, which is the resource-bounded legibility of [TERM-064](../terms.d/TERM-064.md). The cost split adds who pays, which the quotient construction does not see. Both are schematic: the terms are not commensurated (A says "appropriately commensurated costs" and does not say how), and no result is derived. A's limit is the point: such a model "cannot independently establish that a particular distribution is morally justified. The moral premise remains indispensable." The question stays Open. The wording of this note is the assistant's (Claude, in this session), reporting A's (ChatGPT's) text; adopting what it reports is the owner's call.


## Note of 2026-12-13: Harman (1986), read

Harman, Change in View ([LIT-tmprudn6](../literature.d/LIT-tmprudn6.md)), read in [NOTE-tmpkk6ug](../notes.d/NOTE-tmpkk6ug.md)
([THEORY-tmpmbuf0](../theory.d/THEORY-tmpmbuf0.md)), qualifies the question for a bounded agent by giving two
regimes. While an inquiry is open, "one needs to keep a record of reasons for
various conclusions, possible counters to these reasons, counters to those
counters, and so on" (p. 50): near enough the question's provenance,
dependencies and defeated alternatives. Once it is closed, the agent keeps
its conclusions and not their justifications (pp. 41-42), and revises by
positive undermining, "One should stop believing P whenever one positively
believes one's reasons for believing P are no good" (p. 39). Harman does not
claim the closed state supports the same revisions; Karen's case (pp. 33-35)
shows it does not. He changes which revisions are owed instead, on the
ground that the record costs memory. No minimality result, and the setting is
one mind, not a record. [THEORY-tmpmbuf0](../theory.d/THEORY-tmpmbuf0.md) carries `bears_on` here. The note is
the assistant's (Claude, in this session).

## Note of 2026-12-13: Weiser (1984), read

Bears on it, by analogy ([LIT-tmpq1jm6](../literature.d/LIT-tmpq1jm6.md), [NOTE-tmp6egnq](../notes.d/NOTE-tmp6egnq.md), [THEORY-tmps0cc6](../theory.d/THEORY-tmps0cc6.md)).
Weiser's slice is the least program kept for a declared family of
observations, and for programs that least is uncomputable and not unique
(p. 353). If a record's revisions are as expressive as programs, the
least retained state for a family of revisions may likewise have no
computable or unique form; the record's revisions may be a narrower class
where it does.
