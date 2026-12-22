---
status: Read
paper: LIT-tmprnf3f
title: 'Dash — Restructuring Dynamic Causal Systems in Equilibrium'
version: 1
history:
- version: 1
  date: '2026-12-22'
  note: >-
    Read on 2026-12-22 by the filer, not a delegated reader, in place of
    Dash's thesis (LIT-tmpxqxgz), which could not be fetched. Source: the PMLR
    PDF, 8 pp., read in full by pdftotext, with pages 5 and 7 (Figures 3, 4
    and 7, the theorems) also read as images. The theorems' proofs are in
    the thesis and were not seen. Checked by the filer: the causal orderings
    of equations 9–16 by enumeration, for each of the five variables fixed;
    and the bathtub's resting values by integrating equations 9–13 with the
    paper's constants, without noise, with and without the depth clamped.
    Every quotation below checked by script.
date: '2026-12-22'
summary: >-
  Fixing a variable and letting a system settle do not always commute, so a
  causal graph learned from settled data can mispredict interventions. Shown
  for a bathtub, by derivation and by running a discovery algorithm on
  simulated data. The filer's checks agree, and find that the violation
  theorem holds for some variables and not, as its wording allows, for all.
bears_on:
- THEORY-tmp3gzvz
- THEORY-tmp8pl4u
- CLAIM-478
---
<!-- pattern-ok-file: retired-citations, THEORY-tmp3gzvz, THEORY-tmp8pl4u — Proposed; this reading's own filing and the accounts of the same pull request it bears on -->

# NOTE-tmpyvtvx: Dash — Restructuring Dynamic Causal Systems in Equilibrium

## Contribution

Known obstacles to learning causes from data concern distributions that fit
several causal models. Dash adds one of another kind. The distribution may
pick out one model, correct for the settled system, and that model may still
be wrong about what fixing a variable would do.

## Key insight

There are two routes to a prediction. Path A: let the system settle, learn
its graph, then apply the do-operator. Path B: apply the do-operator to the
dynamic system, then let it settle. The world takes path B. Learning from
settled data takes path A.

## Assumptions

- **Equilibration** as Iwasaki and Simon define it, giving a unique causal
  order. Cases without one are set aside.
- **A manipulation is followed by settling.** The paper speaks of a system
  "shocked" out of equilibrium, but its operator fixes the variable for good.
- **For the simulation:** exogenous values drawn independently, added
  Gaussian noise, and constants that separate the time scales by factors of
  two and five.

## Key results

- **The bathtub at four time scales.** As pressure, outflow and then depth
  settle, the causal order passes through four structures, S1 to S4. The
  last is a "drastic restructuring": inflow alone causes outflow, and
  outflow with drain size causes pressure, which causes depth.
- **All four are right.** The system "has four correct equilibrium
  structures depending on the time scale at which the system is observed".
- **Learned from data** (Figure 7). The PC algorithm, on 10,000 records at
  each time scale and 50 runs each, recovered S1 most often at the start,
  then S2, then S3 (at most about a quarter of runs), and S4 in up to about
  four fifths of runs by step 1750.
- **Between the regimes, nothing.** Time scales 20 to 750 "produced
  empirical probabilities of 0 for all four structures".
- **Violation.** Fix the depth in the settled model and only the arrow into
  depth goes. Fix it in the dynamic model and let the rest settle, and the
  result is S3, in which outflow depends on pressure and drain size.
- **Theorem 1 (violation) and Theorem 2 (obeyance).** The operators fail to
  commute when a variable in the settled one's feedback set remains in the
  model. They commute when the settled variable acts directly on its own
  highest derivative. Stated without proof.
- **What to do.** Know something of the system's time scales, or choose
  variables for which the operators commute.

## Claims

| id | claim | strength | support |
|---|---|---|---|
| C1 | The two operators sometimes commute and sometimes do not | strong | the bathtub; the filer's enumeration agrees |
| C2 | Discovery on settled data finds the settled order | moderate | one simulated system, four fifths of runs at best |
| C3 | Path B is the right prediction for a lasting manipulation | strong | the filer's integration agrees for a clamped depth |
| C4 | Theorems 1 and 2 | weak as read here | proofs are in the thesis; see Limitations |

## Concepts

- **EMC property** — equilibration and manipulation commute, for every
  choice of variables.
- **Feedback set** of X — the variables that are both ancestors and
  descendants of X in the dynamic graph.

## Connections

It is extracted from the thesis, [LIT-tmpxqxgz](../literature.d/LIT-tmpxqxgz.md), and uses Iwasaki and Simon's
operator and bathtub ([LIT-tmpeeq0a](../literature.d/LIT-tmpeeq0a.md), unread). Weinberger (2021), [LIT-tmpxfjpx](../literature.d/LIT-tmpxfjpx.md), answers
the thesis, not this paper. It carries the thesis's central result and its
two conditions, and not the proofs or the further physical examples that
Weinberger reports.

## Bearing on the record

- **[THEORY-tmp3gzvz](../theory.d/THEORY-tmp3gzvz.md) (the opposing side, and closer than reported).** Dash
  and Weinberger agree on the result. Weinberger has Dash conclude that for
  some systems only the dynamic model is adequate. In this paper Dash calls
  the settled structure "correct" at its time scale, asks "why treat an
  equation system that has passed through equilibrium as causal?", and
  answers that knowing the finest time scale is often impossible. What he
  denies is that such a model may be used to predict every manipulation, and
  Weinberger grants that. What is left between them is which failing counts
  against a model's adequacy. Whether the thesis is stricter was not checked.
- **[THEORY-tmp8pl4u](../theory.d/THEORY-tmp8pl4u.md) (an independent author's case; meets its promote_when).**
  By equilibrating the depth, Dash derives a longer-scale relation, inflow
  to outflow, that the feedback loop produces. It appears in data in which
  inflow varies independently, and it is gone when the depth is fixed. The
  filer's integration agrees: at rest, raising inflow from 0.5 to 0.8 raised
  outflow from 0.5 to 0.8, and changing the drain changed only depth and
  pressure. With the depth clamped, inflow made no difference and outflow
  followed the drain. Dash says nothing of control. Whether to promote is
  the owner's call.
- **[CLAIM-478](../claims.d/CLAIM-478.md) (an instance, with a caution on rates).** Settling at one rate
  leaves a relation that constrains the next, and the causal order changes
  at each step. But with rates only two to five times apart, no structure
  was recovered over a long middle range. The rates have to differ by enough
  for a level to be seen, which is the claim's own condition.

## Limitations

The first is the filer's finding, not the author's.

- **Theorem 1 is loosely worded.** It says the operators differ "for any Y".
  Read as every Y, the bathtub refutes it. With depth settled, fixing the
  inflow or the drain size gives the same graph by both paths, since each is
  already exogenous. They differ for depth, and for pressure and outflow,
  where fixing the variable leaves the depth with no equilibrium at all.
  Read as some Y, which the definition of the property needs, the example
  fits. The thesis may state it more carefully.
- **One system is simulated.** That the problem is "likely to be a common
  occurrence" is argued, not measured.
- **The remedy is partial.** Dash says what knowledge of the time scales is
  necessary and sufficient "is not yet known".

## Open questions

- How far apart must rates be before discovery recovers the order at each
  level?
- Can data show that a learned model is of the kind that mispredicts?
