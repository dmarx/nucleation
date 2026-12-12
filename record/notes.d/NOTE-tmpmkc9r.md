---
status: Read
paper: LIT-4093
title: 'Hopkins — an author''s exposition of learning in constant memory by keeping a sample that infers what the whole sample infers'
version: 1
history:
- version: 1
  date: '2026-12-11'
  note: >-
    Read in full by the lead worker of the lead to read Hopkins, Kane,
    Lovett and Moshkovitz on bounded-memory active learning, for
    orientation before the paper, at
    https://ucsdml.github.io/jekyll/update/2021/11/21/al-memory.html,
    fetched 2026-12-11 with no obstacle. Its figures were not seen (the
    text was extracted from the page's HTML). No email address was sent
    to any service.
date: '2026-12-11'
summary: >-
  Hopkins's post walks from thresholds (keep the two points nearest the
  boundary) to lossless compression and the rectangle scheme with the
  odd-one-out query. It adds nothing the paper does not prove; it states
  the definition without the paper's restriction to monochromatic
  samples, says equivalence with inference dimension would make every
  actively learnable class learnable in bounded memory, and says the
  techniques "are not robust to noise".
---

# NOTE-tmpmkc9r: Hopkins — an author's exposition of learning in constant memory by keeping a sample that infers what the whole sample infers

## Contribution

An exposition by the first author of Hopkins, Kane, Lovett and
Moshkovitz (COLT 2021, [LIT-4007](../literature.d/LIT-4007.md)), for a general reader. Read for
orientation only, as the lead asked; nothing on the record rests on it
that the paper does not also say.

## Key results

- **Thresholds.** The algorithm of Kane, Lovett, Moran and Zhang samples
  O(1) points a round, queries them and keeps them, so "it still stores
  O(log(n)) points overall"; keeping only "the two points closest to
  each side of the threshold" retains "all relevant information".
- **The definition, informally.** "We say (X,H) has a lossless
  compression scheme (LCS) W of size k with respect to a set of enriched
  queries Q if for all subsets S ⊂ X and all query responses Q(S), there
  exists a subset W = W(Q(S)) ⊆ S such that |W| ≤ k, and any point in X
  whose label is inferred by Q(S) is also inferred by Q(W)." Its
  footnote notes the weakening to separate positive and negative
  schemes.
- **The result**, for an n-point set: O_k(log n) queries and O_k(1)
  memory.
- **Open.** Whether lossless compression and inference dimension are
  equivalent: "A positive resolution would imply that every actively
  learnable class is also actively learnable in bounded memory!" And
  "the techniques we discuss in this post are not robust to noise".

## Assumptions

As the paper's: a labelling from the class, correct answers.

## Concepts

Lossless compression scheme; inference ("Q(S) infers some x ∈ X if all
consistent classifiers label x the same"); odd-one-out query.

## Bearing on the record

None of its own beyond the paper's ([NOTE-tmp3hao7](NOTE-tmp3hao7.md)). It states in plain
words that the method assumes noiseless answers, which is [QUESTION-611](../questions.d/QUESTION-611.md)'s
gap.

## Limitations

The informal definition uses "inferred by Q(S) is also inferred by
Q(W)", one direction of the paper's equality (the other is automatic,
since W ⊆ S). Figures not seen.
