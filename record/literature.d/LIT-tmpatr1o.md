---
status: Active
status_note: >-
  read 2026-12-03 ([NOTE-tmpvrr5m](../notes.d/NOTE-tmpvrr5m.md)) from arXiv 2402.10877v7; worth reading
  for the causal precedent of [LIT-1891](LIT-1891.md): regret-bounded adaptation to every
  mixture of local interventions in an unmediated decision task is, at the
  level of the policy, equivalent to an approximate causal model of the
  utility's ancestors ([THEORY-tmpzibgp](../theory.d/THEORY-tmpzibgp.md))
title: 'Robust agents learn causal world models'
version: 2
history:
- version: 1
  date: '2026-12-03'
  note: >-
    Filed, not read, from the synthesis the owner pasted on 2026-12-03
    (another assistant's turn on developmental prediction and causal
    organization), which cites it as "the most relevant precedent".
    Checked against arXiv (v1 16 February 2024). Not held on the record or
    in any open pull request.
- version: 2
  date: '2026-12-03'
  note: >-
    Read the same day from arXiv 2402.10877v7 (19 July 2024), §§1–6 and
    Appendices A, B, D (Lemma 6, Theorem 2's proof), E, F and G in full;
    Appendix C (Theorem 1's proof) and Lemma 5 skimmed (NOTE-tmpvrr5m).
    Status Deferred → Active.
tags:
- causality
- agency
- learning-theory
- anthology-candidate
date: '2026-12-03'
published: '2024-02-16'
arxiv: '2402.10877'
first_author: 'Richens'
keywords:
- 'causal world models'
- 'distributional shift'
- 'causal influence diagrams'
- 'domain generalization'
- 'regret bounds'
implementations: []
summary: >-
  Richens & Everitt (2024), ICLR (oral). In a finite, single-decision
  causal influence diagram where the decision does not affect the
  utility's ancestors (unmediated) and the optimal policy depends on the
  environment, a policy that keeps regret within δ under every mixture of
  local interventions on a causally sufficient set of variables, told
  which shift occurred, determines for almost all such diagrams the
  causal graph and joint distribution over the utility's ancestors: a
  subgraph with no false edges, and parameters within an error linear in
  small δ. Conversely an approximate causal model yields regret-bounded
  policies. The recovery is from the policy, so it holds of any
  implementation of the same map. The record reads it for whether
  predicting formative interventions has a like result; it does not carry
  over, since acquiring a capability is a mediated decision.
---
<!-- inactive-ok-file: ARG-tmpdrg67 CLAIM-tmplaotx THEORY-tmpzibgp — Proposed, Rejected or new; entries of the filing of 2026-12-03 and held entries cited as open -->

# LIT-tmpatr1o: Robust agents learn causal world models

Richens, J., & Everitt, T. (2024). Robust agents learn causal world models. *The Twelfth International Conference on Learning Representations (ICLR 2024)*, oral. arXiv:2402.10877.

Read in [NOTE-tmpvrr5m](../notes.d/NOTE-tmpvrr5m.md); its account is [THEORY-tmpzibgp](../theory.d/THEORY-tmpzibgp.md).

## Key takeaways

- Robustness to every mixture of local interventions, at bounded regret,
  fixes a causal model of the utility's ancestors from the policy alone
  (Theorems 1–2), and the converse holds (Theorem 3).
- "Learns" means recoverable from the policy by an outside reconstructor
  who knows the variables, the utility and the shifts; nothing is said of
  the agent's internals.
- The result excludes mediated decisions, "most control and reinforcement
  learning tasks" (p. 16).

## Standing in the record

The earlier, causal instance of [LIT-1891](LIT-1891.md)'s pattern ([THEORY-1249](../theory.d/THEORY-1249.md),
[THEORY-1260](../theory.d/THEORY-1260.md)). Registered and read because the pasted synthesis offers
the developmental counterpart of these results ([CLAIM-tmplaotx](../claims.d/CLAIM-tmplaotx.md)); the
reading finds that the counterpart is not an instance ([ARG-tmpdrg67](../arguments.d/ARG-tmpdrg67.md)).
The anthology-candidate flag marks that the anthology may want it.
