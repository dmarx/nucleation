---
status: Read
paper: LIT-tmpt10hg
title: "Peng, Kleinberg and Garg, A Testable Theory of Atomic Features, read for what SAEs of different widths and data share, and what the recovery principle explains of feature splitting"
version: 1
history:
- version: 1
  date: '2026-12-18'
  note: >-
    Read on 2026-12-18 by the filer, not a delegated reader, from the
    arXiv PDF (https://arxiv.org/pdf/2610.05794, v1 of 5 October 2026,
    the only version, 80-odd pp.), via pdftotext. Read in full: §§1–6,
    Appendix C.1 to C.2 (setup and matching criteria), D.1 to D.5
    (fixed sparsity, seeds, exclusive matching, activation similarity,
    thresholds), F.1 and F.3 (fixed-sparsity hierarchies, letter
    prefixes) and G.1 (simulations). Not read: the proofs of Theorems
    1–3 (Appendices A and B), whose Lean formalization the authors
    report and which the filer did not check; Appendices E, F.2, F.4,
    G.2, H, I (manifolds) and J (platonic atoms), except as the main text
    summarizes them. Figures read through their captions and the numbers
    in the text. Checked by script: the percentages in Tables 6 and 7
    against their counts, and Theorem 2's power-law corollary (atoms
    recovered grow as m^(1−1/α); for p_i = i^(−α) with C = 1, the count
    over m^(1−1/α) is flat in m at α = 1.5, 2 and 3). Every quotation
    below rechecked by script against the text. No email address sent
    to any service.
date: '2026-12-18'
summary: >-
  If a representation is exactly a K-sparse non-negative code over M
  well-conditioned directions, that code is the unique efficient
  dictionary (Theorem 1), and a sparse dictionary of width m < M fitted
  near-optimally on a regular distribution recovers each atom more
  prevalent than a constant times the tail mass beyond the m-th (Theorem
  2), parent and children together under hierarchical correlation
  (Theorem 3). On TopK SAEs of width 512 to 131,072 over two embedding
  models, about 70% of 4K directions persist in every larger width,
  26–59% are shared across disjoint data splits, and parent recovery on
  letter prefixes falls and returns with width, though not at fixed
  sparsity.
---
<!-- inactive-ok-file: THEORY-1016 THEORY-965 THEORY-002 THEORY-tmpks2o4 THEORY-tmpe96o0 — Proposed, Deferred or new; the readings of this work and the entries it bears on -->

# NOTE-tmpxv14p: Peng, Kleinberg and Garg, A Testable Theory of Atomic Features, read for what SAEs of different widths and data share, and what the recovery principle explains of feature splitting

## Contribution

The paper takes the linear representation hypothesis as an exact
postulate and derives what sparse dictionaries of the wrong size, on the
wrong data, must still find. The answer, the "recovery principle", turns
the observed variability of SAEs (across seeds, widths and data, and
feature splitting) from evidence against a unique set of features into a
prediction of it: a dictionary sees a prefix of the atoms ordered by
prevalence, with the rest mixed into "molecules". It then measures what
SAEs of nine widths and five data splits share, with stated matching
criteria. The readings are [THEORY-tmpbzopm](../theory.d/THEORY-tmpbzopm.md) (the measurements),
[THEORY-tmpks2o4](../theory.d/THEORY-tmpks2o4.md) (the theorems) and [THEORY-tmpe96o0](../theory.d/THEORY-tmpe96o0.md) (the atomic and
molecular account of real representations).

## Key results

- **Postulate 1** (§3). "There exists an (M, K)-dictionary A, z such
  that" f(x) = Az(x) for every input: unit-norm directions with a lower
  restricted isometry property on 2K-sparse vectors, and a K-sparse
  non-negative code.
- **Theorem 1, unique efficient dictionary** (§3). If z is K-rich, any
  exact dictionary with the same size and sparsity, or smaller sparsity,
  or smaller size and less than twice the sparsity, is A, z "up to a
  permutation of indices". "any smaller dictionary that exactly describes
  f must have double the description length." The proof's step from
  local to global Hall's condition "appears to be a novel sufficient
  condition".
- **Theorem 2, the recovery principle** (§3). For a (ρ, c−, c+)-regular
  distribution, an (m, K)-dictionary within a constant factor of the
  optimal loss recovers atom i, by direction and by activation, whenever
  pi ≥ C·T(m), T(m) the prevalence mass of atoms beyond the m-th. Under a
  power law with α > 1, "at least the Ω(m^(1−1/α)) most prevalent atoms
  are recovered" (checked by the filer, above); the authors call the bound
  "not tight", and §6 "fairly weak guarantees", "a vanishing
  fraction of SAE size m". Corollaries 1 and 2 are P1 and P2.
- **Theorem 3, hierarchical recovery** (§3). Families of a parent and two
  children whose activation implies the parent's are recovered by
  activation when pi ≥ C·T(⌊m/3⌋). Directions are not unique there:
  Eq. 12 reparametrizes the parent's activation as zi + λzj with
  âj = aj − λai, and "alternative parameterizations are still equivalent
  in terms of when each feature is active."
- **P1, persistence across width** (§4, Fig. 2a; Tables 6, 7). TopK SAEs
  of width 512 to 131,072 on embeddings of 90M texts from
  gemini-embedding-2 (d = 3072) and llama-embed-nemotron-8b (d = 4096),
  k rising from 32 to 128 with width. "in SAEs of size 4,096, 72.6% of
  Gemini directions and 69.4% of Nemotron directions are persistent"
  (cosine ≥ 0.7 to some direction in every larger SAE, by maximum
  matching); 59.7% and 66.4% by activation correlation. The share is not
  monotone in width: 59.2% and 50.6% from width 512, 48.5% and 38.9% from
  32,768 (Table 6). At fixed k = 128 it is lower, 39–64%. Across seeds at
  equal width, 87.0% of 4K directions are matched and 54.5% of 32K
  directions (Table 7). "more prevalent features are more likely to be
  persistent (Figure 12)".
- **P2, sharing across data** (§4, Fig. 2b). SAEs of width 16,384 on four
  splits (wiki, no_wiki, and two random halves) and the full data share
  "between 26% and 59%" of directions, "while PCA dictionaries have
  substantially fewer (at most 15%, median 1%)". The disjoint pair
  wiki/no_wiki shares 26% (Gemini) and 29% (Nemotron).
- **P3, hierarchical recovery** (§4, Fig. 2c, 3a). On letter prefixes,
  cities and GBIF taxa, mean held-out F1 at every level "is highest at
  width 65K or 131K". The parent a-prefix feature's F1 falls and returns
  with width: "mesoscale feature splitting". "However, this effect
  disappears when we increase the sparsity of smaller widths to match the
  largest widths, suggesting that feature splitting may primarily be the
  result of over-constrained sparsity."
- **The molecular model** (§5, Tables 1, 2). Treating the 131K SAE's
  directions as "proxy atoms", a polysemantic 4K "transform" direction
  decomposes into atoms for the word, the Transformers franchise,
  electrical transformers, composed transformations and change; the
  a-prefix family goes from one molecule at 512, to parent–child
  molecules at 2,048, to separate atoms at 131K. The median cosine among
  a-prefix probe directions falls from 0.144 at 32K to 0.008 at 131K. The
  section is offered as "intended to be illustrative".
- **Across models** (§6; App. J, not read). The 131K Gemini and Nemotron
  SAEs share 11K features at Pearson 0.7 and 27K at 0.5.

## Assumptions

- **Exactness.** Postulate 1 is an exact identity, f(x) = Az(x) for all
  x, with exactly K active atoms per input in Theorem 2. Real embeddings
  are at best approximately so; no theorem bounds what approximation
  costs.
- **The dictionary's sparsity equals the atoms'.** Theorem 2's reference
  class has description length K; §3: "choosing appropriate k is
  important, but that there is some flexibility", shown only in
  simulation (G.1).
- **Regularity.** Every pair of atoms comes apart with probability at
  least ρ, and conditional activation densities are bounded above and
  below. Hierarchy violates it; Theorem 3 replaces it for families of one
  parent and two children, exactly one child active at a time.
- **Near-optimal training.** The learned dictionary is within a constant
  factor of the optimal loss in its class; nothing says SGD gets there.
- **The setting.** Pooled sentence embeddings of two models, not residual
  streams; the authors name residual streams as "A natural next step".

## Concepts

Atomic dictionary, atoms, atomic directions and features; dictionary size
m and description length k; efficient dictionary; K-richness;
(ρ, c−, c+)-regular and hierarchical regular distributions; prevalence pi
and tail mass T(m); direction recovery and activation recovery;
persistent features; maximum and exclusive matching; mesoscale feature
splitting; molecules and proxy atoms; the "vocabulary construction game";
a "rigidity principle"; platonic atoms. Terms of art: lower restricted
isometry property (compressed sensing), Hall's condition, TopK SAEs,
feature absorption (Chanin et al.), the Swadesh list.

## Connections

Postulate 1 is the authors' COLT formalization ([14], registered as
[LIT-tmp7ojyl](../literature.d/LIT-tmp7ojyl.md), unread). The instability it answers is Paulo and Belrose's
seed result and Fel et al.'s, both cited, neither held. Feature splitting
is cited to Chanin et al., Bussmann et al. (Matryoshka SAEs) and
Templeton et al. ([LIT-1533](../literature.d/LIT-1533.md), read in [NOTE-1178](NOTE-1178.md)); the record's reading of
splitting is [THEORY-1016](../theory.d/THEORY-1016.md). The sparsity argument follows Chanin and
Garriga-Alonso's "Sparse but wrong", not held. The manifold appendix
answers Engels et al. ([LIT-322](../literature.d/LIT-322.md)); the platonic appendix extends Huh et al.
([LIT-302](../literature.d/LIT-302.md)). Neither appendix was read.

## Bearing on the record

- **[THEORY-1016](../theory.d/THEORY-1016.md)** (rival; meets half of its `promote_when`'s test, in
  letter). It is the measurement that reading asks for: dictionaries of
  increasing width on a real model, across seeds and with a stated
  matching criterion. It meets neither of its clauses cleanly. The
  refutation clause, dictionaries converging "on one set as width grows,
  the same across seeds and penalties", is not met: about 40–70% of
  directions persist, and 54.5% of 32K directions match across seeds.
  The bearing-out clause, features at one width being "sums or
  refinements of features at another", is met in letter by the molecules
  of §5, which are exactly sums of 131K features. The paper reads them as
  the opposite of a resolution: a unique set seen through a budget. The
  disagreement is over whether a finite set exists that every wider
  dictionary converges to, which this paper asserts from Postulate 1 and
  [THEORY-1016](../theory.d/THEORY-1016.md) denies. Neither dataset reaches a width where the set
  stops growing. Filed as rival accounts ([THEORY-tmpe96o0](../theory.d/THEORY-tmpe96o0.md) `rivals`
  [THEORY-1016](../theory.d/THEORY-1016.md)); a dated note on [THEORY-1016](../theory.d/THEORY-1016.md).
- **[QUESTION-274](../questions.d/QUESTION-274.md)** (bears on it; leaves it open). It measures whether the
  units survive a change of width, seed and data, the premise the
  question's doubt rests on, and finds a large persistent core and a
  remainder that does not persist. It builds no circuits.
- **[THEORY-992](../theory.d/THEORY-992.md)** (parallel, from another model family). Prevalence
  predicts persistence (Fig. 12, App. D.7, not read beyond the main
  text's sentence), and Theorem 2 gives a threshold of the same kind: an
  atom is recovered once its prevalence exceeds a multiple of the tail
  mass, which for a power law of exponent α scales as m^(1−α).
  Templeton et al.'s 1/m rescaling is that form at α = 2, but the bound is
  not tight, so the agreement tests nothing. A dated note.
- **[CLAIM-148](../claims.d/CLAIM-148.md)** (corroborates its nonnegative case; added on the owner's
  question the same day). Theorem 1 gives conditions under which a
  nonnegative sparse factorization's data-dependent gauge reduces to
  permutations: richness of the realized supports, and sparsity, not
  nonnegativity. Eq. 12 is that gauge returning under hierarchy, as the
  change of factors A = [[1, −λ], [0, 1]]. It survives because it leaves
  every support unchanged when the child implies the parent; checked by
  script. [THEORY-tmpks2o4](../theory.d/THEORY-tmpks2o4.md) `corroborates` [CLAIM-148](../claims.d/CLAIM-148.md); a dated note there.
- **[CLAIM-385](../claims.d/CLAIM-385.md) and [THEORY-019](../theory.d/THEORY-019.md)** (application). A spectrum fixes no basis
  inside a near-degenerate eigenspace, so the PCA baseline's low
  cross-data match rate is expected of any data, which is the Limitation
  below. A dated note on [CLAIM-385](../claims.d/CLAIM-385.md).
- **[THEORY-002](../theory.d/THEORY-002.md) and [CLAIM-193](../claims.d/CLAIM-193.md)** (contrast). The record holds that kernel
  convergence fixes a representation only up to the symmetry of what is
  observed, and that a distinction beyond it is the analyst's. Theorem 1
  says sparsity, with richness, fixes the basis up to permutation, except
  under hierarchy (Eq. 12). Sparsity is a nonlinear criterion, so this
  does not contradict [CLAIM-269](../claims.d/CLAIM-269.md)'s statement about linear readouts. Whether
  choosing sparsity is itself the analyst's distinction is offered to the
  owner, not filed. A dated note on [THEORY-002](../theory.d/THEORY-002.md) only.
- **[THEORY-965](../theory.d/THEORY-965.md), [THEORY-991](../theory.d/THEORY-991.md)** (background). Persistence and sharing are
  measured on decoder directions and activation correlations. The paper
  tests no causal role and no comparison with neurons.

## Limitations

- **Width and sparsity move together.** k rises from 32 to 128 with
  width, and the U-shaped parent recovery that is P3's most distinctive
  evidence "disappears" at fixed k. By the authors' own account that
  makes over-tight sparsity, not width, the main cause of the splitting
  they observe. Their molecular model has both causes, budget in size and
  in description length; the data support the second.
- **P1's headline is the peak.** "About 70%" is the 4K source. From 512
  it is 51–59%, from 32K 39–49%, though a 32K source has only two larger
  SAEs to match. Persistence is not shown to grow as a prefix would
  predict, and cross-seed agreement at equal width falls from 87% at 4K to
  55% at 32K, so the larger SAEs' disagreement is partly seed noise.
- **P2's baseline is weak.** PCA's orthogonal, variance-ordered basis
  mixes near-degenerate directions arbitrarily, so a low PCA match rate
  is expected of almost any data. The telling reference is the
  cross-seed rate at the same width (16K), which is not reported. The
  disjoint pair (wiki/no_wiki) is the low end, 26–29%.
- **No null for P1.** Nothing shows what persistence a dictionary family
  would show on data without a sparse atomic structure. The resolution
  picture also expects coarse features to persist where they do not
  split.
- **The theorems are for an exact postulate.** Theorem 2's constant C is
  unspecified and its guarantee a vanishing fraction of m, so the
  measured percentages are not predictions of it. The authors say AI
  proved "the ultimate theorem statements" and the proofs are checked in
  Lean; the filer read neither.
- **Embeddings, not residual streams**, and two models: the setting of
  every SAE result the record holds (Claude 3 Sonnet, one-layer models,
  Gemma) is untested here.
