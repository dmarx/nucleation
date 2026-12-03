# Reader notes: Barnett & Crutchfield, "Computational Mechanics of Input–Output Processes" (arXiv:1412.2690)

Reader's running notes, 2026-12-03. Not a record entry. Quotes are from the
arXiv v3 PDF; the PDF-to-text extraction drops the glyph ε, restored here as [ε].
Page numbers are those printed in arXiv v3.

## Provenance

- Read: arXiv v3 PDF (26 Jan 2016, "Updated to conform to published version
  plus additional corrections"), https://arxiv.org/pdf/1412.2690, 44 pp. as
  served (30 pp. printed + references), text extracted locally with pdftotext.
- Read in full: abstract, §I, §III (channels; Defs 1–4, Prop 1), §IV
  (classification; Def 5; §IV.A–D, §IV.H read closely, E–G and I skimmed), §V
  (global ε-machine), §VI (ε-transducer, Eq. 9, Def 8), §VII (structural
  complexity), §VIII (reproducing a channel, Prop 2 statement), §IX
  (optimality: Props 3–6, Defs 9–10, Thm 1, Lemma 1, Thms 2–3, Cor 1, all
  proofs followed), §X, §XI, §XIV (discussion, all of A–C), §XV, Appendix A
  (definitions and Prop 7 statement; induction proof skimmed).
- Skimmed: §II (review of processes and ε-machines), §XII (examples
  revisited; only the memoryless/Delay paragraph read closely), §XIII (simple
  nonunifilar channel; read the statistical-complexity paragraph), the
  wordmap figures.
- Skipped: proof of Prop 2 in detail; Appendix A induction steps after (A2).

## Copies located (2026-12-03)

| Address | Kind | Outcome |
|---|---|---|
| https://arxiv.org/abs/1412.2690 | arXiv abstract page | fetched, HTTP 200 |
| https://arxiv.org/pdf/1412.2690 | arXiv PDF, v3 | fetched, HTTP 200, read |
| https://doi.org/10.1007/s10955-015-1327-5 | publisher (Springer) version of record | not fetched; not needed (arXiv v3 states it conforms to the published version) |
| https://api.crossref.org/works/10.1007/s10955-015-1327-5 | Crossref metadata (no email sent) | fetched, HTTP 200, used for bibliography |

No bot check, paywall or refusal met.

## Bibliographic data

- Nix Barnett and James P. Crutchfield, "Computational Mechanics of
  Input–Output Processes: Structured Transformations and the ε-Transducer",
  *Journal of Statistical Physics* 161(2): 404–451 (issue Oct 2015; online
  12 Aug 2015). doi:10.1007/s10955-015-1327-5 (Crossref).
- arXiv:1412.2690 [cond-mat.stat-mech]; v1 8 Dec 2014; v2 8 Jul 2015; v3
  26 Jan 2016. Santa Fe Institute Working Paper 14-12-046.
- The synthesis's venue (J. Stat. Phys., 2015) is right.

## Summary

The paper extends computational mechanics from a single stationary process
to a channel: a map from each bi-infinite input sequence to a distribution
over output sequences (Def 1), assumed total, stationary, ergodic and causal
(anticipation-free). Joint input–output pasts are grouped by the conditional
law of future outputs given future inputs (Eq. 9); the classes are the
channel's causal states and, with their input-conditioned transition
matrices T^(y|x), form the ε-transducer (Def 8). It proves the ε-transducer
reproduces the channel (Prop 2), that causal states shield past from future
(Props 3–4), are jointly unifilar (Prop 5) and conditionally Markov (Prop 6),
are maximally prescient (Thm 1), that any prescient rival refines them
(Lemma 1), and that they are minimal (Thm 2) and unique (Thm 3). Statistical
complexity becomes input-dependent, C_X = H[π_X]; its supremum over input
processes is the "channel complexity" C_μ. A catalogue of binary example
channels gives a classification by Markov orders under feedforward (input
history) and feedback (output history) (Def 5).

## Contribution

A general, history-based definition of the ε-transducer (earlier versions,
Crutchfield 1994 report and Shalizi's 2001 thesis, assumed unifilarity; here
it is derived, Appendix A proves the definitions equivalent), with
optimality theorems paralleling Crutchfield & Shalizi 1999 and Shalizi &
Crutchfield 2001 (its refs [18], [19]), and an input-independent model of a
memoryful channel whose complexity measure depends on the input.

## Key results (section / page / short quote)

1. Scope, §III p.5–6: "generalizing the [ε]-machine presentation of a given
   process to a presentation of a controlled process—that is, to
   input-output (I/O) processes."
2. Channel totality, §III p.6: "the channels we consider are total (defined
   for every possible input sequence)."
3. Causal equivalence, §VI p.12, Eq. (9): joint pasts are equivalent iff
   P(Y→ | X→, (X,Y)← = past) agree. Why input futures are conditioned on,
   p.13: "we condition on the input future X→, as a channel is defined by its
   output behavior given input. Requiring causal equivalence for the output
   future alone (or the joint future for that matter) requires knowledge of a
   particular input process as well."
4. Quantifier, §IX p.15 (proof of Prop 5): "Since causal equivalence applies
   for any joint future, it applies to the particular future beginning with
   symbol pair (a, b)". So the relation quantifies over every input future and
   every output future (all finite lengths, Thm 1 proof "for all L").
5. Input dependence, §VI p.12: "each stationary input to a channel can drive
   its causal states into a different stationary state distribution"; §VII
   p.13: C_X = H[π_X], "C_X's dependence on input requires a new
   interpretation"; C_μ = sup_X C_X.
6. Joint unifilarity, Prop 5 p.15: "The current causal state S0 and current
   input-output symbol pair (X, Y)0 uniquely determine the next causal state."
7. Maximal prescience, Thm 1 p.16: "Among all rival partitions R of joint
   pasts, the causal states have maximal prescience and they are as prescient
   as pasts". Proved for every finite length L.
8. Refinement, Lemma 1 p.17: "The partition of a prescient rival R̂ is a
   refinement (almost everywhere) of the causal-state partition".
9. Minimality, Thm 2 p.17: "For any given input process X, causal states have
   the minimal conditional statistical complexity among all prescient rival
   partitions". Uniqueness, Thm 3 p.17: "If C_X(R̂) = C_X(S) for every input
   process X, then the corresponding states R̂ and S are isomorphic to one
   another almost everywhere."
10. "Feedback" in this paper, §IV.C–D p.9: "A channel can depend, however, on
    past outputs as well as inputs." It is the channel's dependence on its own
    output history, not inputs that depend on outputs.
11. Closed loop, §XIV.C.4 p.26 (proposed, not developed): "the computational
    mechanics representation of the perception-action cycle is two
    cross-coupled [ε]-transducers—one's output is the other's input and vice
    versa."
12. From data, §X p.18: an ε-transducer can be built from a joint process
    only "provided that the input process satisfies certain requirements";
    the algorithms are deferred to sequels.
13. Memoryless channels, §XII (p.18–19): "there is a single causal state containing
    every past ... C_X = C_μ = 0."

## Assumptions

Discrete, finite or countable alphabets; stationary channel (Def 2); ergodic
channel and input (Def 3); causal channel (Def 4; finite anticipation handled
by delay, "the optimality theorems established must be modified slightly");
total channel; input process exogenous (the channel is a family indexed by
fixed input sequences); joint distribution known (no estimation); infinite
pasts and futures handled informally ("we do not include these extra
steps", p.14–15).

## Concepts

channel / I/O process; causal (anticipation-free) channel; causal
equivalence for channels; ε-transducer; global ε-machine (the ε-machine of
the joint process); future morph; joint unifilarity; prescience; prescient
rival; input-dependent statistical complexity C_X; channel complexity C_μ;
topological state complexity; channel Markov orders (pure / irreducible
feedforward and feedback); causal-state wordmap; history vs generator
ε-transducer.

## Verdict on the synthesis (source.md §4–§6)

- "develops the ε-transducer as a predictive representation of controlled
  processes": accurate. The paper's own phrase is "a presentation of a
  controlled process". "Controlled" means driven by an exogenous input; there
  is no control objective and no input that depends on output.
- Is the "developmental predictive state" the ε-transducer construction with
  a relabelled alphabet? Yes, exactly, under three conditions. (i)
  Interventions are the input alphabet X and outcomes the output alphabet Y,
  and the history h is the joint input–output past (the paper's (x,y)←).
  (ii) T is every test: every finite input word x_{0:L} paired with every
  output event over Y_{0:L}, at every L. Eq. (9) and the Prop 5 proof
  quantify over all input and output futures; since infinite-future morphs
  are fixed by finite-length ones, all finite cylinders suffice. With a
  smaller T, ~_T is in general coarser than the causal-state partition and
  the paper's theorems do not apply to it. (iii) f_τ(h) = P(O_τ | h, do(τ))
  is the channel's P(Y_{0:L} | x_{0:L}, past). The paper never writes "do";
  the channel is defined by fixing each input sequence (Def 1), which is the
  interventional reading, and that is what makes the states independent of
  the input process.
- "coarsest sufficient representation": matches Lemma 1 (prescient rivals
  refine the causal states) and Thm 2. The paper adds what the synthesis
  lacks: joint unifilarity (Prop 5), so the quotient can be updated
  recursively from the last (input, output) pair, and Markovity (Prop 6).
- The ε-approximation (2ε bound, §5 of the synthesis): nothing in the paper.
  Its results are exact prescience only; there are no approximate causal
  states, no metric on histories, no error bounds.
- Feedback, if the input is chosen by the system being modelled: the paper
  does not treat it. Its "feedback" is output-to-channel (finding 10); the
  closed loop is a one-paragraph proposal (finding 11). Reader's analysis,
  not the paper's: if inputs depend on past outputs (a controller in the
  loop), the conditional P(Y→ | X→, past) computed from the observed joint
  process is no longer the channel's, because future inputs then carry
  information about future outputs. The ε-transducer survives only if the
  tests are true interventions that set the input from outside, overriding
  the controller's policy. If the "input" is the controller's own
  development, there is no exogenous input alphabet; the closed system is
  an autonomous joint process. Its model is then the global ε-machine (§V),
  which has no interventions. Section X's "certain requirements" on the input
  are where this would have to be addressed, and they are not stated.
  Stationarity is a second obstacle: Def 2 and π_X assume a stationary
  channel and input, and development is in general non-stationary.

## Bearing on named codes

- TERM-062 (causal state): the ε-transducer is a third instance the term's
  two named machines do not cover. Source pasts are joint input–output pasts;
  the target is not one conditional law but a family indexed by input futures
  (P(Y→ | X→ = x→, past) for every x→). TERM-062's definition fits only if
  "target" is read as that family; the TERM could name the ε-transducer with
  W = (X,Y) and target Y→ given X→. Also: minimality here is per input
  process (Thm 2), and uniqueness needs equal C_X for every input (Thm 3).
- CLAIM-152 (sufficiency boundaries are target-relative): corroborates,
  twice. The paper states that choosing the target (output future given input
  future, versus output or joint future) changes what is needed: finding 3.
  And §XIV.C.3 makes the input/output split itself a choice: "Produce the
  [ε]-transducer for each bipartite input-output partitioning of the global
  [ε]-machine alphabet ... a way to choose the 'best' input-output,
  driver-drivee decomposition."
- THEORY-756 (Crutchfield & Shalizi 1999, LIT-1260): the paper cites it as
  [18] and parallels its proofs. Thm 1 is proved "for all L", i.e. prescience
  at every finite length, consistent with THEORY-756's repair of that paper's
  footnote-2 condition. Thm 2's proof uses H(R̂) ≥ H(f(R̂)) via Lemma 1, not a
  one-step Markov argument.
- LIT-1126 (Shalizi & Crutchfield 2001; NOTE-1372): cited as [19]; Props
  3–4, Thm 1, Lemma 1, Thms 2–3 are its causal-shielding, prescience,
  refinement, minimality and uniqueness results carried over to channels. Its
  NOTE's caveat that minimality is for the whole future carries over: Lemma
  1 needs a rival prescient at every L; a rival matching only a finite
  horizon can be coarser.
- LIT-1240 (memoryless transduction; THEORY-743): a different partition.
  LIT-1240 groups present inputs x by Pr(Y | X = x). The ε-transducer groups
  pasts, with the present input conditioned on, not partitioned; for a
  memoryless channel it has one causal state and C_X = 0 (finding 13). The two
  constructions do not coincide; LIT-1240's partition of inputs lives in the
  ε-transducer's transition labels, not its states.

## Limitations, including gaps in the paper's own argument

- Exact theory only: joint distribution known; no estimation results (BSI
  inference deferred to a sequel), no approximation results.
- Measure-theoretic looseness, admitted: conditionals on infinite pasts and
  futures, and "almost everywhere" with respect to an input-dependent
  measure. Since the causal states are said to be input-independent but
  Lemma 1, Thm 2 and Thm 3 hold a.e. under a given input process, it is not
  shown which pasts are covered when an input process gives some input pasts
  zero weight. Thm 3 sidesteps this by requiring equality "for every input
  process".
- Conditional P(Y→ | X→, past) at input futures with zero probability under
  the input process is taken from the channel definition (total), not from
  the joint process; §X's conditions for recovering it from a joint process
  are not given.
- No treatment of inputs that depend on outputs (closed loop); stationarity
  and ergodicity throughout.
- History vs generator equivalence left open (§XI: "we leave such a proof to
  future work").
- Theorem numbering: Thm 3 is stated before Thm 2's proof in the printed
  layout; content unaffected.

## Candidate THEORY sentence

Barnett and Crutchfield show that for a stationary, ergodic, causal channel
on discrete alphabets, grouping joint input–output pasts by the conditional
law of future outputs given every future input yields states, the
ε-transducer, that are as predictive as the full past, jointly unifilar,
refined by every equally predictive partition, of least entropy under any
given input process, and unique when that holds for every input process,
though their entropy depends on the input process driving the channel.

promote_when: a re-derivation in the record of Thm 1, Lemma 1 and Thms 2–3
for channels (prescience at every finite length; refinement almost
everywhere under a stated input process; minimality of C_X; uniqueness when
C_X agrees for every input process), or an independent published proof of
the same, with the measure under which "almost everywhere" is taken stated.

## Recheck of the record

Grep of claims.d, theory.d, questions.d, terms.d, cases.d, distinctions.d,
leads.d (and literature.d, notes.d for the work itself) for transducer,
ε-transducer, channel, input-output, υ-machine, prescient, statistical
complexity, predictive state, controlled process, 1412.2690, Nix Barnett.

- The work is not held: no LIT for arXiv:1412.2690.
- Held entries mentioning the ε-transducer or citing this paper:
  NOTE-032 (LIT-041, "Work capacity of channels with memory": its C4 "recovers
  the Boyd et al. / ε-transducer condition"; "Barnett & Crutchfield's
  ε-transducers [30] supply the sufficient-statistic and unifilarity
  notions"); NOTE-1091 (LIT-1376, Aevyra: names "predictive state
  representations and the ε-transducer for memory defined by future tests" as
  precedents, the synthesis's very pairing); NOTE-945 / LIT-1165 (James,
  Barnett & Crutchfield 2016, transfer-entropy critique, which points to the
  ε-transducer; §XIV.C.2 here cites as [85] a criticism of transfer entropy
  and promises its own sequel [86], "Shannon information measures and
  decompositions", in preparation); NOTE-844
  (contextuality simulation: "ε-transducers need log 24 ≈ 4.585 bits").
- Same construction, other target: THEORY-820 (υ-machine, "coarsest
  prescient partition", Rosas et al.); THEORY-2205 / TERM-146 (macrostates as
  causal states, Shalizi & Moore; "coarsest possible prescient partition");
  THEORY-743 (IB optima coarsen the memoryless causal-state partition).
- Predictive-state neighbours: CLAIM-925 (Kalman filter predictive state
  x̂_{t+1|t}); THEORY-256 (transformers embed predictive/belief states).
  The "Littman" hits are POMDP works (LIT-2056 Kaelbling, Littman &
  Cassandra; LIT-2038 Smallwood & Sondik), not the PSR paper the synthesis
  cites; no LIT for Littman, Sutton & Singh 2001 was found.
- Input–output equivalence as an agency test: QUESTION-228, QUESTION-086,
  CASE-125 (a closed-loop/agency setting where the synthesis's feedback
  problem bites).
- "transducer" in THEORY-153 (Beer's VSM) and LIT-133 ("minimal observer" as
  a finite-state transducer) is a different, non-probabilistic sense.
- No distinction or lead holds the ε-transducer.
