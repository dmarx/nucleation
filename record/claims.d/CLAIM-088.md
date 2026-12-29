---
number: 88
status: Active
formerly:
- CLAIM-tmpp8j04
title: 'Only the sheaf-structured application is new'
short_label: "Only sheaf use is new"
statement: >-
  Task-sensitive information preservation is established in semantic and
  goal-oriented communication; what is new is applying it to
  sheaf-structured pragmatic observations under sequential,
  context-dependent reconstruction
version: 2
history:
- version: 2
  date: '2026-11-11'
  note: >-
    The summary said none of the three works A86 named is in the record;
    all three were read on 2026-10-09, as "The prior art, read" says.
    The summary now says so. No other change.
role: granted
warrant: interpretive
tags:
- information-theory
- philosophy-of-language
date: '2026-10-08'
line: pragmatic-transport
grounds:
- THEORY-161
summary: >-
  A86 §9's priority concession, recovered: "We should build on that
  rather than present task-sensitive information preservation as an
  entirely new invention." Dropped at C6 with the works it named (a
  survey, Chai et al., Zhao et al. 2025), apparently by inadvertence.
  All three are now read ([LIT-823](../literature.d/LIT-823.md), [LIT-812](../literature.d/LIT-812.md), [LIT-793](../literature.d/LIT-793.md)).
---

# CLAIM-088: Only the sheaf-structured application is new

## The claim

A86 §9: "There is already an active literature on semantic and goal-oriented
communication, including semantic rate–distortion and receiver side
information. We should build on that rather than present task-sensitive
information preservation as an entirely new invention." It named a survey, Chai
et al. (rate–distortion–perception with encoder and decoder side information)
and Zhao et al. (2025), *Semantic Rate-Distortion Theory with Applications*,
which "explicitly studies ambiguity, polysemy, and distortion of conditional
semantic probability distributions. That comes close to our interest in
preserving distributions over interpretations rather than one purported
intrinsic meaning." The narrowed contribution: "**Apply information-theoretic
preservation criteria to sheaf-structured pragmatic observations, and study how
those structures change under sequential, context-dependent reconstruction.**"

## Where it went

C6 has none of these works and no concession. The manuscript's §1 disclaims
novelty for each ingredient ([CLAIM-023](CLAIM-023.md)), but its §5 presents task-relative
rate–distortion and side information with Shannon, Blackwell, Torgersen and
Wyner–Ziv only. Granted, because A86's own warning applies to the manuscript as
it stands. The cited works were found by web search (A86's cite tags); neither
the transcript nor the record establishes their details.

## The prior art, read

The three works the exchange conceded are now read:

- the survey ([LIT-823](../literature.d/LIT-823.md));
- Chai et al. ([LIT-812](../literature.d/LIT-812.md));
- Zhao et al. ([LIT-793](../literature.d/LIT-793.md)).

Zhao et al. formalise preserving the posterior p(S|x), the distribution over
interpretations that the manuscript wanted. Under KL divergence their
semantic distortion is the information bottleneck; under total variation it
bounds the lost value of every bounded-loss decision ([THEORY-161](../theory.d/THEORY-161.md); both
are the reader's derivations). The concession stands, and more strongly than
the exchange knew. What the manuscript can still claim is the context-indexed,
sheaf-structured observation, not task-relative preservation.

## Sheaf-structured meaning predates the manuscript

By 2014, sheaf-structured meaning for discourse already existed: Abramsky
and Sadrzadeh ([LIT-841](../literature.d/LIT-841.md)). Only the pragmatic and transport use of it
remains for the manuscript to claim, which supports this claim's narrowing.

## Note of 2026-12-05: the exchange "Universal Memory Schema Argument", A8 §5 and A9 §13

A9 §13 cites this claim as a limit on the exchange's own synthesis: "The
record explicitly recognizes that task-sensitive information
preservation is established prior art. This is useful because it
identifies another place where our current synthesis should avoid
claiming novelty." A8 §5 adds a further prior-art family that this
claim's narrowing should count: task-based quantization (Shlezinger,
Eldar and Rodrigues), which separates optimizing reconstruction,
min_Q E[d(X, X̂)], from optimizing the activity the representation
serves, min_(Q,g) E[ℓ(Y, g(Q(X)))]. A calls it "remarkably close to our
distinction between compression-optimal tokenization and operationally
optimal tokenization". A also gives the caveat that keeps the families
apart: "quantization is generally lossy, whereas ordinary text
tokenization is lossless. For the latter, bounded computation is
necessary to distinguish informationally equivalent encodings." The
record has not read the quantization work. The note supports this
claim's narrowing and changes nothing in it. The wording is A's (ChatGPT, at A8 and A9 of the exchange "Universal Memory Schema Argument"), reported by the assistant (Claude, in this session); adopting it is the owner's call. No status change.
