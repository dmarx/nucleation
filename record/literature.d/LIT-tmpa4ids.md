---
status: Active
status_note: 'Read in full 2026-12-13 ([NOTE-tmp4rk7n](../notes.d/NOTE-tmp4rk7n.md)): chapters 1-30, from the author''s site and, for seven chapters whose pages served a bot check, the author''s own Markdown sources at github.com/munificent/craftinginterpreters. Appendix II and the figures were not read.'
title: 'Crafting Interpreters'
version: 2
history:
- version: 1
  date: '2026-12-13'
  note: >-
    Filed, not yet read. Not held: a grep of record/ and of every open
    branch for the title and the author found nothing. No DOI; Crossref
    and OpenAlex hold no record of the book. Open Library gives the print
    edition: Genever Benning, 2021-07-27, ISBN 978-0-9905829-3-9.
    `published:` is that date, the earliest exact date a source gives;
    the free web edition was serialized from 2015 and finished before
    the print edition, on no exact date checked.
- version: 2
  date: '2026-12-13'
  note: >-
    Read in full the same day by three delegated readers, one per part
    (NOTE-tmp4rk7n); status Deferred to Active. The site pages for
    Scanning, Statements and State, Classes, Chunks of Bytecode,
    Compiling Expressions, Local Variables and Scanning on Demand served
    a "One moment, please..." bot check and were not retried; those
    chapters were read from the author's Markdown sources in his own
    repository, a separate copy (ADR-074's author's own upload), not
    another address of the challenged site.
tags:
- software-engineering
date: '2026-12-13'
published: '2021-07-27'
url: 'https://craftinginterpreters.com/contents.html'
first_author: 'Nystrom'
keywords:
- 'interpreter'
- 'compiler'
- 'bytecode virtual machine'
- 'tree-walk interpreter'
- 'Lox'
implementations: []
summary: >-
  Robert Nystrom's book, free online and in print (2021): one small dynamically
  typed language, Lox, implemented twice, as a tree-walking interpreter in
  Java and as a single-pass compiler to bytecode with a stack virtual
  machine in C, with closures, classes and a mark-sweep garbage collector.
  Its running lesson is which work a pipeline settles ahead of time, what
  each stage keeps and discards, and what guards make a shortcut safe. The
  record reads it as the literal case behind its metaphor of compiling
  ([QUESTION-572](../questions.d/QUESTION-572.md)) and behind its borrowing of garbage collection for
  forgetting ([CLAIM-1412](../claims.d/CLAIM-1412.md)).
---
<!-- inactive-ok-file: CLAIM-1389 CLAIM-1412 CLAIM-1740 CLAIM-1832 THEORY-tmpnar6x — Proposed; the reading of Crafting Interpreters filed with this entry, and the entries it bears on, cited with their standing -->

# LIT-tmpa4ids: Crafting Interpreters

Nystrom, R. (2021). *Crafting Interpreters*. Genever Benning. Online at
craftinginterpreters.com.

Read in full: [NOTE-tmp4rk7n](../notes.d/NOTE-tmp4rk7n.md). The record's account of it: [THEORY-tmpnar6x](../theory.d/THEORY-tmpnar6x.md).

## Standing in the record

Filed at the owner's request, 2026-12-13. A craft text, deliberately
"lighter on theory than others", far from most of the record's argument.
It is the literal original of two of the record's borrowings: "compiled"
procedures and dispositions ([QUESTION-572](../questions.d/QUESTION-572.md), [CLAIM-1832](../claims.d/CLAIM-1832.md), [CLAIM-1740](../claims.d/CLAIM-1740.md), [DP-3](../../docs/design-principles.md#dp-3))
and garbage collection as a model of forgetting ([CLAIM-1412](../claims.d/CLAIM-1412.md),
[CLAIM-1389](../claims.d/CLAIM-1389.md)). It also gives a working instance of stored work ([CLAIM-761](../claims.d/CLAIM-761.md)).
