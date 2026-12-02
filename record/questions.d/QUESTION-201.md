---
number: 201
# Don't copy this file by hand — run `luria new question`. A QUESTION is an
# open question the record's own argument is organised around. Claims and
# THEORY readings name it in `answers`, and its page shows both (ADR-032).

# Open | Answered | Dissolved | Deferred | Superseded
status: Open
formerly:
- QUESTION-tmpymmv6

# The question, as a question. Repeat it as the `# QUESTION-…:` heading.
title: 'Do random patterns stored by the Hebbian outer-product rule stay attractors with basins of nonzero width up to a load near 0.14N at large N, does recall then collapse for every pattern at once, and at what overlap do two stored patterns fuse?'

version: 2
history:
- version: 2
  date: '2026-12-02'
  note: >-
    At the line hygiene of 2026-12-02 (ADR-tmprvith, after the pilot of
    #918): carries learned-structure as well, as proposed in the black-
    sheep sections of the line summaries, rechecked and checked against
    ADR-085. No other change.
tags:
- complex-systems
- neuroscience
date: '2026-10-20'

# REQUIRED: the line of inquiry, from `lines` in luria.yaml.
line:
- nucleating-argument
- learned-structure
summary: >-
  The promotion condition formerly on [THEORY-272](../theory.d/THEORY-272.md). [THEORY-272](../theory.d/THEORY-272.md) was narrowed
  to Hopfield's 1982 simulations at N = 30 and 100 and promoted on
  2026-10-20 ([ADR-047](../decisions.d/ADR-047.md) v3). Whether the capacity, collapse and fusion it
  measured hold at large N is open.

# refines: [QUESTION-000]   # the broader question this sharpens

---

<!-- unresolved-ok-file: QUESTION-000 — the placeholder a new document replaces -->

# QUESTION-201: Do random patterns stored by the Hebbian outer-product rule stay attractors with basins of nonzero width up to a load near 0.14N at large N, does recall then collapse for every pattern at once, and at what overlap do two stored patterns fuse?

## Why it is a question

[THEORY-272](../theory.d/THEORY-272.md) holds what Hopfield measured at N = 30 and 100. Recall
degrades severely near 0.15N random patterns. An extra pattern 10 bits
from another at N = 100 often fuses with it. At 25-fold overload, no
stored pattern stays stable. Hopfield expects the 0.15N figure "for all
large N" from a Gaussian estimate of the crosstalk, but he shows it only
at N ≤ 100, and the record holds no large-N treatment. Until 2026-10-20
this was [THEORY-272](../theory.d/THEORY-272.md)'s promote_when.

## What would answer it

- A reading of the analytic treatment of the same model (Amit,
  Gutfreund and Sompolinsky 1985 and 1987, or an equivalent).
- A simulation at N in the thousands, showing that stored random
  patterns are attractors with basins of nonzero width up to a load near
  0.14–0.15N, that recall then collapses for all patterns rather than
  degrading pattern by pattern, and at what overlap two patterns fuse.

Against it: the capacity scaling failing at large N, or the large-N
basins shrinking to zero width at any load.

What would not answer it: another simulation at N = 30 or 100, the sizes
[THEORY-272](../theory.d/THEORY-272.md) already rests on.

## Note of 2026-11-15: a lead from Ramsauer et al.

Ramsauer et al. ([LIT-2651](../literature.d/LIT-2651.md), §1) cite, from other authors, the large-N capacity of the Hebbian Hopfield network:

- Cd/log(d) random patterns for error-free recall, C < 1/2 for a fixed stable pattern and C < 1/4 if all patterns are stable (McEliece et al. 1987);
- "allowing small retrieval errors, the storage capacity is about 0.138d", citing Crisanti et al. 1986, Hertz et al. 1991 and Torres et al. 2002.

The 0.138 figure is consistent with [THEORY-272](../theory.d/THEORY-272.md)'s small-N 0.15N and with the 0.14N in this question's title. It also separates two senses of capacity that the question needs to keep apart: error-free recall, which falls as 1/log N, and recall with small errors, which is linear in N.

This is a citation, not a reading. It answers nothing. It names where the answer can be read: Crisanti et al. 1986, Hertz, Krogh and Palmer 1991, and McEliece et al. 1987, beside the Amit, Gutfreund and Sompolinsky papers already named here. [THEORY-272](../theory.d/THEORY-272.md) is unchanged. No status change.
