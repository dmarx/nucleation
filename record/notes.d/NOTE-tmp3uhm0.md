---
status: Read
paper: LIT-3545
title: 'Montévil and Mossio (2020) — The Identity of Organisms in Scientific Practice'
version: 1
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Read in full on 2026-12-08 for LEAD-393, as the Montévil work beyond
    LIT-582 that the lead left to the reader to choose. Copy: Europe PMC
    REST fullTextXML for PMC7311753 (the open-access article, CC BY),
    HTTP 200, the repository's documented interface (ADR-101). Read §§1–4
    and the figure captions; footnotes and references skimmed. The XML
    has no page numbers, so passages are cited by section.
date: '2026-12-08'
summary: >-
  Organisms' identity for experimental work is hybrid and bounded: a group
  of organisms is one identity class when they share an explicit model of
  partial closure of constraints and descend from a close common ancestor.
  The genealogical part enters the closure diagram as a symbol χ, a sui
  generis constraint that closes the global loop without being described.
  Closure's tendency to restore its constraints explains why genealogical
  proximity tracks organisational proximity, and variation bounds the class
  in time. No formal result.
---
<!-- inactive-ok-file: THEORY-2443 — Proposed; the formal reading this note compares -->

# NOTE-tmp3uhm0: Montévil and Mossio (2020) — The Identity of Organisms in Scientific Practice

## Contribution

An account of what makes two organisms "the same" for generalisation and
reproducibility in experiments. Genealogical identity (shared ancestry)
works but does not say when it is valid; relational identity (shared
relations) says when it is valid but rarely is. The paper joins them, with
the organisational version of the relational conception, and proposes a
first notation for the join.

## Key insight

No model of an organism makes its whole closure explicit. What a model
leaves out is not neglected but stood in for by history: χ, "a sui generis
constraint subject to organizational closure" (§3.2), completes the global
loop, and genealogical control of the organisms is what keeps χ the same
across the class.

## Assumptions

- Closure of constraints as in [LIT-582](../literature.d/LIT-582.md), restated informally in §2.2: a set
  of constraints that are both "generative" and "dependent".
- The principle of variation (Montévil et al. 2016): organisms undergo
  unpredictable, qualitatively new variation, so "there is no invariant
  mathematical structure (as equations) underlying the behavior and
  dynamics of organisms" (§3.1).
- That genealogically close organisms tend to share generic constraints
  (§3.1, third and fifth tenets), which the paper argues for from closure's
  conservatism but does not test.

## Key results

1. **Partial closure as criterion (§2.2).** A complete model of an
   organism's closure "appears to be out of reach", so models of "partial
   closure", "a closure among a subset of all functional constraints", are
   proposed as criteria of identity; they differ from local biophysical
   models in that "the former describe parts of an organism that do realize
   closure, the latter do not".
2. **Closure restores what it maintains (§3.1, fourth tenet).** Closure
   "brings about an inherent tendency of organisms to stabilize existing
   functional constraints", which applies "in those situations in which
   variations are circumscribed and do not affect the constraints in charge
   of regenerating the one (or set) being affected. In these situations,
   organizational closure tends to restore the initial constraints."
3. **The hybrid class (§3.1, sixth tenet).** Organisms "are members of the
   same identity class if they have a high degree of genealogical proximity
   and they share a distinctive, specific regime of organizational
   closure".
4. **χ in the diagram (§3.2).** χ is "both dependent and generative for
   some other constraints of the diagram"; a global closure that includes it
   "has a hypothetical status and does not count as a legitimate model of
   an organism", and is justified when it has instances that also realise
   a partial closure without χ (Figure 3B).
5. **A structural remark (§3.2).** "the coexistence between global and
   partial closure seems possible only if χ depends on, and maintains, at
   least one constraint (not necessarily the same) that is also part of the
   partial closure", so "at least one constraint in the diagram must perform
   multiple functions."
6. **Bounded (§3.1, §4).** Since organisms vary, an identity class "cannot
   be but limited in time".

## Claims

| id | claim | strength | support |
|---|---|---|---|
| C1 | Identity for experiment needs both shared ancestry and a shared explicit partial closure | moderate | conceptual argument, §§2–3 |
| C2 | Closure tends to restore constraints after circumscribed variation | weak | stated with reference to Mossio et al. 2016; no model |
| C3 | A global closure through χ and a partial closure coexist only through a shared constraint | weak | read off Figure 3B; no derivation |

## Concepts

- **partial closure** — closure among a subset of an organism's functional
  constraints, used as a model and an identity criterion.
- **χ** — a symbol for the historical, genealogically controlled aspects of
  an organism, entered into a closure diagram as a constraint.
- **organizational type** — D0[D1], a diagram D0 justified by a more
  explicit special case D1 that realises partial closure.
- **hybrid and bounded identity** — membership by ancestry and shared
  closure, valid for a limited time.

## Connections

It applies [LIT-582](../literature.d/LIT-582.md)'s closure to the identity of organisms in practice,
cites DiFrisco and Mossio on diachronic identity as "organizational
continuity", and takes the principle of variation from Montévil, Mossio,
Pocheville and Longo (2016). [LIT-1888](../literature.d/LIT-1888.md) (Mossio, Montévil and Longo 2016),
which the record holds, states closure as a principle beside variation.

## Bearing on the record

- **[QUESTION-086](../questions.d/QUESTION-086.md).** The paper's answer to what a model of closure can
  establish is the relative one: an explicit partial closure fixes identity
  only together with genealogical control of everything the model leaves
  out. That is the same shape as the condition Segura's probes paper states
  in its abstract ([LIT-1030](../literature.d/LIT-1030.md)): agreement on a restricted family of tests
  fixes organisation only relative to a class of candidate models. Neither
  names an intervention that would tell a self-maintained constraint from an
  externally maintained one; this paper's χ marks exactly the part that is
  assumed rather than tested. Background, no edge.
- **[CLAIM-516](../claims.d/CLAIM-516.md), [CLAIM-395](../claims.d/CLAIM-395.md).** No formal result, so it neither proves nor
  contradicts either. Its fourth tenet, that closure restores constraints
  whose regenerating constraints are unaffected, is the informal side of the
  repair the record models; it is a claim about dynamics the paper does not
  model.
- **[THEORY-2443](../theory.d/THEORY-2443.md).** Segura makes closure relative to a declared scale of
  viability; this paper makes identity relative to a declared partial model
  plus history. Both put the observer's choice inside the definition, for
  different reasons. Parallel, no edge.

## Limitations

- The structural remark (result 5) is read off a figure and hedged
  ("seems possible only if"); it is not derived from Montévil and Mossio's
  definitions, and whether it holds depends on whether the global closure
  is required to be strict.
- The tendency to conservation (result 2) is asserted, not modelled.
- χ is a symbol, not a variable; the paper says so, and so a diagram with χ
  has no dynamics that could be checked.

## Open questions

How χ is to be represented formally, which the authors call "a stimulating
challenge that future studies should take up" (§4), and which junction
patterns between a global closure through χ and a partial closure are
possible.
