---
number: 470
status: Open
formerly:
- LEAD-tmp004tq
title: 'Read Kleinberg and Mullainathan on language generation in the limit, with its bounded-memory successors (Kleinberg et al., Flammarion et al.) and the incremental-learning work they cite (Lange and Zeugmann, Jain et al.), for what a learner must retain to keep generating'
short_label: "Read generation in limit"
stage: specified
delegation: agent
method:
- reading
urgency: low
priority: 45
tags:
- learning-theory
- linguistics
date: '2026-12-09'
line:
- records-of-inquiry
- learning-and-inquiry
advances:
- QUESTION-105
- QUESTION-611
summary: >-
  The language-generation branch A4 of the exchange "Paper Neighborhood
  Overview" (ChatGPT, 2026-12-09) calls "the most important finding of its
  expansion": Kleinberg and Mullainathan (2024, [LIT-3925](../literature.d/LIT-3925.md)), Kleinberg,
  Mehrotra, Saberi and Velegkas on bounded memory (2026, [LIT-3906](../literature.d/LIT-3906.md)),
  Flammarion et al. on space-efficient generation (2026, [LIT-3923](../literature.d/LIT-3923.md)), and
  the incremental-learning work the bounded-memory paper cites, Lange and
  Zeugmann (1996, [LIT-3874](../literature.d/LIT-3874.md)) and Jain, Lange, Moelius and Zilles (2010,
  [LIT-3986](../literature.d/LIT-3986.md)). All are registered Deferred and unread. The record holds no
  entry on learning in the limit, so the reading would open a frame rather
  than test a filed claim; ranked last for that reason. The plan is the
  assistant's (Claude, in this session).
---

# LEAD-470: Read Kleinberg and Mullainathan on language generation in the limit, with its bounded-memory successors (Kleinberg et al., Flammarion et al.) and the incremental-learning work they cite (Lange and Zeugmann, Jain et al.), for what a learner must retain to keep generating

## The plan

For each work, state what the learner must retain (all examples, a
bounded number, a sliding window, an adaptively chosen set), for which
task (identification, generation, coverage) and which family of
languages or concepts. Read in this order.

1. Kleinberg and Mullainathan (NeurIPS 2024), [LIT-3925](../literature.d/LIT-3925.md). Copy: NeurIPS
   proceedings and arXiv 2404.06757. The model, and how generation
   differs from identification.
2. Kleinberg, Mehrotra, Saberi and Velegkas (2026), [LIT-3906](../literature.d/LIT-3906.md). Copy: arXiv
   2605.30324. A4: memoryless generation for countable families of
   infinite languages under an enumeration restriction, and a separation
   in which "adaptively chosen memories beat a sliding window for
   coverage". Check both.
3. Flammarion, Pabbaraju, Papazov, Stouras and Svensson (COLT 2026),
   [LIT-3923](../literature.d/LIT-3923.md). Copy: PMLR v336 and arXiv 2606.25777, CC BY. The space
   bounds, and whether they agree with [LIT-3906](../literature.d/LIT-3906.md)'s.
4. Lange and Zeugmann (JCSS 1996), [LIT-3874](../literature.d/LIT-3874.md). Copy: OpenAlex lists the
   publisher's DOI (10.1006/jcss.1996.0051) only; read it if that copy is
   open. Incremental learning with restricted memory of past inputs.
5. Jain, Lange, Moelius and Zilles (TCS 2010), [LIT-3986](../literature.d/LIT-3986.md). Copy: OpenAlex
   lists the publisher's DOI (10.1016/j.tcs.2010.04.010) only; read it if
   that copy is open. Memory whose items are forgotten unless they recur.

File a NOTE and a THEORY for each work read.

## Outcomes

- [QUESTION-105](../questions.d/QUESTION-105.md): a separation between what generation and what
  identification must retain is a case of the least retained state
  depending on what it must support later, which the question indexes to
  a stated family of future revisions; the dated note says so, with the
  bounds. An adaptively chosen memory that beats a window of the same size
  shows that which items are kept matters beyond how many, a case for the
  question's second part, whether the optimal retained state looks like
  provenance, dependencies and defeated alternatives or like something
  else.
- [QUESTION-611](../questions.d/QUESTION-611.md): generation in the limit never withdraws a conclusion
  either, unless a contaminated stream is admitted. If the bounded-memory
  results hold only without retraction, the dated note on [QUESTION-611](../questions.d/QUESTION-611.md)
  says this branch shares the gap of Hopkins et al.; a result that keeps
  generating correctly after examples are withdrawn would narrow the
  question.
- Lange and Zeugmann and Jain et al. are older models of restricted
  memory; say whether either states a least-memory result the record's
  [CLAIM-1427](../claims.d/CLAIM-1427.md) recovers as a special case.
