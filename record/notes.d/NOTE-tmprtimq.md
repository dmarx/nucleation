---
status: Read
paper: LIT-3101
title: 'Causality and signalling of garden-path sentences'
version: 1
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Read in full for LEAD-182 on 2026-12-08, from the Europe PMC
    full-text interface (PMC10822712, fullTextXML; open access, CC BY),
    the route ADR-101 admits: every section, the appendices and the
    footnotes. The XML gives section headings, not page numbers, so the
    quotes below cite sections. They were checked against that text by
    the filer. Some tables (5, 6, 8, 9, 11) came through as captions
    without their numbers; the figures quoted are from the prose and from
    the tables that did come through (3, 4, 7).
date: '2026-12-08'
summary: >-
  Presheaf models of incremental parsing: each successive pair of a
  garden-path sentence's prefixes is a two-context model, with
  probabilities over dependency parses from BERT completions parsed by
  spaCy. Its signalling fraction rises at the disambiguating word,
  correlates with published human reading times, and separates hard from
  easy garden paths where surprisal does not. The models are acyclic and
  cannot be contextual, by the authors' own account, and no human
  judgement is elicited.
---
<!-- inactive-ok-file: CLAIM-009 CLAIM-037 — Proposed; claims this reading bears on -->

# NOTE-tmprtimq: Causality and signalling of garden-path sentences

## Contribution

It uses the sheaf-theoretic signalling fraction, a measure of how far an
empirical model is from a no-signalling one, as a measure of parsing
difficulty, and shows that it predicts the garden-path effect in two
psycholinguistic data sets better than, or as well as, surprisal.

## Key insight

Treat each word read as a new measurement context: the model's
distribution over parses of a prefix, before and after one more word.
When the two disagree on the parse of the shared prefix, the reader must
revise; the amount of disagreement (the signalling fraction) is the
revision cost.

## Assumptions

- Parallel ranking: readers keep and rank all parses of the prefix so far
  (§3).
- The probabilities are a language model's, not a reader's: BERT
  completions of each prefix (masked to the sentence's length), parsed by
  spaCy and restricted to the prefix (§3c). Three BERT and three spaCy
  variants are crossed.
- Each model has two contexts, a prefix m and its extension mw. "Since the
  linguistic contexts in each of our measurement scenarios are totally
  ordered, the geometric representations of the Mi's do not contain any
  cycle and therefore cannot, by design, be contextual." (§3b)
- Reading times are the published averages by sentence type and region
  (Sturt et al.; Grodner et al.), not trial-level data (§4, and the
  Conclusion's list of limitations).

## Key results

- **Proposition 3.1** (§3b, Appendix A): for these two-context models,
  SF = 1 − Σ_o min(e_mw|m(o), e_m(o)), one minus the overlap of the two
  distributions over the prefix's parses.
- **Example** (§3b): in "The employees understood the contract would
  change", SF is 0.05 at "the" and 0.79 at "would".
- **Correlation** (§4a, Table 4): Pearson's ρ between SF and reading
  times is positive for every model pair; for the Sturt et al. data with
  bert-base and the small spaCy model, 0.80 (p = 0.0002). Pooled
  regressions: RT_Sturt(region) = 295 Σ SF + 664 ms; RT_Grodner(w) =
  77 SF + 381 ms.
- **Hard against easy** (§4d, abstract): SF's predicted garden-path effect
  is larger for NP/Z than NP/S sentences "with a p-value <10−5", which
  surprisal-based models could not show.
- **Size** (§4e): on Sturt et al.'s NP/S sentences, SF predicts "a slowdown
  of about 63 ms, whereas surprisal only predicts a slowdown of 24 ms at
  best (the human effect is 87 ms)". Both underestimate, NP/Z most (the
  human effect there is 400 ms, Table 7).
- **Signalling in language** (Introduction): no-signalling "is much harder
  to impose on linguistic scenarios. In the absence of no-signalling,
  sheaf theory cannot straightforwardly be used."

## Claims

| id | claim | strength | support |
|---|---|---|---|
| C1 | SF from language-model parses correlates with human reading times on garden-path sentences | moderate | Table 4; averaged data, few points a data set |
| C2 | SF distinguishes NP/Z from NP/S where surprisal does not | moderate | t-tests, §4d; some model pairs fail |
| C3 | Syntactic structure is the main factor in garden-path difficulty | weak | offered as a hypothesis the results "motivate" (§4e) |

## Concepts

- **Signalling fraction (SF)**: one minus the largest weight of a
  no-signalling model in a decomposition of the empirical model (eqs 2.4,
  2.5). On these models it is also the causal fraction for the reading
  order.
- **Garden-path effect**: the slowdown in the disambiguating region
  against the unambiguous version of the sentence.

## Connections

It extends the authors' presheaf models of lexical ambiguity (Wang,
Sadrzadeh, Abramsky and Cervantes, [LIT-842](../literature.d/LIT-842.md) and [LIT-851](../literature.d/LIT-851.md), where signalling
was also widespread; its refs 6 and 7) to syntactic ambiguity, and the causal-fraction work
of Abramsky, Barbosa and Searle ([LIT-843](../literature.d/LIT-843.md), its ref 19) to reading order.

## Bearing on the record

- **The lead's question** ([LEAD-182](../leads.d/LEAD-182.md)): is it an adequately powered CbD test
  on human pragmatic judgements, with signalling accounted for and outcome
  coding fixed in advance? It fails every condition:
  - *Human judgements*: not met. The distributions are BERT's and spaCy's.
    The human data are averaged reading times, a processing cost, not a
    judgement.
  - *Pragmatic content*: not met. The content is syntactic; the
    Conclusion says "it is not clear to us how pragmatics concerns can be
    modelled".
  - *A contextuality test*: not met. The scenarios are acyclic and "cannot,
    by design, be contextual" (§3b).
  - *Signalling accounted for*: not in the lead's sense. Signalling is the
    quantity measured, not an influence discounted to isolate
    contextuality.
  - *Power and coding fixed in advance*: no power analysis. The outcome
    space, dependency heads, is fixed by the parser.
- **[LIT-3101](../literature.d/LIT-3101.md)**'s entry, filed unread, said the paper "finds signalling in
  syntactic disambiguation and ties its degree to human reading times",
  evidence "that the direct influences a CbD analysis must discount are
  psychologically real". The first half holds. The second carries less
  than it says: the signalling is between a language model's parse
  distributions at successive prefixes, where the contexts differ by the
  word added. It is not a shift in a reader's answer to a fixed question
  when another question is asked beside it, the direct influence a CbD
  test on judgements discounts. What links it to readers is a correlation
  with averaged reading times.
- **[CLAIM-037](../claims.d/CLAIM-037.md)** ("Language data are signalling"): a parallel. The authors
  say no-signalling is hard to impose on linguistic scenarios and that
  their earlier work used CbD for that reason. Their own models signal by
  construction, since the contexts are different prefixes, so this is
  not new evidence that judgement data signal.
- **[CLAIM-009](../claims.d/CLAIM-009.md)**: no bearing beyond the above; it tests no contextuality.

## Limitations

- No contextuality is tested or possible in the models.
- The probabilities come from one masked language model's completions,
  renormalised after dropping punctuation, and depend on the BERT and
  spaCy variant; smaller variants "predicted the wrong trend" (§4c).
- Reading times are averages over sentences and participants; the
  correlations rest on few points, and several Sturt et al. p-values do
  not survive Bonferroni correction at 0.05 (footnote 6).
- Only forward processing is modelled; readers backtrack (Conclusion).

## Open questions

Whether a signalling measure computed from human parse judgements, not a
model's, at each prefix would predict reading times as well; and whether
a cyclic arrangement of disambiguating contexts could host contextuality
on such data.
