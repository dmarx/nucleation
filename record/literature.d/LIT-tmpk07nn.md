---
status: Active
status_note: >-
  read 2026-12-04 ([NOTE-tmpfec4q](../notes.d/NOTE-tmpfec4q.md)) from arXiv 1910.07224v1 and the PMLR copy;
  worth reading as ALP-GMM, a teacher sampling a continuous space of
  environments by the student's absolute learning progress, robust to
  unfeasible regions, and valuing regions only by present progress ([THEORY-tmpyf4tu](../theory.d/THEORY-tmpyf4tu.md))
title: 'Teacher algorithms for curriculum learning of Deep RL in continuously parameterized environments'
version: 2
history:
- version: 1
  date: '2026-12-04'
  note: >-
    Filed, not read, from the pasted exchange on developmental active
    learning, which cites it. Identifiers checked against the arXiv API
    and, where there is a DOI, Crossref. Not held on the record or in any
    open pull request.
- version: 2
  date: '2026-12-04'
  note: >-
    Read the same day by a delegated reader from
    https://arxiv.org/pdf/1910.07224 (v1, 16 October 2019) in full, and
    compared with the open PMLR PDF
    (https://proceedings.mlr.press/v100/portelas20a/portelas20a.pdf),
    identical apart from affiliations, the arXiv stamp and one word in
    Appendix B (NOTE-tmpfec4q). Status Deferred → Active.
tags:
- learning-theory
- learning-and-conditioning
date: '2026-12-04'
published: '2019-10-16'
arxiv: '1910.07224'
first_author: 'Portelas'
keywords:
- 'curriculum learning'
- 'absolute learning progress'
- 'deep reinforcement learning'
- 'procedural generation'
implementations: []
summary: >-
  Portelas, Colas, Hofmann and Oudeyer (CoRL 2019, PMLR 100). A teacher
  samples environment parameters from a continuous space for a deep-RL
  student, valuing regions by absolute learning progress (reward change
  against the nearest earlier sample) modelled with a Gaussian mixture,
  with 20% random sampling. With a Soft Actor-Critic walker it beats
  random sampling, beats a hand-built easy-to-hard curriculum that suffers
  forgetting for default walkers and in 12 dimensions, and loses less than
  other progress-based teachers as unfeasible tasks are added. In its one
  toy with prerequisite regions, practising a prerequisite itself yields
  progress.
---

# LIT-tmpk07nn: Teacher algorithms for curriculum learning of Deep RL in continuously parameterized environments

Portelas, R., Colas, C., Hofmann, K., & Oudeyer, P.-Y. (2020). Teacher algorithms for curriculum learning of deep RL in continuously parameterized environments. CoRL 2019, PMLR 100. arXiv:1910.07224.

Read in [NOTE-tmpfec4q](../notes.d/NOTE-tmpfec4q.md); its account is [THEORY-tmpyf4tu](../theory.d/THEORY-tmpyf4tu.md).

## Key takeaways

- Absolute learning progress lets a teacher find progress niches in a continuous space and avoid unfeasible regions, and catches forgetting.
- Regions are valued only by present progress; no experiment has a prerequisite whose practice yields no progress.

## Standing in the record

Read as a comparator the exchange names for automatic curriculum learning. Its Appendix A unlocking toy could be altered so that unlocking practice yields no reward, which would separate present-progress valuation from developmental value ([NOTE-tmpfec4q](../notes.d/NOTE-tmpfec4q.md)).
