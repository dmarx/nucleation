---
status: Read
paper: 'LIT-tmpatr1o'
title: 'Richens & Everitt — robustness to local interventions fixes a causal model, from the policy'
version: 1
history:
- version: 1
  date: '2026-12-03'
  note: >-
    Read by a delegated reader from arXiv 2402.10877v7 (19 July 2024),
    33 pp., fetched 2026-12-03 with no obstacle: §§1–6 (pp. 1–10) and
    Appendices A, B, E, F and G in full, with Lemma 6 and Theorem 2's
    proof in Appendix D; Appendix C (Theorem 1's general proof) and
    Lemma 5 skimmed; references not read. OpenReview forum pOoKI3ouv1
    (ICLR 2024 oral) located, not fetched, v7 being later. The filer
    rechecked every quotation below against the extracted text.
date: '2026-12-03'
summary: >-
  In a finite, unmediated, single-decision causal influence diagram with
  domain dependence, a policy conditioned on the shift and within regret δ
  under every mixture of local interventions determines, for almost all
  diagrams, the DAG and joint over the utility's ancestors (a no-false-edge
  subgraph with error linear in small δ), and conversely; at the level of
  the policy, "learning an approximate causal model of the data generating
  process is necessary and sufficient for learning regret-bounded policies
  under local interventions". It holds of any implementation of the map,
  and excludes mediated decisions, among them a learner's acting on itself.
---
<!-- inactive-ok-file: ARG-tmpdrg67 CASE-384 CLAIM-1457 CLAIM-514 CLAIM-519 CLAIM-991 CLAIM-tmplaotx THEORY-801 — Proposed, Rejected or new; entries of the filing of 2026-12-03 and held entries cited as open -->

# NOTE-tmpvrr5m: Richens & Everitt — robustness to local interventions fixes a causal model, from the policy

## Contribution

A proof that an agent's robustness to distribution shifts fixes a causal
model of its environment, in the sense that a reconstructor can recover
the model from the agent's shift-conditioned policy. Necessity (Theorems
1–2) and sufficiency (Theorem 3) together make the policy "informationally
equivalent" to an approximate causal model (Corollary 1, p. 6).

## Key results

- **Theorem 1 (p. 5; App. C).** Optimal policies across Σ, "the set of all
  mixtures of local interventions", identify the DAG and the joint over
  the utility's ancestors, not over all variables.
- **Theorem 2 (p. 5; App. D).** Under regret δ the parameters are within
  γ(δ), with γ(0) = 0 and γ "linearly in δ for small regret"; the graph
  is a subgraph with "no false positives". Lemma 6 carries O(δ²) terms;
  no global closed form is given.
- **Theorem 3 (p. 6; App. E).** An ε-accurate model gives policies whose
  regret grows linearly in ε.
- **Together (p. 6):** "learning an approximate causal model of the data
  generating process is necessary and sufficient for learning
  regret-bounded policies under local interventions".
- **Known shifts (p. 6).** The policy is conditioned on σ; adapting to
  known shifts is "strictly easier", so necessity carries over to unknown
  ones (fn. 4).
- **Experiments (App. F).** 1000 random diagrams on binary D, X, Y; the
  structure is still identified in about 90% of cases at a regret bound of
  30% of the utility difference.

## Assumptions

- Unmediated decisions (Assumption 1, p. 3): the decision does not affect
  the utility's ancestors among the environment variables. This excludes
  "most control and reinforcement learning tasks" (p. 16).
- Domain dependence (Assumption 2, p. 4); causal sufficiency of the
  environment variables; finitely many variables and values.
- The shift family is complete: every mixture of local interventions on
  every variable (Def. 2), with the regret bound in each (Def. 5).
- Genericity: "almost all" diagrams.
- The oracle "does not specify how this policy is generated" (p. 18); the
  result holds "regardless of" architecture (p. 10).

## Concepts

Causal influence diagram; local intervention; mixture of interventions;
unmediated decision task; domain dependence; regret bound; informational
equivalence of a policy and a model.

## Bearing on the record

- **[CLAIM-513](../claims.d/CLAIM-513.md), [THEORY-1249](../theory.d/THEORY-1249.md), [THEORY-1260](../theory.d/THEORY-1260.md).** The earlier, causal instance of
  the 2025 result ([LIT-1891](../literature.d/LIT-1891.md)). Its recovery device is an indifference
  point between mixed interventions, not a binomial switch point. As with
  the 2025 paper, the recovery is from the input–output map, so it holds
  of a lookup table. The reader adds that the mixture weights are
  real-valued, so a literal finite table only approximates the map, and
  Theorem 2 then covers it.
- **[CLAIM-519](../claims.d/CLAIM-519.md).** Its defeated_if is not met: there is no matched-resource
  comparison and no intervention on internals.
- **[QUESTION-362](../questions.d/QUESTION-362.md).** Adds causal structure to the "behaviourally encoded"
  row; recoverable is still not available.
- **[CLAIM-tmplaotx](../claims.d/CLAIM-tmplaotx.md) and the pasted synthesis.** The synthesis's gloss is
  accurate but omits that the shift family must be complete, that
  "encode" means recoverable from the policy, that only the utility's
  ancestors are recovered, and that mediated tasks are excluded. Its
  "developmental counterpart" is not an instance: acquiring a capability
  is the learner acting on itself, a mediated decision; and the theorem
  bounds the regret of decisions, while the synthesis bounds the error of
  interventional predictions, which answer interventional queries
  directly ([ARG-tmpdrg67](../arguments.d/ARG-tmpdrg67.md)).
- **[CLAIM-1580](../claims.d/CLAIM-1580.md).** By analogy only.
- **Further entries the reader's recheck found:** [THEORY-527](../theory.d/THEORY-527.md) (Kenton et
  al.'s causal-diagram definition of agents), [THEORY-801](../theory.d/THEORY-801.md), [CLAIM-991](../claims.d/CLAIM-991.md),
  [CLAIM-514](../claims.d/CLAIM-514.md), [CASE-384](../cases.d/CASE-384.md) with [LEAD-160](../leads.d/LEAD-160.md), [CLAIM-1457](../claims.d/CLAIM-1457.md) (shortcut harm under
  shift).

## Limitations

- Error constants can grow without bound near degenerate utilities; the
  genericity condition may exclude designed environments.
- The reconstructor must know the variables, the utility and the shifts.
- Experiments use two binary latent variables.
- Theorem 1's general proof (App. C) was not checked here.
- A later paper, "Agents Robust to Distribution Shifts Learn Causal World
  Models Even Under Mediation" (OpenReview JvHif4fyeP, NeurIPS 2025), was
  located and not read; it may bear on the mediation point above.
