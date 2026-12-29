---
number: 18
status: Active
formerly:
- THEORY-tmp053xo
title: 'LM final-layer inner product is not intrinsic'
short_label: "No intrinsic LM metric"
statement: >-
  Softmax training identifies a language model's final-layer representation
  only up to an invertible linear map, so no inner product on it is
  intrinsic, and Park, Choe and Veitch's causal inner product is fixed by a
  stipulation
version: 5
history:
- version: 2
  date: '2026-10-14'
  note: >-
    After the close reading NOTE-738 (LIT-253). The cross-reference
    "LIT-253 starts from the same symmetry" was confirmed. The paper is
    added as a further instance of the thesis: to compare models invariantly
    under that symmetry it moves to log-odds coordinates against a pivot
    label, and picks the pivot, left-out label and input set to minimize the
    distance (Thm 4.7, App. E.3). LIT-253 added to the sources.
- version: 3
  date: '2026-10-14'
  note: >-
    Connections now names two accounts filed today that bear on the thesis
    from the comparison side: THEORY-236 (LIT-254), that an index
    invariant to every invertible linear map is degenerate at full rank,
    and THEORY-230 (LIT-936), a geometry of the output laws that no
    output-preserving reparameterization changes.
- version: 4
  date: '2026-10-27'
  note: note
- version: 5
  date: '2026-12-18'
  note: >-
    Garg, Kleinberg and Peng read (NOTE-2597): a dated note on the
    same duality in a capacity bound for sparse features, and on the inner
    product their geometry result presupposes. No relation written here.
tags:
- representation-learning
- mathematics
date: '2026-09-30'
source:
- LIT-304
- LIT-323
- LIT-253
extends:
- THEORY-017
summary: >-
  Park, Choe & Veitch (2023), [LIT-304](../literature.d/LIT-304.md), prove the invariance γ ↦ Aγ + β,
  λ ↦ A⁻ᵀλ (eq. 3.1). They choose M = Cov(γ)⁻¹ by setting a free diagonal
  D = I, and admit they have no principle for choosing D. [NOTE-302](../notes.d/NOTE-302.md) derives,
  and the filer re-checked, that Cov(γ) alone is compatible with every
  positive-definite M. So the paper's remark that most inner products are
  ruled out holds only once the true concept directions are known. Under
  superposition ([LIT-323](../literature.d/LIT-323.md)) no inner product can make all features orthogonal.
---
<!-- pattern-ok-file: retired-citations THEORY-2693 — filed 2026-12-18 from the reading of Garg, Kleinberg and Peng, Proposed and new -->
<!-- pattern-ok-file: retired-citations THEORY-1016 — Proposed; the sparse-autoencoder resolution account, cited as open -->
<!-- pattern-ok-file: retired-citations CLAIM-852 — Proposed, new or Deferred; filed on 2026-11-21 from the readings of that day -->

# THEORY-018: LM final-layer inner product is not intrinsic

## Source

- Park, Choe & Veitch (2023), [LIT-304](../literature.d/LIT-304.md): §3 (eq. 3.1), Def. 3.1, Thms 3.2 and 3.4, §3.2 and App. D.2, as read in [NOTE-302](../notes.d/NOTE-302.md).
- Supporting: Elhage et al. (2022), [LIT-323](../literature.d/LIT-323.md), as read in [NOTE-278](../notes.d/NOTE-278.md), for the superposition limit.
- Supporting: Nielsen et al. (2025), [LIT-253](../literature.d/LIT-253.md), Thm 2.2, Defs. 4.5–4.6, Thm 4.7 and App. E.3, as read in [NOTE-738](../notes.d/NOTE-738.md), for a further instance of the same choice.

## What was actually shown

**The invariance, proved in the source.** P(y | x) ∝ exp(λ(x)ᵀγ(y)) is
unchanged by γ ↦ Aγ + β and λ ↦ A⁻ᵀλ, for any invertible A. So the
final-layer context vectors and the unembeddings are identified at best up to
GL(d). Inner products between concept directions are not preserved,
⟨γ̄_W, γ̄_Z⟩ ≠ ⟨Aγ̄_W, Aγ̄_Z⟩, and Euclidean cosine has no meaning until an
inner product is chosen ([NOTE-302](../notes.d/NOTE-302.md), C3).

**The choice, conceded in the source.** A causal inner product is one that
makes causally separable concepts orthogonal (Def. 3.1). Which concepts are
separable is the authors' judgement. Under such an inner product, the Riesz
map sends each concept's unembedding direction to its steering direction
(Thm 3.2). Thm 3.4 assumes d mutually separable concepts whose directions G
form a basis, and uncorrelatedness over the vocabulary. It then gives
M⁻¹ = GGᵀ and GᵀCov(γ)⁻¹G = D for a positive diagonal D. Setting D = I gives
M = Cov(γ)⁻¹. The paper says "We do not have a principle for picking out a
unique choice of D" ([NOTE-302](../notes.d/NOTE-302.md)).

**What the data constrain, derived by the reader.** Take any symmetric
positive-definite M. Let LLᵀ = M⁻¹, let O diagonalise LᵀCov(γ)⁻¹L, and set
G = LO. Then both equations hold. So the covariance by itself excludes no
inner product, the Euclidean one included, since M = I is met by taking G to
be the eigenvectors of Cov(γ). An inner product is ruled out only by
knowledge of the true concept directions G, and given G, M = (GGᵀ)⁻¹ has no
freedom left ([NOTE-302](../notes.d/NOTE-302.md)). [NOTE-302](../notes.d/NOTE-302.md) checked this for d = 6, and I re-checked it
when filing. Both equations hold to about 4·10⁻¹⁶.

**A limit from superposition ([NOTE-278](../notes.d/NOTE-278.md)'s inference).** No inner product
makes more than d nonzero directions pairwise orthogonal. Def. 3.1 asks for
all separable concepts to be orthogonal, and Thm 3.4 wants d of them to form
a basis. Applied to more than d superposed features, the framework must
either declare most of them non-separable or fail. The 27 concepts tested in
d = 4,096 never reach that limit.

This is [THEORY-017](THEORY-017.md)'s thesis for an ML model with a larger group. For a
softmax output the intrinsic symmetry is GL(d), not O(d). So not even an
inner product is intrinsic, and the analyst supplies one from separability
judgements and a stipulation.

## What this does not say

- **That Cov(γ)⁻¹ is a bad choice.** On Gemma-2B the Euclidean product fails
  and the whitened one recovers the expected structure. On LLaMA-2 the
  Euclidean product "somewhat works" (App. D.2). The claim is about what is
  identified, not what is useful. The evidence for either is read from
  heatmaps, with no statistic ([NOTE-302](../notes.d/NOTE-302.md)).
- **Anything about intermediate layers.** The argument uses the softmax
  symmetry, which acts only on the final context vector and the
  unembedding. Interpretability at hidden layers faces a different, unstated
  group ([NOTE-302](../notes.d/NOTE-302.md)).
- **That kernel comparisons across models are meaningless.** The context
  kernel λ(x)ᵀλ(x′) is not identified at the output, so [THEORY-004](THEORY-004.md)'s premise
  of a given kernel is an extra choice there. The Platonic hypothesis's
  kernels ([LIT-302](../literature.d/LIT-302.md)) are average-pooled hidden states, where this argument
  does not directly apply ([NOTE-286](../notes.d/NOTE-286.md)).
- **That a Riesz argument forces a unique factorisation.** Riesz carries over
  whatever inner product it is given and supplies none ([NOTE-302](../notes.d/NOTE-302.md);
  record/curation.d/2026/09/29/230637.md).

## Connections

[LIT-253](../literature.d/LIT-253.md) (Nielsen et al.) starts from the same symmetry. It is also a further instance of
this theory's thesis. To compare models in a way invariant to that
symmetry, the authors move to the identified coordinates Lᵀf(x), the
log-odds of each label against a pivot label y₀, and then standardize and
compare them up to an orthogonal map (Defs. 4.5–4.6, Thm 4.7). Those
coordinates depend on the pivot, the label set and the left-out label, and
in the experiments these are chosen to make the distance smallest (App.
E.3). So a usable geometry again comes from a choice, here of basis rather
than of inner product ([NOTE-738](../notes.d/NOTE-738.md)).

Engels et al.'s
separability index and cosine clustering are Euclidean too, and so are
relative to a choice this theory says is not given ([NOTE-273](../notes.d/NOTE-273.md)).

Two accounts filed on 2026-10-14 bear on the thesis from the comparison
side. [THEORY-236](THEORY-236.md) (Kornblith et al., [LIT-254](../literature.d/LIT-254.md), Thm 1): an index
invariant to every invertible linear map takes one value on all
representations whose rank equals the number of examples. So a comparison
invariant to everything the softmax leaves free says nothing once the
representation is wide enough. A usable one must fix a smaller group by
stipulation, or compare in identified coordinates. [THEORY-230](THEORY-230.md) (Picozzi, [LIT-936](../literature.d/LIT-936.md)) moves the
comparison to the outputs: the Fisher–Rao geometry of the next-token laws
is a function of the laws alone, so no output-preserving
reparameterization, this account's GL(d) among them, changes it.

## Note of 2026-10-27: the residual stream's freedom, and dictionaries as a choice of basis

Two of the circuits works read on 2026-10-26 at the owner's request bear
on the same freedom inside the network, where this account concerns only
the last layer.

- **The internal form.** Elhage et al.'s framework ([LIT-1534](../literature.d/LIT-1534.md),
  [NOTE-1189](../notes.d/NOTE-1189.md)) states it for the residual stream: it has no privileged
  basis, and rotating it together with every matrix that reads from or
  writes to it leaves the model unchanged. The framework's path
  expansion ([THEORY-988](THEORY-988.md)) is built from products that the rotation
  leaves alone.
- **A dictionary is a choice of basis.** A sparse autoencoder's
  dictionary is one choice inside this freedom, fixed by sparsity, and
  the number of its units is a further choice: features split and merge
  as the dictionary grows ([THEORY-1016](THEORY-1016.md)), and which concepts get a
  feature depends on their frequency relative to its size
  ([THEORY-992](THEORY-992.md)). Towards Monosemanticity's agreement of features
  across two seeds (median activation correlation 0.72, against 0.46 for
  neurons; [NOTE-1191](../notes.d/NOTE-1191.md)) is a check that the choice reproduces, not a
  proof that it is unique.

The account, which concerns the final layer under softmax training, is
unchanged.

## Note of 2026-11-21: Xu, and Acharya, Rimal & Dhakal, read

Two readings that measure in the final representation, and that this
account qualifies ([NOTE-2249](../notes.d/NOTE-2249.md), [NOTE-2251](../notes.d/NOTE-2251.md)). Xu's logit distance is,
up to the vocabulary size, the squared length under Park, Choe and
Veitch's causal inner product (App. B), and Xu's singular ranking and
"equal length" depend on the Euclidean inner product on the normalized
state; the quotient of the two metrics and its generalized eigenvectors do
not. Acharya, Rimal and Dhakal find that whitening by the causal inner
product helps cross-lingual transport no more than Haar-random
eigenvectors with the same eigenvalues: "any observed benefit of WCA is
attributable to spectral regularization" (§4), which fits this account's
thesis that the causal inner product's eigenbasis is stipulated, not
intrinsic. Their sign flip between activation-side and vocabulary-side
concept vectors is what Park et al.'s Riesz map predicts under that
stipulation ([CLAIM-852](../claims.d/CLAIM-852.md)). No relation written here; the claim grounds
on this account.

## Note of 2026-12-18: Garg, Kleinberg and Peng, read

Garg, Kleinberg and Peng (2026, [LIT-4347](../literature.d/LIT-4347.md), [NOTE-2597](../notes.d/NOTE-2597.md)) bound the
capacity of a sparse linear code read back by linear probes.

**The same duality.** Their condition is that each probe bᵢ pairs to
about 1 with its feature's writer aᵢ and to about 0 with every other
writer. That depends only on BᵀA, so it is invariant under A ↦ GA,
B ↦ G⁻ᵀB for any invertible G. This is this account's γ ↦ Aγ,
λ ↦ A⁻ᵀλ, with writers in the embedding's role and probes in the
unembedding's. The paper does not name the invariance.

**What their geometry results then show:**

- **Proposition 9.** A feature's writer and probe can be nearly
  orthogonal while all writers, and all probes, are nearly parallel. In
  this account's terms, that is what the freedom allows.
- **Proposition 11.** It restores one direction per feature and
  orthogonality across features once every Euclidean norm is bounded
  near 1. That bound is a stipulation of the kind this account says
  Park et al. make with D = I. It is stated in the coordinates given, so
  the orthogonality it yields is orthogonality in their inner product.

Filed as [THEORY-2693](THEORY-2693.md) (Proposed), whose last clause is this point, and
the filer's.
