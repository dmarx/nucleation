---
number: 583
status: Open
formerly:
- QUESTION-tmp1k2qz
title: 'When the vocabulary budget for one fixed corpus is raised, does the optimal tokenization move token boundaries rather than only add them, under a downstream objective and for vocabularies built by merges?'
short_label: "Does budget move tokens?"
version: 1
tags:
- representation-learning
- information-theory
- linguistics
date: '2026-12-05'
line:
- learned-structure
- formal-apparatus
summary: >-
  The faithful tokenizer analogue of [CLAIM-387](../claims.d/CLAIM-387.md), which A2 §4 of the exchange
  "Universal Memory Schema Argument" (ChatGPT, 2026-12-05) reaches for
  and misses: A2 cites the result as one about changing resource
  constraints, then gives an example driven by a change of task. A first
  run by the assistant finds that under minimal token count the boundaries
  can cross, rarely, so the open part is a downstream objective and
  merge-built vocabularies. The question's form and the run are the
  assistant's (Claude, in this session); adopting it is the owner's call.
---

# QUESTION-583: When the vocabulary budget for one fixed corpus is raised, does the optimal tokenization move token boundaries rather than only add them, under a downstream objective and for vocabularies built by merges?

## Why it is a question

[CLAIM-387](../claims.d/CLAIM-387.md) (Active, demonstrated) holds that with the target fixed,
raising the information-bottleneck budget can reorganize the optimal
partition, {0,1,2 | 3} to {0,1 | 2,3}, neither refining the other; it
answers [QUESTION-244](QUESTION-244.md) for deterministic encoders. A2 §4 says "The
manuscript establishes that optimal representations under changing
resource constraints need not be hierarchical refinements of one
another", then gives `abc` split as ab|c or a|bc and argues: "If `ab` is
the relevant operational unit for one task, and `bc` for another, changing
tasks can motivate moving token boundaries rather than merely adding or
removing them." That is a change of task, which is [CLAIM-405](../claims.d/CLAIM-405.md)'s and
[CLAIM-152](../claims.d/CLAIM-152.md)'s ground (different criteria, crossing units), not [CLAIM-387](../claims.d/CLAIM-387.md)'s.
The analogue of [CLAIM-387](../claims.d/CLAIM-387.md) keeps the corpus and objective fixed and moves
only the vocabulary budget.

A2 adds: "A hierarchy of merges can encode useful representational
choices, but it does not establish that all desirable representational
organizations belong to that hierarchy." No turn shows a desirable
organization outside it.

## A first run (the assistant's, 2026-12-05)

Alphabet {a, b, c}; a corpus of three random strings of length 3 to 5
with integer weights; vocabularies of the alphabet plus k composites drawn
from the corpus's substrings; objective, least weighted token count, each
string segmented optimally by dynamic programming. For k = 1, 2 against
k + 1, with optima unique at both budgets, a string "crosses" when its
optimal boundary sets are incomparable. Run with `python3 -I`.

| corpora × budgets with unique optima | with a crossing string |
|---|---|
| 2,494 | 1 |

The one found: corpus {cbbab: 3, bbbba: 7, bbbab: 6}. At one composite
the optimum is {bbba} (cost 41), segmenting bbbab as bbba|b; at two it is
{bbab, bbbba} (cost 25), segmenting bbbab as b|bbab. Neither boundary set
refines the other. Checked by hand.

So under minimal token count crossing exists but is rare in this sample,
and optimal vocabularies as sets fail to nest far more often (260 of
6,000 corpus-budget pairs, in a first pass over strings of length 2
to 4), mostly because a larger
budget buys whole strings, which says little.

## What would answer it

- **Under a downstream objective.** The same comparison with the
  objective a model's loss on a fixed task, not token count: whether
  raising the vocabulary budget moves boundaries in the segmentations of
  the best tokenizers. Tao et al. (2024) and "Compute Optimal
  Tokenization" (2026), as A3 §3 reports them, say the optimal size moves
  with compute; neither, as reported, says whether boundaries cross.
- **For merge-built vocabularies.** Whether the best vocabulary at the
  larger budget is reachable from the best at the smaller by adding
  merges, or needs merges undone, which is the claim A2 makes about merge
  hierarchies without a case.
- A no would be a result that optimal tokenizations nest under the
  objectives that matter, a limit on the analogy with [CLAIM-387](../claims.d/CLAIM-387.md).
