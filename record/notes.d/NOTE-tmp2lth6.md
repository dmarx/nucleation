---
status: Read
paper: LIT-tmpqzqcl
title: 'Pfenning and Platzer — Liveness analysis and dataflow analysis'
version: 1
history:
- version: 1
  date: '2026-12-13'
  note: >-
    Read in full by a delegated reader for LEAD-tmp7hpp8, as a supplement
    to Kildall (LIT-tmpr8yno, NOTE-tmpa3yrd) for liveness and dead-code
    elimination (ADR-114). Copies: the course site's PDFs,
    https://www.cs.cmu.edu/~fp/courses/15411-f13/lectures/04-liveness.pdf
    (Lecture 4, 11 pp.) and
    https://www.cs.cmu.edu/~fp/courses/15411-f13/lectures/05-dataflow.pdf
    (Lecture 5, 10 pp.), linked from
    https://www.cs.cmu.edu/~fp/courses/15411-f13/schedule.html (ADR-074,
    ADR-113). Every section, example and question read.
date: '2026-12-13'
summary: >-
  Course notes separating liveness (a later instruction uses the value)
  from neededness (the value reaches an instruction with an effect): only
  the second finds code whose results feed only themselves. Read for
  [LEAD-tmp7hpp8](../leads.d/LEAD-tmp7hpp8.md); the record's reading of root-relative liveness
  ([CLAIM-1412](../claims.d/CLAIM-1412.md)) relies on it.
---
<!-- inactive-ok-file: ARG-tmpj40tn — Proposed; readings and arguments of the forgetting lead (LEAD-tmp7hpp8), cited with their standing -->

<!-- inactive-ok-file: CLAIM-1412 CLAIM-1389 — Proposed; the claims this reading bears on -->

# NOTE-tmp2lth6: Pfenning and Platzer — Liveness analysis and dataflow analysis

## Contribution

A clean statement, as inference rules run to saturation, of the
difference between a value that is used later and one that is needed,
with the example that separates them.

## Key results

- **Liveness, and its undecidability** (L4 §1): "A variable is live at a
  given program point if it will be used during the remainder of the
  computation, starting at this point"; "liveness is undecidable if the
  language we are analyzing is Turing-complete. The approximation we
  describe here is standard".
- **Saturation in any order** (L4 §3): rules are applied "in an arbitrary
  order" until "the database is saturated"; the cost is O(L · V).
- **Conservative** (L4 §4, §6): "a variable is designated live at a given
  line only if we have definitive reason to believe it might be live";
  control flow that ignores values keeps live what cannot be reached: "we
  deduce that both y and z may be live at l + 1 even though only return y
  can actually be reached."
- **Live but not needed** (L5 §3): with z ← z + 1 in a loop, "z is live
  in the loop (and before it) even though the value of z does not
  influence the final value returned"; "liveness is not precise enough to
  eliminate even simple redundant instructions".
- **Dead code needs more than non-use** (L5 §3): an unused assignment may
  still be required, "such as z ← p/x which is required to raise an
  exception if x = 0".
- **Neededness** (L5 §4): "some variables are needed because an
  instruction they are involved in may have an effect"; in x ← y ⊕ z, "y
  and z are needed if x is needed in the remaining computation"; "Since
  the right-hand side of z ← z + 1 does not have an effect, and z is not
  needed at any successor line, this statement is dead code and can be
  optimized away."
- **Analyses go stale** (L5 §7): "dataflow analysis may have to be rerun
  after an optimization transformed the program"; adapting it in place is
  possible "but correctness is less obvious".
- **Optimizations in concert** (L5 §5): constant propagation, copy
  propagation and dead-code elimination enable one another: "many
  different kinds of optimizations have to work in concert".

## Assumptions

A three-address language of moves, binary operations, loads, stores,
jumps and returns; effects enumerated per instruction for that language;
control flow taken without regard to values.

## Concepts

- **live**: used later on some path.
- **necessary** (nec): involved in an instruction that may have an effect.
- **needed**: necessary, or used to compute something needed.
- **dead code**: an effect-free instruction whose result is not needed.
- **reaching definitions**: a forward analysis.

## Bearing on the record

- **[CLAIM-1412](../claims.d/CLAIM-1412.md)** (liveness relative to roots): supports and sharpens.
  Liveness by use keeps alive a self-feeding variable whose value reaches
  no effect, the analogue of the cluster of obsolete entries citing one
  another that [CLAIM-1412](../claims.d/CLAIM-1412.md) says counting keeps. The cure here is seeding
  from effects (the claim's roots) and propagating only through uses whose
  result is itself needed: use is not enough, use by something needed is.
  The effect seed (an unused division kept because it may fault) parallels
  the claim's corrective and normative liveness, reasons to keep that no
  use edge carries. Argued in [ARG-tmpj40tn](../arguments.d/ARG-tmpj40tn.md).
- **[CLAIM-1389](../claims.d/CLAIM-1389.md)**: supports (saturation in any order reaches one result)
  and qualifies: a requirement passes through a use only if the user is
  itself needed, a conditional propagation the claim's per-relation table
  does not express.
- **[LEAD-315](../leads.d/LEAD-315.md)**: supports collecting against a commit (analyses must be
  rerun after a change); suggests a "needed" mode beside `trace`, seeded
  from effects and propagated only through needed users.
- **[THEORY-380](../theory.d/THEORY-380.md)** (Datalog provenance as least fixed point): parallel. The
  notes state liveness as Datalog-like rules saturated to their least
  model.
- **Crafting Interpreters** ([NOTE-tmp4rk7n](NOTE-tmp4rk7n.md)): parallel. Nystrom's "GC bugs
  are absences", a root the collector cannot see, is the hidden effect
  this account seeds from.

## Limitations

- Lecture notes: soundness of neededness is motivated by its rules, not
  proved.
- Effects are listed for this course's instruction set.
