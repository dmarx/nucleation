---
number: 2310
status: Proposed
formerly:
- THEORY-tmptsz1u
promote_when: >-
  Checked against one primary source the survey summarizes, Dunfield and
  Pfenning (2004) or Pierce and Turner (2000): that checking takes the
  type as an input and synthesis returns it as an output, that the
  recipe's assignment (introductions checked, eliminations synthesized)
  is mode-correct, and that subsumption and annotation are the only rules
  that change direction. Restatements in other surveys or textbooks do
  not count.
title: 'Bidirectional typing splits checking and synthesis'
statement: >-
  Dunfield and Krishnaswami show that bidirectional typing splits typing
  into checking a term against a type given as input and synthesizing a type
  from the term as output, a split of information flow, which part of a
  judgment is known, assigned rule by rule so that no type is guessed
  (introductions checked and eliminations synthesized in the Pfenning
  recipe), with the two meeting where a synthesized type is tested against a
  required one, and with the term an input in both
version: 1
tags:
- logic
date: '2026-11-22'
source:
- LIT-3247
corroborates:
- CLAIM-949
summary: >-
  From the reading of [LIT-3247](../literature.d/LIT-3247.md) in [NOTE-2421](../notes.d/NOTE-2421.md), for [LEAD-215](../leads.d/LEAD-215.md). The modes are
  information flow (§1, §3.1, §8.4); the recipe assigns them (§4); the
  change of direction is a test, subsumption, of the synthesized "fact"
  against the checked "requirement" (§4.4). It corroborates the
  fact-and-requirement reading of the two modes in [CLAIM-949](../claims.d/CLAIM-949.md), which
  [ARG-247](../arguments.d/ARG-247.md) narrows. Proposed until its promote_when is met.
---
<!-- pattern-ok-file: retired-citations CLAIM-949 — Proposed; the claim this reading bears on -->
<!-- pattern-ok-file: retired-citations ARG-247 — Proposed; the reading of Dunfield and Krishnaswami (2021) and the entries filed from it, or the entries it bears on -->
<!-- pattern-ok-file: retired-citations CLAIM-1327, CLAIM-942, TERM-152, THEORY-162 — not in force; entries this reading runs parallel to, moved here from their dated notes in the sweep of 2026-12-21 -->

# THEORY-2310: Bidirectional typing splits checking and synthesis

## Source

Dunfield and Krishnaswami (2021), [LIT-3247](../literature.d/LIT-3247.md), read in [NOTE-2421](../notes.d/NOTE-2421.md).

## What was actually shown

A survey's synthesis, with small worked results of its own: the eight
direction assignments of →-elimination and which four are mode-correct
(§3), the recipe applied to the simply typed λ-calculus (§2, §4), its
size and annotatability argued (§4.5), and a backwards system for linear
logic with a substitution theorem (§6.5). The rest restates the cited
literature.

## What this does not say

- Not what a checker does on failure beyond rejecting, nor that
  bidirectional typing improves error messages, which is asserted
  (abstract, §10) and not shown.
- Not how elaboration or coercion relate to checking; the survey cites
  them and does not treat them.
- Not that the recipe is the only design: the survey shows mixed,
  combined and reversed modes (§6).

## Parallels

- [CLAIM-783](../claims.d/CLAIM-783.md): a term that has A₁ and A₂ has A₁ ∧ A₂ and synthesizes all three (§4.6), as an entry witnesses its descriptors (part 6). Subtyping read as implication (§4.6) is part 1's shrinking seen from the other side. A parallel, no edge.
- [TERM-152](../terms.d/TERM-152.md): Polikarpova's strengthening returns {b | ν = x}, a description read off one realization (§6.4). Subsumption tests one specification against another by containment, "A <: B becomes A ⊃ B" (§4.6). Parallels, no edge.
- [TERM-134](../terms.d/TERM-134.md): a type checker is a test in the term's sense. Coquand's checkExp returns a boolean (§9.1) on an input the judgment does not change (§1), and the checked type, "a requirement" (§4.4), is passed or failed without moving anything, which [CLAIM-1327](../claims.d/CLAIM-1327.md) argues separates requiring from failing, two things the term's descriptor and imposition join. A parallel, no edge.
- [CLAIM-942](../claims.d/CLAIM-942.md): SML-CIDRE chose bidirectional typing over inference because "type inference finds all behaviours, not only the intended behaviours", while annotations "force programmers to write down the behaviours they intend" (§9.1): the claim's inquiry and engineering inside one type checker. Rewriting a requirement into a description has no counterpart there.
- [THEORY-162](THEORY-162.md): a parallel. The checking judgment is a test in Veltman's sense, passing or failing against the term it meets and changing nothing (§1, §9.1); for [CLAIM-949](../claims.d/CLAIM-949.md)'s joining of performative update to typing the nearest counterpart is the programmer's annotation (§3.2).
