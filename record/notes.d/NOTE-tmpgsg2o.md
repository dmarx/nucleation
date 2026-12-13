---
status: Read
paper: LIT-tmpft3pf
title: 'Yalnizyan-Carson & Richards — Forgetting enhances episodic control with structured memories'
version: 1
history:
- version: 1
  date: '2026-12-13'
  note: >-
    Read by a delegated reader for LEAD-tmp7hpp8, as a stand-in for
    Richards and Frankland 2017 (LIT-tmpprimi, Unfetched; ADR-114).
    Copy: Europe PMC REST,
    https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8991683/fullTextXML
    (ADR-101), licence CC BY, fetched 2026-12-13. Read: abstract,
    introduction, methods (environments, controller, forgetting rule,
    representations), results and discussion. Skipped: the equations of
    the state representations and the supplementary figures.
date: '2026-12-13'
summary: >-
  An episodic-control agent foraging in gridworld mazes, its memory capped
  and overwriting the least recently accessed entry, does slightly better
  than with unbounded memory when states are stored with structured
  representations, and worse with unstructured ones or with random
  overwriting; recency-based forgetting keeps bottleneck and near-goal
  states and drops rarely visited ones.
---
<!-- inactive-ok-file: CLAIM-1368 CLAIM-1403 TERM-186 — Proposed; the claims and term the reading bears on -->

# NOTE-tmpgsg2o: Yalnizyan-Carson & Richards — Forgetting enhances episodic control with structured memories

## Contribution

A model test of the "beneficial forgetting" hypothesis Richards and
Frankland's Perspective is cited for: a reinforcement-learning agent that
acts from a store of past episodes does better when it forgets some of
them, provided what it keeps can stand in for what it forgot.

## Key insight

Forgetting helps when the representation lets kept neighbours answer for
forgotten states, and when the rule forgets what is rarely used; random
forgetting removes what matters as often as what does not.

## Assumptions

- Four stationary 20x20 gridworlds with one fixed reward location; start
  positions random.
- The memory bank is a dictionary of states and Monte-Carlo returns,
  capped at a percentage of the environment's states; when full, the
  least recently accessed entry is overwritten (random entries in a
  control).
- Recall takes the nearest stored states by Chebyshev distance between
  state vectors.

## Key results

- **Capacity** (Results 3.1): "restricting the size of the memory bank to
  60–70% of its full capacity conferred the greatest advantage in most
  environments" for structured representations; "Any restrictions in
  memory capacity impaired performance of agents using unstructured
  representations."
- **Random forgetting** (Results 3.5): "the structured representation
  performance advantage was eliminated when random items were deleted from
  memory, and instead, more forgetting always led to performance
  reductions."
- **What recency keeps** (Results 3.5): "Agents which replaced the oldest
  entry in memory showed a greater tendency to preserve bottleneck states
  and states near the reward location"; they replaced peripheral states,
  "much less likely to be used in navigating to the reward", at a higher
  rate.
- **Mechanism** (Abstract): "forgetting reduces the influence of outdated
  information and states which are not frequently visited on the policies
  produced by the episodic control system"; policies became more coherent
  across neighbouring states and lower in entropy near the goal (Results
  3.3, 3.4).
- **Its own caveats** (Discussion): "our forgetting mechanism did not use
  anything other than time since last retrieval to determine what gets
  over-written"; "It is possible that systems with a “meta” process on the
  storage and recall of memories ... but without forgetting, could perform,
  as well as our model with partial forgetting."

## Concepts

- **episodic control** — acting from one-shot memories of past returns
  rather than a learned value function.
- **structured representation** — a state vector that encodes the state's
  relation to others (place cells, successor representation), so that
  nearby states have nearby vectors.

## Connections

Cites Richards and Frankland 2017 ([LIT-tmpprimi](../literature.d/LIT-tmpprimi.md)) for the hypothesis that
"transient memories may provide a better substrate for decision making, as
they would render animals more flexible and better at generalization", and
for forgetting that "minimizes interference from outdated or noisy
information". It restates that hypothesis; it does not restate the
Perspective's review of forgetting mechanisms, and its mazes do not change,
so the claim about outdated information in changing environments is
discussed, not tested.

## Bearing on the record

- **[CLAIM-1368](../claims.d/CLAIM-1368.md)**: qualifies it. A recency rule worked here because access
  is driven by a task through a fixed environment, not by the store's own
  retrieval, and because the representation did the work. An analogy; no
  edge.
- **[CLAIM-1440](../claims.d/CLAIM-1440.md)**: a parallel in a model: unbounded memory did worse than
  capped memory, through the interference of outdated or rarely visited
  entries. No edge.
- **[CLAIM-1455](../claims.d/CLAIM-1455.md)**: a parallel: forgetting under a cap improved behaviour
  when the kept representation preserved relational structure, a weak
  analogue of condensation that preserves operational capability; the
  authors' own caveat, that a store without forgetting but with a better
  recall process might do as well, has the shape of [CLAIM-1455](../claims.d/CLAIM-1455.md)'s
  defeater. No edge.
- **[CLAIM-1594](../claims.d/CLAIM-1594.md)**: a parallel that bounds nothing: the kept states were the
  high-traffic bottlenecks, so recency served recurring economy; nothing
  tests the rare-but-critical grounds.
- **[TERM-186](../terms.d/TERM-186.md), [CLAIM-1403](../claims.d/CLAIM-1403.md)**: background: eviction by recency, with no tiers
  and no recovery.
- **[CLAIM-758](../claims.d/CLAIM-758.md)**: background.

## Limitations

- Small gridworlds, a stationary task, "modest" gains; forgetting is
  overwriting, not loss of access.
- The rule is recency only; salience and surprise are not modelled, as
  the authors say.

## Open questions

Whether the benefit holds in non-stationary tasks, which is where the
hypothesis says forgetting matters most.
