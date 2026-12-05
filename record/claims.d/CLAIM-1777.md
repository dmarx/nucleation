---
number: 1777
status: Proposed
formerly:
- CLAIM-tmpldpqm
title: 'Making the governing configuration a state with its own input channels separates controlling an organization from controlling the relationships through which it can be controlled, and an organization can gain the first while losing the second'
statement: >-
  If an organization's governing configuration g is given its own
  dynamics, ġ = H(g, x) + D_s(g)a + D_e(g)b, beside its state's, ẋ = F(x,
  g) + B_s(g)u + B_e(g)v, then interventions on the organization (u, v)
  are distinguished from interventions on the organization of its
  susceptibility (a, b), and an organization can become increasingly
  capable of acting, its reach and affordability through u growing, while
  its capacity to govern the architecture through which it acts, its reach
  through a, contracts
role: thesis
warrant: interpretive
defeated_if: >-
  A showing that in the systems at issue reachability through the
  configuration channels cannot contract while reachability through the
  state channels grows, or that the two cannot be separated because every
  intervention on g is an intervention on x.
version: 1
tags:
- control-theory
- self-governance
date: '2026-12-04'
line:
- governing-possibility
- formal-apparatus
rests_on:
- CLAIM-542
- CLAIM-345
- CLAIM-462
uses:
- TERM-231
summary: >-
  A's, from §VI of the synthesis "The governance of becoming": "the
  control of controllability". It is the self-governing counterpart of
  [CLAIM-462](CLAIM-462.md), where an arrangement's capacity for effective action grows
  while its correctability by others decays. The wording is A's; adopting
  it is the owner's call.
---
<!-- inactive-ok-file: TERM-167 — Proposed, Rejected or new; entries this filing cites as open -->

# CLAIM-1777: Making the governing configuration a state with its own input channels separates controlling an organization from controlling the relationships through which it can be controlled, and an organization can gain the first while losing the second

## A's model

ẋ = F(x, g) + B_s(g)u + B_e(g)v, with the organization's own inputs u and
the environment's v; and ġ = H(g, x) + D_s(g)a + D_e(g)b, with the
organization's interventions a on its governing configuration g and
outside interventions b. The D channels are the capacities for governing
the architecture. Whether they are maintained is a further question,
which leads to the reorganization viability kernel ([TERM-167](../terms.d/TERM-167.md)) and to
reachability indexed by actor and authority ([LEAD-254](../leads.d/LEAD-254.md)).

## Notes

- **Existing separations.** The program already holds several, which this
  model makes into one dynamical object. Controllability does not fix the
  cost of control ([CLAIM-345](CLAIM-345.md)). Sensitivity does not fix control's
  allocation ([CLAIM-542](CLAIM-542.md)). Sensitivity and indeterminacy do not fix
  authorship ([CLAIM-533](CLAIM-533.md)). Persistence does not fix how hard a mode is to
  redirect ([CLAIM-1192](CLAIM-1192.md)). What counts as noise must be governed
  ([CLAIM-1040](CLAIM-1040.md)). Recovery does not locate maintenance ([CLAIM-522](CLAIM-522.md)).
- **The normative task.** A says it is separate: which allocations and
  constraints are justified. Neither task substitutes for the other.
- **The assistant's note.** The existence claim, that capacity to act
  grows while capacity to govern the architecture shrinks, wants a
  construction. One candidate is a system whose u-channel Gramian grows
  while the reachable set of its D_s channel contracts, for instance
  because B_s(g) and D_s(g) depend on g in opposite directions along the
  trajectory H drives. None is built here.
