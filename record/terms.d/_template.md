---
# Don't copy this file by hand — run `luria new term`. A TERM characterizes
# one concept the argument is stated in. It has no credence; it has a
# definition, and when the definition changes, a new TERM supersedes the old
# one so the claims stated in it can be found (ADR-032). What holds it apart
# from a neighbouring term is a DISTINCTION binding the two, not prose on
# either (the decision adding the DISTINCTION scheme).

# The standing of the DEFINITION, not a credence (ADR-046):
#   Proposed   a candidate, recorded and not adopted; the body says what it
#              would replace or add, and what would settle it
#   Active     adopted: the argument may be stated in it
#   Deferred   a candidate whose adoption is put off
#   Superseded adopted, then replaced; its `superseded_by` names the successor
#   Rejected   a candidate declined, or retired with nothing in its place
status: Active

# Relations to other terms, each optional (ADR-046). `rivals` and
# `complements` are symmetric: `luria link --fix` writes the other side.
# rivals:       # cannot both be adopted for one use; neither has won yet.
# - TERM-NNN    # A Proposed candidate rivals the Active term it would replace.
# complements:  # in force side by side, for a different sense or dimension
# - TERM-NNN
# refines:      # a special case of this broader term; both stay in force
# - TERM-NNN
# superseded_by: # the term adopted in place of this one, which goes Superseded;
# - TERM-NNN     # the successor's `supersedes` is derived from it, never written

# The term itself.
title: the term

# REQUIRED. What the graph on a document's page calls this one, 24 characters
# at most: the only text under its dot, so it must say the subject on its own
# and tell it from the documents linked to it. BRIEF-032 says how to write one.
short_label: ''

version: 1
tags:
- agency
date: '2026-01-01'
# line: will-organization

summary: >-
  The definition in one sentence.
---

# TERM-NNN: the term

## Definition

The definition: what the concept is and what job it does.

## Distinctions

The neighbouring terms it must not be confused with, each by the
DISTINCTION that binds the two. File the distinction with `luria new
distinction`; this term's `distinguished_by` is derived from it.
