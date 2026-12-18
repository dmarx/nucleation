---
status: Read
paper: LIT-tmpt10hg
title: "Peng, Kleinberg and Garg, A Testable Theory of Atomic Features, read for what SAEs of different widths and data share, and what the recovery principle explains of feature splitting"
version: 4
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
- version: 2
  date: '2026-12-18'
  note: >-
    The remaining appendices read the same day, at the owner's "read the
    appendices". Read in full: A and B, the proofs of Theorems 1–4,
    followed step by step; C.3 to C.5; D.6 and D.7; E; F.2 and F.4; G.2;
    H; I; and J, the prose and the matching. The example tables of F.4,
    H, I and J (Tables 8, 9 and 11 to 24) were skimmed. Figures 16 to 20
    were read from the rendered PDF pages, not their captions alone.
    Checked by script: Lemma 4, the local-to-global Hall lemma, on 279
    random bipartite graphs meeting both its conditions, with no
    counterexample. Without condition (ii), 20,008 graphs meeting (i)
    alone violated Hall's condition. Also checked: the size of the
    constants in Lemma 5 and Theorem 2. Key results, Limitations and
    Bearing revised; the earlier text kept where it still holds.
- version: 3
  date: '2026-12-18'
  note: >-
    An Assessment section added at the owner's request, after the owner
    read the filing as negative on the paper: the paper's strengths and
    the filer's net verdict, which the Limitations alone did not state. No
    finding changed.
- version: 4
  date: '2026-12-18'
  note: >-
    Garg, Kleinberg and Peng read the same day (LIT-tmp7ojyl,
    NOTE-tmp85pqj): the statement that Postulate 1 is their COLT formalization
    is corrected. Postulate 1 shares its linear representation, not its
    linear readout.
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
- **Across models** (§6; App. J). The 131K Gemini and Nemotron SAEs share
  11K features at Pearson 0.7 and 27K at 0.5. Across all nine widths,
  "the number of matched pairs increases with SAE width, while the
  fraction of each dictionary that is matched generally decreases" (Fig.
  28). The twelve example pairs have Pearson 0.3 to 0.9.
- **The proofs** (App. A, B). Theorem 1 rests on Lemma 3: richness puts
  every K-atom span inside some K′-span of the rival dictionary. The case
  M′ < M is closed by Lemma 4, a local-to-global Hall's condition. It
  says that if Hall's condition holds for sets of at most 2K and sets of
  at most K have at most 2K − 1 neighbours, it holds globally; its proof
  builds a spanning tree on a minimal violator. Theorem 4 (generic
  rigidity, after Sitharam et al.) counts dimensions with Sard's theorem:
  for almost every A, any other exact dictionary with the lower isometry
  property has M′ > M/2, whatever its sparsity. Theorem 2 chains three
  lemmas. Lemma 5: a support span reconstructed to error δ is matched by a
  single learned support span. Lemma 6: intersections of matched spans
  are matched. Lemma 7: geometric matching gives activation recovery,
  using only the non-negativity of ẑ and the upper density bound, "It
  does not assume that ẑ(x) minimizes the reconstruction error for each
  x". The sign of a recovered direction is fixed by the lower density
  bound. Theorem 3 recovers activations only.
- **The constants.** Lemma 5's radii shrink as rⱼ₊₁ = γrⱼ/(16K), and δ
  scales as α^(K+2) with α ≤ r_K/8. Computed here: with γ = 0.5 and c− =
  0.5, δ is about 10^−217 at K = 8 and 10^−3377 at K = 32, so the
  theorem's C exceeds 10^217 and 10^3377. Theorem 2 is qualitative.
- **Simulations with planted atoms** (App. G.2). At α = 1.6 and k = K =
  8, "mean activation persistence across source widths ranges from
  93.6–96.1% for flat data and 91.9–99.1% for hierarchical data".
  "persistent decoder directions need not imply persistent activation
  patterns" when sparsity is badly misspecified.
- **Prevalence and persistence** (App. D.6, D.7). Prevalence predicts
  persistence with AUC 0.80 to 0.92 at widths 16K to 65K, "weaker at the
  smallest widths". The prevalence curves of Fig. 10 "partly reflect"
  the budget's arithmetic and are "descriptive evidence consistent with
  the recovery principle, rather than identifying atoms on their own".
- **Hierarchy at fixed sparsity** (App. F, Figs. 16–20, read from the
  rendered pages). At k = 128 the a-prefix parent's F1 is about 0.9 at
  every width from 512 to 131K, and so are most letters' (Fig. 20). The
  U-shape of Fig. 19 occurs only under the width-coupled schedule. The
  s-prefix parent is never recovered under either schedule (F1 about
  0.4). Simultaneous parent–child recovery (Fig. 18) is strongly
  model-dependent: for Gemini it reaches about 0.95 of continent–country
  pairs and 0.45 of taxonomy pairs, for Nemotron about 0.28 and 0.1.
  Continent was elicited by a question prompt: "without this elicitation,
  SAEs at no widths reliably could detect the continent".
- **Extracted hierarchies** (App. F.4). Edges come from activation
  containment with a lift threshold of five: 154,316 ancestor pairs, and
  114,762 after removing shortcuts. Figure 3b's Food and Music trees are 66
  features "selected" by inspection, labelled by Codex, and "not an
  exhaustive taxonomy".
- **Molecules** (App. H). The prefix molecules are unconstrained
  least-squares fits on 23 proxy-atom directions, with negative and small
  coefficients omitted from the display. The "transform" molecule is a
  17-term orthogonal matching pursuit fit, of which the five largest
  terms are shown; its activating examples are hand-selected to
  "illustrate semantic selectivity rather than estimating its corpus
  frequency".
- **Manifolds from atoms** (App. I). PCA of 12 month features' activations
  on the 366 "[Month] [Day]" strings, and of 8 colour features' on 374
  saturated hex colours, gives a circle. It uses activations only, so
  the geometry arises "purely from correlation in activations, not
  correlation in feature directions" (Fig. 27). The features were chosen
  by inspection, from prevalence ranks for colour. The colour features
  fire on colour words in several languages and on WikiArt images,
  outside the training corpus.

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

Postulate 1 builds on the authors' COLT paper ([14], [LIT-tmp7ojyl](../literature.d/LIT-tmp7ojyl.md),
read in [NOTE-tmp85pqj](NOTE-tmp85pqj.md)), but is not its formalization. The COLT paper's
features are signed and its subject is reading them with linear probes,
at a cost of about k² log m dimensions. Postulate 1 keeps that paper's
f = Az and its nonlinear, compressed-sensing readout, and adds
nonnegativity and a lower restricted isometry property. The instability it answers is Paulo and Belrose's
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

## Assessment

The filer's verdict, added on 2026-12-18 because the sections above list
mostly qualifications. The paper is solid and worth having. Its thesis is
plausible and not established.

**Strengths.**

- **A real theorem.** Theorem 1 proves uniqueness of an exact sparse code
  across dictionary size and sparsity together, not only at a fixed size.
  That goes beyond the classical identifiability results the paper cites.
  The local-to-global Hall lemma that carries it appears to be new, and it
  held under the filer's check. Lemma 7's step from geometric to
  activation recovery, with no assumption that the encoder is optimal, is
  clean.
- **A testable form of a vague debate.** Whether SAE features are unstable
  artefacts or real units had been argued mostly from examples, the
  record's own [THEORY-1016](../theory.d/THEORY-1016.md) among them. The paper derives predictions that
  could have failed and measures them with stated matching criteria. It
  releases its code and reports a Lean check of its theorems.
- **Candour.** The authors name the sparsity confound, call the molecular
  model "intended to be illustrative", and say the prevalence curves
  "partly reflect" the budget's arithmetic. Several of the Limitations
  below are theirs first.
- **The fixed-sparsity result supports the core.** At k = 128, parent and
  child features are recovered together at every width (Fig. 20). That
  is P3 holding cleanly, as the theorems expect when the dictionary's
  sparsity matches the atoms'. What fails is the add-on prediction of
  mesoscale splitting, a dip and return driven by width. It is not the
  central claim.

**Reservations.** The empirical support is moderate:

- persistence on real embeddings is far below what planted atoms give;
- the headline share is the best width;
- the theorems are qualitative, so the experiments test their shape and
  not their numbers;
- the setting is two embedding models.

These are reasons the atomic reading ([THEORY-tmpe96o0](../theory.d/THEORY-tmpe96o0.md)) stays Proposed, not
reasons to discount the paper. Its measurements are filed Active
([THEORY-tmpbzopm](../theory.d/THEORY-tmpbzopm.md)), and the record now holds a serious rival to its own
reading of SAE features.

## Limitations

- **Width and sparsity move together.** k rises from 32 to 128 with
  width, and the U-shaped parent recovery that is P3's most distinctive
  evidence "disappears" at fixed k. By the authors' own account that
  makes over-tight sparsity, not width, the main cause of the splitting
  they observe. Their molecular model has both causes, budget in size and
  in description length; the data support the second. The rendered
  figures confirm it: at fixed k = 128 the parent is recovered at about
  0.9 from width 512 up (Fig. 20), so the size-budget splitting the model
  predicts for a family given too few features is not seen even at the
  smallest width.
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
- **The theorems are for an exact postulate, and are qualitative.**
  Theorem 2's constant is astronomically large (above 10^217 at K = 8)
  and its guarantee a vanishing fraction of m. The measured percentages
  are not predictions of it, and it cannot say at what width a given
  atom appears. The authors say AI proved "the ultimate theorem
  statements" and the proofs are checked in Lean. The filer followed the
  proofs step by step (above) and found no gap. The filer did not check
  the Lean files, and is not an independent reader under [ADR-068](../decisions.d/ADR-068.md) step 8.
  Blemishes only: Lemmas 3 and 4 are cited in the proofs as
  "Proposition 3" and "Proposition 4".
- **Real persistence falls far short of planted persistence.** With
  planted atoms and matched sparsity, persistence is 92–99% (App. G.2).
  The embeddings give 39–73% by direction and 60–66% by activation from
  4K. Either the embeddings depart from Postulate 1, or the SAEs are far
  from its regime (M much larger than 131K, or k far from K). The paper
  does not say which.
- **P3 rests mostly on one model and curated examples.** Nemotron
  recovers few parent–child pairs in geography and taxonomy (Fig. 18).
  The continent labels needed an elicitation prompt. The hierarchies and
  molecules shown are selected by inspection, by the authors' own
  account.
- **Embeddings, not residual streams**, and two models: the setting of
  every SAE result the record holds (Claude 3 Sonnet, one-layer models,
  Gemma) is untested here.
