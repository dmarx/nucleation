---
status: Active
title: 'A graph viewer, cut up and reglued'
short_label: "Graph viewer, reglued"
statement: >-
  Over two days in December 2026 the record's website gained a graph on each
  document's page: the whole graph application, put on a page of its own,
  was rejected; its exported viewer was cut into parts a page can leave out;
  and a key, first drawn as part of one feature, was made a component that
  lists whatever it is given, so that a viewer whose only legend sat in a
  panel this page leaves out came to explain its colours and shapes under
  the drawing
version: 1
standing: documented
kind: specimen
tags:
- design-rationale
- software-engineering
- complex-systems
date: '2026-12-29'
line:
- record-as-apparatus
- learning-and-inquiry
illustrates:
- CLAIM-tmpr6xm2
- CLAIM-tmpxqkw6
bears_on:
- QUESTION-tmpk6iho
- QUESTION-579
summary: >-
  Filed at the owner's request of 2026-12-29: "we should record observations
  and insights of our recent work as a case study in nucleation". The work
  was the owner's and the assistant's, across strata-g, mantle, luria and
  this record. It serves [CLAIM-tmpgsrzp](../claims.d/CLAIM-tmpgsrzp.md), which it grounds, and
  [CLAIM-tmpr6xm2](../claims.d/CLAIM-tmpr6xm2.md) and [CLAIM-tmpxqkw6](../claims.d/CLAIM-tmpxqkw6.md), which it illustrates. The account and
  the observations are the assistant's (Claude, in this session), who also
  did the work, so nobody independent has checked how the episodes are read.
---

# CASE-tmpz1wd2: A graph viewer, cut up and reglued

## The case

The aim was to bring strata-g, the owner's application for exploring graphs,
into the website mantle builds for this record. Five episodes, in order.

**1. The whole application did not fit.** It was first given a page of its own
(dmarx/mantle#106, 2026-12-28). The owner rejected that: "that's way too busy",
and the graph should be "an opinionated element that lives on any page rather
than a full stratigraph app with its own page". The application brought its own
search and its own panel of details, and the site already had both.

**2. The viewer was cut into parts.** strata-g already exported a small viewer.
It was changed so that a page can take the picture alone (dmarx/strata-g#834),
and then so that search, the details panel, the buttons and the layout can each
be left out (dmarx/strata-g#835). The same parts now make a bare drawing in an
article or a small application, and a document's page here has the first
(dmarx/mantle#107).

**3. The unit of a mark was made smaller.** strata-g could give a node one of
five shapes for a column. It read the whole cell, so a document tagged with
two topics had a shape for that pair, and two documents sharing one topic
looked no more alike than two sharing none. Giving a mark to each value lets a
document wear several (dmarx/strata-g#840). Sessions made before the change
look different after it.

**4. The key was made a component.** The viewer had a legend, for the colours
of links, inside its side panel. The picture alone leaves the panel out, and
the legend went with it. Marks can't be read without a key, so one was drawn
under the picture, as part of the code that assigns marks. The owner then
asked for a key to the kinds of document, which are the nodes' colours. The
key was separated from the marks. It became a list with a heading, where each
entry has a name, a way to draw its sign, and a test for which nodes it is
about. The marks and the colours are now two uses of it, and a site can
configure either (dmarx/mantle#112).

**5. Relations were declared once.** In the same days, labels and descriptions
that several schemes of this record repeated for one relation were moved to
one place in `luria.yaml` (dmarx/nucleation#1224). 22 declarations and 39
overrides went. The configuration was compared before and after: the same 153
fields, with the same targets and rules.

## What was glued back, and how it differs

| | The legend before | The key after |
|---|---|---|
| Where | in the side panel | under the drawing |
| What it explains | links' colours | nodes' colours and marks |
| When it is there | always, if the panel is | follows what the reader picks |
| What it does | nothing | picks out the nodes an entry is about |

It does a similar job, and neither could stand in for the other. The key would
not have come from moving the legend, since what it lists and what an entry
does both changed.

The fifth episode is the contrast. There the parts were put back so that
nothing a scheme declares about its fields changed but wording, and that was
the test of having done it right.

## What it can show

The first point is the owner's observation. The rest are the assistant's.

- **Regluing need not restore the original.** Episodes 2, 3 and 4 each ended in
  something that resembles what was cut and is not equivalent to it
  ([CLAIM-tmpgsrzp](../claims.d/CLAIM-tmpgsrzp.md)).
- **The cut found what the parts had in common.** While the key belonged to the
  marks, nothing showed that an entry needs only a name, a sign and a test.
  That was found by taking it out for a second use.
- **Each cut was made for a use, not in advance.** The parts of the viewer, the
  values of a cell and the key were each separated when something needed one of
  them without the rest. Nothing here tests cutting without a use in view.
- **A merge stopped where a part could not be separated.** After episode 5 the
  rule that a superseded entry must name its successor is still copied on 16
  schemes, because a relation in luria cannot carry a rule. The remedy proposed
  is to let it (dmarx/luria#529), which would separate the rule from
  the scheme. It has not been built ([CLAIM-tmpxqkw6](../claims.d/CLAIM-tmpxqkw6.md)).
- **Being self-contained can cost a copy.** The viewer is one file that imports
  nothing, so that it can be pasted into any page. For that reason it has its
  own copy of the code that assigns marks, and a test holds the two copies
  equal. This tells against a simple reading of [CLAIM-tmpr6xm2](../claims.d/CLAIM-tmpr6xm2.md).

## What it cannot show

- **That any cut was necessary.** Other routes were open: the key could have
  been written into mantle, or the panel kept and restyled. The case shows a
  route that worked ([QUESTION-tmpk6iho](../questions.d/QUESTION-tmpk6iho.md)).
- **What the parts are worth later.** The work is days old, and at filing
  dmarx/strata-g#840 and dmarx/mantle#112 are open pull requests.
- **Anything about rates or frequency.** The five episodes were chosen because
  they suit the point. Work in the same days that needed no cut is not counted.
- **That inquiry works this way.** This is software and configuration. Whether
  an argument's parts behave alike is a further step, which [CLAIM-tmpxqkw6](../claims.d/CLAIM-tmpxqkw6.md)
  takes and this case does not support.
