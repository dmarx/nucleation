---
number: 1342
status: Active
formerly:
- CLAIM-tmpyxemn
title: 'Check each parameter''s reading in toy models'
statement: >-
  In the toy models filed from assistants' exchanges, the verbal conclusion
  drawn from a model often reads a parameter as the concept it was
  introduced to stand for, so checking a model's numbers is not enough: each
  parameter's reading has to be checked before a conclusion is read off it
version: 2
history:
- version: 2
  date: '2026-12-07'
  note: >-
    Active in the promotion review of 2026-12-07 (ADR-tmp0ao99; the
    curation entry of 2026-12-07 08:56), at the owner's word: "promote the
    652". A manuscript's argument works it in, so its wording is adopted,
    and the review found nothing on the record against holding it.
role: thesis
warrant: interpretive
defeated_if: >-
  A review of the exchange filings' gap fills on models showing that
  corrections of this kind are rare against corrections of arithmetic or
  of stability analysis, so that three instances from one exchange
  overstate the pattern; or a showing that the three instances below are
  errors of another kind (a wrong computation, not a wrong reading).
tags:
- philosophy-of-science
- epistemology
date: '2026-11-24'
line:
- records-of-inquiry
works:
- governance-of-becoming
rests_on:
- CLAIM-1324
- CLAIM-1281
- CLAIM-1284
summary: >-
  The assistant's, offered at the end of the filing of the exchange
  'Memes, Contracts, and Systemic Normativity' and filed at the owner's
  "file all three of your ideas" (2026-11-24). Three of the filing's gap
  fills corrected the reading of a toy model, not its numbers: a
  threshold ascribed to confirmation bias came from a decay term; a unit
  slope ascribed to a sign character is not entailed by it; and the
  assistant's own reading of a norm model's baseline as the norm's
  justification, which the owner's counterexample caught. The read-and-file
  skill's step 9a now carries the check. The wording is the assistant's
  (Claude, in this session); adopting it is the owner's call.
---
<!-- inactive-ok-file: CLAIM-1284 CLAIM-1245 — Proposed; the three instances and the owner's objection that found the third -->

# CLAIM-1342: Check each parameter's reading in toy models

## The instances

All three are from the exchange 'Memes, Contracts, and Systemic
Normativity', and in each the numbers were right:

1. **The confirmation threshold** ([CLAIM-1324](CLAIM-1324.md)). A11 presents a
   symmetry that "becomes unstable when κ exceeds 2/3" as a property of
   confirmation-biased sampling. The threshold comes from the
   illustration's decay factor. The sampling bias alone has none.
2. **The sign character** ([CLAIM-1281](CLAIM-1281.md)). A9 reads "I am whatever you say
   I am" as a response with |dr/ds| = 1 under reversal. Oddness under
   reversal, the character the model gives, does not fix the slope:
   r = 0.05s and r = s³ are odd too.
3. **The norm's justification** ([CLAIM-1284](CLAIM-1284.md), note of 2026-11-24). The
   assistant read the model's baseline b as the norm's justification, and
   so reported that a norm in the model could not outlast its
   justification's disappearance. The owner's case ([CLAIM-1245](CLAIM-1245.md)) made
   the assistant recompute: with b read as the tendency to comply, which
   is what it is, the model lets a norm outlast the loss of most of it.

## What follows

Checking a model means checking two things: that its numbers are right,
and that each parameter means what the verbal conclusion takes it to mean.
The second check failed in all three cases above, and the first did not
catch it. Instance 3 is the checker's own error, so the claim is not only
about ChatGPT. The read-and-file skill's step 9a now asks for both checks.
