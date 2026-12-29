---
number: 2670
status: Proposed
formerly:
- THEORY-tmpex58u
promote_when: >-
  A second account of ephemerons (a language specification, a collector's
  documentation, or a later paper) confirming that an ephemeron's value is
  traced only once its key has been reached by a route not through
  ephemerons, that this is computed by repeated tracing to a fixed point,
  and that it frees an association whose value refers back to its key where
  a weak pair does not; or that finds any of these wrong.
title: 'An ephemeron keeps its value only while its key is reachable by another route, which frees associations no query can reach where weak pairs cannot'
short_label: "Ephemeron reachability"
statement: >-
  Hayes, describing George Bosworth's design, defines an ephemeron as a
  key-value association whose value a collector traces only after the key
  has been reached by some route not through ephemerons; a three-phase
  trace, iterated until no queued ephemeron's key is newly reached, reports
  to the application every association whose key no series of lookups
  starting outside the tables can reach, which two-phase tracing through
  weak pairs fails to do when a value refers, directly or not, to its key;
  the criterion assumes that the tables cannot be asked for their keys
version: 1
warrant: interpretive
defeated_if: >-
  An object graph without enumerable tables on which the three-phase trace
  reports an association whose key a lookup from outside the tables could
  still reach, or fails to report one whose key none could.
tags:
- software-engineering
date: '2026-12-13'
source:
- LIT-4174
bears_on:
- QUESTION-552
summary: >-
  Hayes (OOPSLA '97), read in [NOTE-2575](../notes.d/NOTE-2575.md); the design is George
  Bosworth's, as the paper states. Interpretive: a definition with an
  algorithm and an informal argument that it meets it, neither proved nor
  measured. Read for [LEAD-501](../leads.d/LEAD-501.md): it is the source of the
  ephemeron [CLAIM-1389](../claims.d/CLAIM-1389.md) cites ([ARG-336](../arguments.d/ARG-336.md)), and its non-enumerability
  condition is what a record lacks.
---
<!-- pattern-ok-file: retired-citations ARG-336 — Proposed; readings and arguments of the forgetting lead, cited with their standing -->
<!-- pattern-ok-file: retired-citations CLAIM-1389 — Proposed; the claim the reading bears on -->

# THEORY-2670: An ephemeron keeps its value only while its key is reachable by another route, which frees associations no query can reach where weak pairs cannot

## Source

Hayes (1997), [LIT-4174](../literature.d/LIT-4174.md), read in [NOTE-2575](../notes.d/NOTE-2575.md). "George Bosworth
invented ephemerons and designed the algorithms presented in this paper"
(p. 176).

## The account

The target: "We would like a key/value pair to be collected when no series
of "get value" operations starting with an object reachable without the
tables could reach the key" (p. 179). Weak pairs miss it, since "the
presence of an object in a value slot makes the object uncollectable" when
the value leads back to the key, and "the problem is inherent in two-phase
tracing" (p. 179). The ephemeron trace: "The first phase traces up to
ephemerons, but traces none of their fields. The second phase repeatedly
traces ephemerons that can be classed as not maintaining unreachable
properties. ... The third phase traces all remaining reachable objects (or
tombstones the pointers to them)" (p. 180). "The proxy in the key field
guards the executor in the value field" (p. 180). Cost: "O(nd) where n is
the number of ephemerons and d is the length of the longest chain of
ephemerons" (p. 180).

## What was actually shown

A definition, an algorithm (with pseudo-code, p. 183) and an argument that
the algorithm meets it on the paper's examples. No proof and no
measurement; the design shipped in Digitalk and ParcPlace-Digitalk
products.

## What this does not say

It does not hold where a table can be asked for its keys: "we assume that
there is no way to ask the table for the keys. So, for example, there is
no "which keys have this value" operator" (p. 179). It does not settle the
order in which mutually referring finalizable objects are finalized (p.
178).
