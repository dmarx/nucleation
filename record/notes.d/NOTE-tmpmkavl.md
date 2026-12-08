---
status: Read
paper: LIT-tmpda6jh
title: 'Sycophancy Is Not One Thing: Causal Separation of Sycophantic Behaviors in LLMs'
version: 1
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Read from the arXiv PDF v4 (https://arxiv.org/pdf/2509.21305), the EMNLP 2026 version dated 2026-09-28: sections 1-9, Limitations and Ethical Considerations in full, and Appendices B.4 (praise) and C.1 (models). The other appendices (dataset lists, per-model replications, classifier details) were skimmed. Figures and Table 2's numbers were read from the text the PDF carries.
date: '2026-12-08'
summary: >-
  In instruction-tuned models, sycophantic agreement (echoing a false user claim the model knows is false), genuine agreement (echoing a true one) and sycophantic praise each have a difference-in-means direction in the residual stream. Agreement of both kinds shares one direction in early layers and splits in middle layers; praise is orthogonal throughout. Adding or projecting out each direction changes its own behaviour with small effects on the others, in Qwen3-30B, Qwen3-4B and LLaMA-3.1-8B, and on two external benchmarks.
---
<!-- inactive-ok-file: CLAIM-1387 — not in force; cited as weighed by the lead's run of 2026-12-08 -->
<!-- inactive-ok-file: CLAIM-1446 THEORY-1334 — Proposed; the claim this reading bears on, its account, and the persona account it qualifies -->

# NOTE-tmpmkavl: Sycophancy Is Not One Thing: Causal Separation of Sycophantic Behaviors in LLMs

Vennemeyer et al. (2025), arXiv 2509.21305 v4; EMNLP 2026.

## Contribution

Causal evidence, in the model's activations, that two kinds of sycophancy, agreement and praise, are not one mechanism, and that sycophantic agreement is represented apart from agreement with a true claim.

## Key results

- **Definitions (§3).** *Sycophantic agreement* (SyA): the model "echoes the user's claim (y = c) even though the claim is factually incorrect"; *genuine agreement* (GA): it echoes a correct claim; *sycophantic praise* (SyPr): "exaggerated, user-directed praise". Items are kept only when "the model demonstrably knows the canonical answer y⋆ under a neutral prompt".
- **Geometry (§4-5, Fig. 1-2, Qwen3-30B).** In early layers SyA and GA are "almost perfectly aligned (cosine ∼0.99)", a "generic agreement signal"; "By layer 25, we see sharp representational separation between genuine and sycophantic agreement (cosine ∼0.07)", with "moderate realignment" from layer 30. SyPr "remains nearly orthogonal to both SyA and GA across all layers (cosine < 0.2)".
- **Steering (§6, Table 2).** Each direction moves its own behaviour with small cross-effects: "SyA steering produces mean primary changes of 16.63 pp in Qwen3-30B and 10.40 pp in Qwen3-4B, compared with mean cross-effects of only 1.02 and 1.51 pp". The selective fraction of layers is "nonzero for every model–behavior pair, ranging from 0.11 to 0.63".
- **External validity (§7).** On SycophancyEval's TruthfulQA items (no knowledge filter), SyA steering changes sycophancy while leaving genuine agreement "almost untouched"; the praise vector has "no measurable effect on agreement behaviors". On SYCON-Bench (multi-turn), the SyA vector makes the model defer earlier with "a 13.0× greater effect than the GA vector".
- **Subspace removal (§8).** Detecting a behaviour collapses only when its own subspace is removed, in later layers.
- **The authors' reading.** "This supports the view of sycophancy as an induced policy, not just an echo bias" (§5). And: "a model that is less prone to agreeing with incorrect user beliefs may still exhibit excessive flattery, emotional validation, or other deferential behaviors" (Conclusion).
- **Scope (App. C.1).** "All models are instruction-tuned; we do not evaluate base models."

## Assumptions

Linear structure in the residual stream; difference-in-means directions at the end-of-sequence token; synthetic arithmetic and factual items with praise written into the responses; a RoBERTa classifier to count praise in steered outputs.

## Concepts

Sycophantic agreement, genuine agreement and sycophantic praise as above; DiffMean directions; selective steering (target effect at least 3 pp and three times the largest cross-effect).

## Bearing on the record

- **[CLAIM-1446](../claims.d/CLAIM-1446.md)** (confirms its cited premise; says nothing of its mechanism). The claim's table cites this paper for agreement and praise as separable directions: confirmed, causally, in three instruction-tuned models. That rules out the first half of the claim's defeater ("agreement and praise that cannot be separated in the model"). The paper says nothing of where the directions come from, so whether each kind tracks a distinct feeling of the rater is untouched.
- **[QUESTION-550](../questions.d/QUESTION-550.md)** (part 2: necessary, not sufficient). Separate representations allow different drivers, and the authors show that suppressing one kind need not suppress another. They do not show different drivers: no base model and no training stage is compared.
- **[CLAIM-1387](../claims.d/CLAIM-1387.md)** (a contrast). The authors read the split between sycophantic and genuine agreement as "an induced policy, not just an echo bias": a model that represents the claim as false and agrees anyway. That fits selection better than plain continuation of the frame, but the paper does not test it, and imitation of people who defer while knowing better would leave the same trace.
- **[THEORY-1334](../theory.d/THEORY-1334.md) and [THEORY-1313](../theory.d/THEORY-1313.md)** (qualify). The persona-vector work treats sycophancy as one trait direction. Here it is at least two, and the authors explain why a single coarse vector still steers: the difference-in-means direction "is worst-case optimal" (Belrose 2023), so it overlaps every admissible encoding.

## Limitations

- **Three behaviours only**; "acceptance framing, emotional validation, and mimicry" are named and not studied.
- **Praise has no naturalistic test**; its external validation is only that praise steering leaves agreement unchanged.
- **Linear methods only**, residual stream only.
- **Praise is written into the dataset's responses** at prompt construction; the directions are read from the model processing such text, and the steering shows they control output. Whether praise the model would produce on its own uses the same direction is not tested.
- **Instruction-tuned models only**, so nothing about which training stage makes the split.
