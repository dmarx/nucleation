---
status: Read
paper: 'LIT-tmpk07nn'
title: 'Portelas, Colas, Hofmann and Oudeyer — a teacher sampling a continuous environment space by absolute learning progress'
version: 1
history:
- version: 1
  date: '2026-12-04'
  note: >-
    Read by a delegated reader from https://arxiv.org/pdf/1910.07224,
    arXiv v1 of 16 October 2019, in full (§§1–6, Appendices A–E; plot
    graphics read from their captions), fetched 2026-12-04 with no
    obstacle, and compared with the open PMLR PDF
    (https://proceedings.mlr.press/v100/portelas20a/portelas20a.pdf): a
    word-level diff found only affiliations, the arXiv stamp, and alp
    against interest in one Appendix B formula. The filer rechecked the
    quotations below against the extracted text.
date: '2026-12-04'
summary: >-
  Frames curriculum learning over a continuous parameter space of
  procedurally generated environments as a teacher–student bandit with
  absolute learning progress as utility; ALP-GMM fits a Gaussian mixture
  to (parameter, ALP) pairs and samples by mean ALP with 20% random draws;
  with SAC on Stump Tracks and Hexagon Tracks it beats random, often beats
  a hand-built curriculum, and resists added unfeasible tasks.
---
<!-- inactive-ok-file: CLAIM-756 THEORY-2045 THEORY-2065 — Proposed, Deferred, Unfetched or new; entries this reading bears on, cited as open -->

# NOTE-tmpfec4q: Portelas, Colas, Hofmann and Oudeyer — a teacher sampling a continuous environment space by absolute learning progress

## Contribution

The continuous teacher–student framing. Two benchmark environments.
ALP-GMM. A comparison of progress-based teachers, including as unfeasible
regions grow.

## Key results

- **ALP (§4.1).** ALP is the absolute reward change against the nearest
  earlier sampled parameter. It "gives a richer signal than (positive) LP as
  it enables the teacher to detect when a student is losing competence on a
  previously mastered parameter subspace".
- **A surrogate (§1).** ALP is used "as a surrogate objective to optimize
  with the aim to maximize average competence".
- **Stump Tracks (§5.1).** Progress-based teachers beat random for short and
  default walkers, and ALP-GMM beats the hand-built Oracle for default
  walkers. For quadrupeds, "trying random tracks for each new episode is a
  sufficient curriculum learning strategy". In 13 of 32 short-walker runs
  the student masters nothing.
- **Unfeasible tasks (§5.2, Table 1).** As the share of unfeasible tracks
  grows, ALP-GMM loses less than the other teachers.
- **Hexagon Tracks (§5.3).** ALP-GMM reaches 80% against the Oracle's 68%.
  The Oracle forgets simpler tasks.
- **Prerequisites (App. A).** Hypercubes are locked until enough samples are
  taken in a neighbouring cube. There, "Covar-GMM proved to be better than
  ALP-GMM for these toy spaces". Practice in a prerequisite cube itself
  yields progress.

## Assumptions

Difficulty is piecewise smooth over the space. Nearness in parameter space
means comparable tasks. Trivial and unfeasible regions are lumped together.
The student is a black box.

## Concepts

Strategic student problem; continuous teacher–student; absolute against
positive learning progress; progress niches; unfeasible subspaces.

## Bearing on the record

- **[CLAIM-756](../claims.d/CLAIM-756.md) (contrast).** A clear instance of valuing a region by present
  progress there. It gives no case where a zero-progress acquisition lowers
  a later cost. Its Appendix A toy could be altered so that unlocking
  practice carries no reward, which would separate the two valuations.
- **[QUESTION-495](../questions.d/QUESTION-495.md), [QUESTION-397](../questions.d/QUESTION-397.md).** It answers myopically. The unlocking rule
  is a toy instance of partial organization changing what is reachable.
- **[CLAIM-572](../claims.d/CLAIM-572.md) (background, weak).** Steering away from regions with no
  progress is myopic stopping transposed to curricula.
- **[THEORY-2045](../theory.d/THEORY-2045.md) (analogy).** The teacher is no better than random on easy
  spaces and loses to a positive-progress teacher on the toys.
- **[LIT-2849](../literature.d/LIT-2849.md), [THEORY-2065](../theory.d/THEORY-2065.md) (contrast).** There is no explicit dependency
  graph. Mixtures beating staged sequences agrees with Skill-It.
- **Neighbours found on recheck.** [CLAIM-596](../claims.d/CLAIM-596.md), [CLAIM-758](../claims.d/CLAIM-758.md), [LEAD-002](../leads.d/LEAD-002.md), [LEAD-006](../leads.d/LEAD-006.md).

## Limitations

- ALP as a surrogate for final competence is asserted.
- The nearest-neighbour estimate mixes spatial and temporal differences, and
  reward noise reads as progress.
- Trivial and unfeasible regions cannot be told apart.
- Prerequisites with no immediate progress are never tested.
- One student algorithm, and a hand-tuned Oracle.
