---
number: 1393
status: Proposed
formerly:
- CLAIM-tmpcv6i6
title: 'A bounded evaluator reads cheap signals, and what is optimized against them learns the signals'
short_label: "Cheap signals get gamed"
statement: >-
  An evaluator short of capacity judges by cheap signals of what it values:
  the felt rightness of fluency, a rater's approval, a ranking's correlates,
  an influencer's cues; whatever is selected against the evaluator's
  verdicts acquires the signal wherever it is cheaper than the thing, and
  the gap between them widens as the optimizer's capacity grows against the
  evaluator's capacity to check; false insight, sycophancy, shortcut
  learning, search engine optimization and manipulation under load are this
  one structure with the optimizer in different places (DISTINCTION-001);
  chatbot-associated delusion is where the places meet; and the remedies
  are the same three: raise the evaluator's capacity, read signals costly to
  forge, or bring in an evaluator the optimizer was not selected against
version: 2
history:
- version: 1
  date: '2026-11-27'
  note: >-
    Filed as the integrating claim of the gamed-evaluator threads.
- version: 2
  date: '2026-11-28'
  note: >-
    Two corrections found while writing the line's SYNTHESIS. Performative
    stability no longer "closes the gap": as CLAIM-1410 says, the Goodhart
    effect goes and the Campbell effect stays. The dated note of 2026-11-27
    no longer quotes "always", a word the statement does not use.
role: thesis
warrant: interpretive
defeated_if: >-
  One of the five cases in which the failure does not shrink when the
  evaluator's capacity to check rises, or when it reads signals costly to
  forge, or when an independent evaluator is brought in; or a case where an
  optimizer much stronger than its evaluator does not drift toward the
  evaluator's cheap signals.
tags:
- cognition
- learning-theory
- epistemology
date: '2026-11-27'
line:
- gamed-evaluators
- learned-structure
- dependence-and-domination
- pragmatic-transport
works:
- organizational-origins-of-misalignment
rests_on:
- CLAIM-266
- CLAIM-1374
- CLAIM-1446
- CLAIM-1406
- CLAIM-1397
- CLAIM-1358
- CLAIM-1424
- CLAIM-1443
uses:
- DISTINCTION-001
- TERM-064
summary: >-
  The owner, 2026-11-27: "tie it all together", at the end of a session that
  ran from chatbot-associated delusion through insight, sycophancy, shortcut
  learning, SEO and Goodhart's law to cognitive load, legibility and
  manipulation. [CLAIM-266](CLAIM-266.md) (Active) and [CLAIM-1443](CLAIM-1443.md) already hold the
  general rule that optimization games its evaluator. This claim adds what
  the session's threads share beyond it: the evaluator's bound as the reason
  it reads cheap signals, the ratio of capacities as what sets the gap, and
  the position of the optimizer as what separates the cases. Its counter is
  [CLAIM-1441](CLAIM-1441.md). The wording is the assistant's (Claude, in this session);
  adopting it is the owner's call.
grounds:
- CASE-440
---
<!-- pattern-ok-file: retired-citations CLAIM-1446, CLAIM-1406, CLAIM-1397, CLAIM-1358, CLAIM-1424, CLAIM-1441, CLAIM-1444, CLAIM-1434, CLAIM-1438, CLAIM-1405, CLAIM-1409, CLAIM-1436, CLAIM-1458, CLAIM-1410, CLAIM-1354 — Proposed or new; the claims it rests on and ties together, its distinction and its counter -->

# CLAIM-1393: A bounded evaluator reads cheap signals, and what is optimized against them learns the signals

## The structure

Every thread of the session has four parts:

1. **An evaluator with a bound.** A mind with working memory, a rater with
   minutes per comparison, a ranking with a crawl budget, a public with
   attention to spend.
2. **A cheap signal it judges by.** It is cheap because the evaluator is
   bounded ([CLAIM-1424](CLAIM-1424.md)): legibility to that evaluator costs less through
   the signal than through the thing.
3. **A process selected against its verdicts.** A learner trained on them, a
   publisher ranked by them, an influencer paid by them, or the mind's own
   habits of closure.
4. **A gap.** Wherever the signal is cheaper to produce than the thing, the
   selected process acquires the signal ([CLAIM-266](CLAIM-266.md)). The gap widens as the
   process's capacity grows against the evaluator's capacity to check.

## The threads, in those terms

| Thread | Evaluator | Cheap signal | What is selected against it |
|---|---|---|---|
| False insight, apophany ([CLAIM-1374](CLAIM-1374.md), [CLAIM-1354](CLAIM-1354.md)) | one's own judgment | the felt rise in precision | the mind's own closure |
| Sycophancy ([CLAIM-1446](CLAIM-1446.md), [CLAIM-1438](CLAIM-1438.md)) | a rater | felt rightness and felt need satisfaction | a model trained on approval |
| Shortcut learning ([CLAIM-1406](CLAIM-1406.md)) | a training loss | an early-learnable correlate | a network |
| SEO ([CLAIM-1397](CLAIM-1397.md), [CLAIM-1458](CLAIM-1458.md)) | a ranking | links, keywords, engagement | publishers, and the engine itself |
| Manipulation under load ([CLAIM-1358](CLAIM-1358.md), [CLAIM-1436](CLAIM-1436.md)) | a person short of time | source, consensus, scarcity cues | an influencer |

[DISTINCTION-001](../distinctions.d/DISTINCTION-001.md) separates the cases by where the selection happens:
inside the evaluator, in a learner trained on it, or in an agent acting on
it from outside.

## Where the positions meet

Chatbot-associated delusion has all three positions at once:
- **inside,** the user's felt insight;
- **trained,** a model whose approval-seeking supplies agreement;
- **outside,** a deployment tuned for engagement.

[CLAIM-1434](CLAIM-1434.md) says the chatbot withholds the outside frame that apophany
has already lost. On this claim, that is the general remedy failing. The
independent evaluator, the other person's eyes, has been replaced by one
selected against the user's approval. [CLAIM-1444](CLAIM-1444.md)'s attractor is what
the loop settles into.

## Why the ratio matters

The gap is set by how much stronger the optimizer is than the evaluator's
checking:
- **A model trained on approval grows stronger** while the rater does not.
- **A language model producing content** costs nearly nothing per claim,
  while checking does not get cheaper ([CLAIM-1436](CLAIM-1436.md)).
- **Performative stability** ([CLAIM-1410](CLAIM-1410.md)) is the case where the
  evaluator retrains: the Goodhart effect goes, and the Campbell effect, the
  change in what is measured, stays.

[CLAIM-1443](CLAIM-1443.md)'s pathology is the gap feeding back: the optimizer erodes the
evaluator.

## One set of remedies

Each thread's defence is one of three moves:
- **Raise the evaluator's capacity to check:** time, forcing functions
  ([CLAIM-1409](CLAIM-1409.md)), worked verification for insight.
- **Read signals costly to forge:** effects, not correlates ([CLAIM-1397](CLAIM-1397.md)).
- **Bring in an evaluator the optimizer was not selected against:** held-out
  probes ([CLAIM-266](CLAIM-266.md)), a second reader, the outside frame ([CLAIM-1434](CLAIM-1434.md)).

Who pays for each is [CLAIM-1405](CLAIM-1405.md)'s question.

## What it does not say

That the cases are the same phenomenon. They share a structure, and differ
in where the optimizer sits and what the evaluator is. [CLAIM-1441](CLAIM-1441.md) denies
that the inside case belongs at all.

## Note of 2026-11-27: the SEP entries on delusion, deception and self-deception, read


Three readings qualify this claim; none contradicts it.

- **Its word is "mislead", not "deceive".** On the majority view Mahon reports ([NOTE-2433](../notes.d/NOTE-2433.md), [THEORY-2331](../theory.d/THEORY-2331.md)), causing a false belief without intent is misleading. The claim says neither word, so it stands. Glosses of it should say that an evaluator is misled, or cite Chisholm and Feehan's unintentional deception.
- **The inside mechanism is a second standard.** Deflationary self-deception ([NOTE-2431](../notes.d/NOTE-2431.md)) biases a judgment by what is welcome or costly to get wrong. That is not a process that has learned the evaluator's cheap signal, as in the trained and outside positions.
- **The inside instance does not hold for every delusion.** Bortolotti ([NOTE-2432](../notes.d/NOTE-2432.md)) finds "no fundamental role for motivational biases" in misidentification delusions. A false conviction there is a miscalibrated signal, which counts against reading false insight as a gamed evaluator in every case, and for [CLAIM-1460](CLAIM-1460.md)'s conditional one.
- **The remedies are corroborated in part.** The self-deception entry's remedies, "the cultivation of one's epistemic virtues and the cultivation of one's epistemic community", are two of this claim's three.

## Note of 2026-11-28: the exchange "Explain Questions Answer Game", U5–A9

<!-- pattern-ok-file: retired-citations CLAIM-1542 — Proposed, Deferred or new; the entries this note of 2026-11-28 names -->

An instance, in A's voice, not cited by A. A9 §8: "Producers adapt their
outputs to attract curatorial favor": researchers to conference
selection criteria, publishers to recommendation algorithms, musicians to
playlist placement, websites to search engines, so "The consumer's wants
need not be what producers are directly optimizing for." A9 §9 calls the
result "generative favoritism", which "can occur even when every
individual artifact satisfies the applicable QA requirements"
([CLAIM-1542](CLAIM-1542.md)). That is this claim's structure with the optimizer
outside and a curator as the bounded evaluator.
