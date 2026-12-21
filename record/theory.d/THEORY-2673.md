---
number: 2673
status: Proposed
formerly:
- THEORY-tmpn2aqp
promote_when: >-
  The advantage of a capped memory that overwrites its least recently
  accessed entries over an unbounded one, for structured state
  representations and not for unstructured ones or random overwriting, is
  found again in another task or in a non-stationary version of these
  mazes. Whether biological forgetting serves this end is not asked.
title: 'A capped episodic memory that forgets its least recently used entries can outperform an unbounded one, when its states are stored with structure'
statement: >-
  Yalnizyan-Carson and Richards find that an episodic-control agent
  foraging in gridworld mazes, its memory capped and overwriting the least
  recently accessed entry, does slightly better than with unbounded memory
  when states are stored with structured representations, and worse when
  they are not or when entries are overwritten at random, because
  recency-based forgetting keeps bottleneck and near-goal states, drops
  rarely visited ones, and leaves policies more coherent across
  neighbouring states
version: 1
warrant: empirical
defeated_if: >-
  A replication in which capped, recency-based forgetting gives no
  advantage over unbounded memory for structured representations, or an
  equal advantage under random overwriting, so that neither the
  representation nor the rule matters.
tags:
- neuroscience
- cognition
date: '2026-12-13'
source:
- LIT-4180
bears_on:
- QUESTION-552
summary: >-
  Yalnizyan-Carson and Richards (Frontiers in Computational Neuroscience
  2022, [NOTE-2576](../notes.d/NOTE-2576.md)), read as a stand-in for Richards and Frankland 2017
  ([LIT-4185](../literature.d/LIT-4185.md)): forgetting helps a memory-driven agent when what is kept
  can stand in for what is forgotten and the rule forgets what is rarely
  used. Read for [LEAD-501](../leads.d/LEAD-501.md).
---

# THEORY-2673: A capped episodic memory that forgets its least recently used entries can outperform an unbounded one, when its states are stored with structure

## The account

With structured representations, "restricting the size of the memory bank
to 60–70% of its full capacity conferred the greatest advantage in most
environments", while with unstructured ones "Any restrictions in memory
capacity impaired performance" (Results 3.1). The advantage "was eliminated
when random items were deleted from memory" (Results 3.5). Forgetting the
least recently accessed entry kept "bottleneck states and states near the
reward location" and dropped peripheral ones, so that "forgetting reduces
the influence of outdated information and states which are not frequently
visited on the policies" (Abstract).

## Evidence

Simulations in four 20x20 gridworlds with four state representations and
several capacity caps ([NOTE-2576](../notes.d/NOTE-2576.md)). The gains are modest; the task is
stationary.

## What it bears on

[QUESTION-552](../questions.d/QUESTION-552.md), its first item, by analogy: a recency rule worked where the
demand on the store came from a task it did not shape, and where the kept
entries could answer for the forgotten ones.

## Parallels

- [CLAIM-1440](../claims.d/CLAIM-1440.md): An agent with unbounded episodic memory did worse than one whose memory was capped and forgot its least recently accessed entries, when states were stored with structure; the authors put it down to "the influence of outdated information and states which are not frequently visited".
