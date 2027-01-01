---
number: 460
status: Open
formerly:
- LEAD-tmpud4qt
title: 'Read Azam, Devarajan and O''Connell''s own sense of "locally stable" for the high-aid equilibrium, from its phase diagram and Appendix, and square it with the reconstruction'
short_label: "Check high-aid stability"
version: 1
stage: idea
delegation: agent
urgency: low
method:
- reading
- formal
tags:
- social-science
- society-and-governance
- novelty-unchecked
date: '2026-12-08'
line:
- transient-support
advances:
- THEORY-1483
summary: >-
  [THEORY-1483](../theory.d/THEORY-1483.md)'s status_note of 2026-11-06 says a reconstruction could
  not reproduce the stability of the high-aid point M, and that the
  paper's own sense of "locally stable" is what is missing; named by the
  promotion review of 2026-12-08 (dmarx/nucleation#1063; curation entry
  of 2026-12-08, 192353).
---

# LEAD-460: Read Azam, Devarajan and O'Connell's own sense of "locally stable" for the high-aid equilibrium, from its phase diagram and Appendix, and square it with the reconstruction

## The plan

[THEORY-1483](../theory.d/THEORY-1483.md)'s statement includes "a stable high-aid, low-capacity
equilibrium" for the planner who internalizes learning. The paper (p. 7,
Appendix) says P "is a saddle point while the high-aid, low-tax-efficiency
equilibrium M is locally stable". The reconstruction of the twenty-fifth
status review (scratch/formal/azam_stability_check.py) reproduced the
roots, the saddle at P and the myopic threshold. It did not reproduce M's
stability. In its state–costate system both of M's eigenvalues have real
part δ/2 > 0, so M has no stable manifold. That rules out saddle-path
stability in the reconstruction, not in the paper.

Reread [LIT-2156](../literature.d/LIT-2156.md)'s phase diagram, its Appendix and the text around p. 7
and p. 12 ("paths to M are fully rational") and say:

1. which system the paper linearizes: the state–costate system, or a
   reduced one in the state and the control;
2. what "locally stable" means there;
3. whether the paper's system differs from the reconstruction's, rerunning
   the script on the paper's system if it does.

Outcomes:

- A sense in which M is stable, squared with the reconstruction, meets the
  promote_when's stability clause.
- Finding none means the statement's "stable high-aid, low-capacity
  equilibrium" is restated to what the paper shows.
