# Reader report: Littman, Sutton & Singh (2001), "Predictive Representations of State"

Reader's running notes, 2026-12-03. Final.

## Provenance

- **Read**: the author copy on Sutton's publications page,
  http://incompleteideas.net/papers/LSS-02.pdf (7-page dvips/Distiller PDF,
  clean text layer, pdftotext). Read in full: abstract, introduction, §1
  (definitions, Eqs. 1–3, Theorem 1), §2 (proof, `search`, Lemma 1, float/reset
  worked through), §3 Conclusion, footnotes, references. Nothing skipped.
  Figures 1–2 seen only through their captions and extracted labels.
- **Cross-checked against** the proceedings PDF (below), an OCR'd scan with
  the same text. The two agree wherever compared.
- Page numbers: Sutton's page gives "Advances in Neural Information Processing
  Systems 14:1555-1561". I map PDF page k to page 1554+k. The 7 pages and the
  7-page range agree, but the printed proceedings page numbers are not on
  either copy.

## Copies located (all on 2026-12-03)

| Address | Kind | Outcome |
|---|---|---|
| https://proceedings.neurips.cc/paper/2001/hash/1e4d36177d71bbb3558e43af9577d70e-Abstract.html | publisher's abstract page | fetched (200) |
| https://proceedings.neurips.cc/paper_files/paper/2001/file/1e4d36177d71bbb3558e43af9577d70e-Paper.pdf | publisher's PDF (scan with OCR; 14 PDF pages, 7 with content and 7 blank) | fetched, read for cross-check |
| https://proceedings.neurips.cc/paper_files/paper/2001/file/1e4d36177d71bbb3558e43af9577d70e-Bibtex.bib | publisher's BibTeX | fetched; `pages = {}`; lists only Littman and Sutton |
| http://incompleteideas.net/publications.html (entry anchor `#PSRs`) | co-author's publications page | fetched; gives the pages 1555–1561 and links the copy below |
| http://incompleteideas.net/papers/LSS-02.pdf | author's copy on a faculty page (lawful) | fetched, **read in full** |
| https://dblp.org/search/publ/api | bibliographic API | **bot check** (Anubis "Making sure you're not a bot!"); stopped; not retried |

Note: the NeurIPS abstract page and BibTeX omit Singh. Both PDFs, the PDF
metadata ("Author: Michael L. Littman, Richard S. Sutton, Satinder Singh") and
Sutton's page list three authors. Cite all three.

## Bibliographic data

Michael L. Littman, Richard S. Sutton, Satinder Singh. "Predictive
Representations of State." In T. G. Dietterich, S. Becker, Z. Ghahramani (eds.),
*Advances in Neural Information Processing Systems 14* (NIPS 2001), MIT Press,
2002, pp. 1555–1561 (pages from Sutton's page). No DOI. URL:
https://proceedings.neurips.cc/paper/2001/hash/1e4d36177d71bbb3558e43af9577d70e-Abstract.html.
Affiliations: AT&T Labs–Research (Littman, Sutton); Syntek Capital (Singh).

## Summary

The paper puts a third approach beside generative-model state (the POMDP
belief state) and history-based state (k-order Markov): represent state by a
vector of predictions for chosen *tests*. A test is an action–observation
sequence. Its prediction given history h is the probability that its
observations occur if its actions are taken. A set of tests is a PSR when its
prediction vector is a sufficient statistic for the environment: every test's
prediction is a function of it. The paper treats the linear case, where every
test's prediction is a linear function of the vector, and gives the recursive
update (Eq. 3). Its one theorem: any environment with a finite POMDP model has
a linear PSR with at most as many tests as that POMDP has states. The proof is
a polynomial-time construction from a known POMDP: a depth-first search for
tests with linearly independent outcome vectors, and projection matrices built
with a pseudoinverse. The float/reset example shows that no k-order Markov
model is exact, that a 5-state POMDP is, that the linear PSR found has 5 tests,
and that a nonlinear PSR of 2 tests would do. The conclusion lists learnability,
compactness, generalization and extension to options as advantages still to
be shown.

## Contribution

The first formulation, the paper says, of predictive state with both
stochasticity and actions. It extends Jaeger's uncontrolled observable-operator
models and Rivest and Schapire's deterministic diversity representation. It
also proves that linear PSRs are no less general or compact than POMDPs.

## Key results (page = proceedings page under the mapping above)

1. **Tests and predictions** (Introduction, p. 1556). "a PSR is a vector of
   predictions for a specially selected set of action-observation sequences,
   called tests"; the prediction is "the probability of its observations
   occurring (in order) given that its actions are taken (in order)".
2. **Sufficiency as the defining property** (p. 1556). "If we knew the outcome
   of all possible tests, then we would know everything there is to know about
   the system. A PSR is a set of tests that is sufficient information to
   determine the prediction for all possible tests (a sufficient statistic)."
3. **Formal definition** (§1, p. 1557). p(h) is a PSR "if and only if it forms
   a sufficient statistic for the environment, i.e., if and only if
   P(t|h) = f_t(p(h))" for every test t and history h. P(t|h) = P(ht)/P(h).
   Linear PSR: P(t|h) = p(h) m_tᵀ (Eq. 2). Update: p_i(hao) =
   p(h)m_{aot_i}ᵀ / p(h)m_{ao}ᵀ (Eq. 3).
4. **Theorem 1** (§1, p. 1558). "For any environment that can be represented
   by a finite POMDP model, there exists a linear PSR with number of tests no
   larger than the number of states in the minimal POMDP model."
5. **Construction** (§2, pp. 1558–1559). Outcome vectors u(ε) = e_n,
   u(aot) = (T^a O^{a,o} u(t)ᵀ)ᵀ, "the probabilities of the test t when applied
   from each underlying state". The `search` returns at most n tests, each "no
   test is longer than n action-observation pairs". It runs in polynomial
   time.
6. **Lemma 1** (p. 1559). "The outcome vectors of the tests in Q can be
   linearly combined to produce the outcome vector for any test."
   M_ao = (U⁺T^aO^{a,o}U)ᵀ and m_ao = (U⁺T^aO^{a,o}e_nᵀ)ᵀ reproduce the
   POMDP's distribution over histories (p. 1560).
7. **Float/reset** (pp. 1556–1557, 1560). "No k-order Markov method can model
   this system exactly, because no limited-length history is a sufficient
   statistic". Two tests (r1, f0r1) suffice in principle, but "it would
   require a nonlinear updating process for the PSR". The linear Q has 5 tests.
   The projection vectors "need not contain only positive entries".
8. **Size only bounded above** (p. 1557): "we have not ruled out the
   possibility it can be considerably smaller".
9. **Learning open** (§3, p. 1560): "it is an open question whether something
   similar can be done with a PSR … outcomes are conditioned on behavior,
   violating some required independence assumptions."
10. **Factored compactness, conjectured** (§3, pp. 1560–1561). For cross-products of
    POMDPs (Singh & Cohn), linear PSRs "increase linearly with the number and
    size of the component POMDPs", whereas the POMDP grows exponentially. This is
    stated as an "(apparent) advantage" and not proved.

## Assumptions

Discrete, finite sets of actions A and observations O. The environment is a
fixed probability function over action-conditional observation sequences,
P(o₁…o_ℓ | a₁…a_ℓ). Prediction only: "We consider only predicting the system,
not controlling it" (p. 1557). Theorem 1 needs a finite POMDP and a known
model, and the construction starts from that model, not from data. Linearity of
the projections is a restriction chosen for the theorem.

## Concepts

test; history (a test forming the initial stream); prediction vector p(h);
predictive state representation; sufficient statistic "for the environment"
(all tests' predictions are functions of p(h)); projection function f_t and
linear projection vector m_t; linear PSR; recursive update (Eq. 3); outcome
vector u(t) and matrix U; the null test ε; linear independence of tests;
`search`; generative-model vs history-based state; k-order Markov; belief
state; float/reset; options.

**Absent from the paper** (checked by search of the text): "core test",
"system-dynamics matrix", any equivalence or quotient of histories,
"minimal"/"coarsest" applied to a PSR, approximate PSRs, causal or
interventional language. "Observable operator" appears only in the title of
Jaeger's paper in the references. These belong to later literature, which I
did not read. I do not attribute them.

## Verdict on the synthesis (source.md §4–§6)

- **Accurate as far as it goes.** §6's gloss, "represents the state of a
  controlled dynamical system through action-conditional predictions of
  future observations … by the probabilities of outcomes under specified
  sequences of actions", matches the abstract and result 1.
- **Not in this paper: the quotient and its minimality.** The paper never
  forms H/∼ by equal predictions and never calls any representation the
  coarsest or minimal sufficient one. Its "sufficient statistic" means that
  every test's prediction is a function of p(h). That makes the target the
  entire action-conditional future. The minimality the synthesis's
  Proposition relies on is the causal-state result (TERM-062, THEORY-756)
  carried to action-conditional laws. It is not Littman et al.'s. The paper
  bounds PSR size only from above, by POMDP states.
- **Target differs.** A PSR must be sufficient for *all* tests. The
  synthesis's Ψ ranges over an admissible family 𝒯 whose outcome events O_τ
  sit at "some subsequent horizon". With a restricted 𝒯, Z_𝒯 is not a PSR in
  this paper's sense. It is a target-relative partition (CLAIM-152), the
  causal state with target "the outcomes of 𝒯 under their interventions".
  With 𝒯 = all tests, Z_𝒯 is exactly the set of distinct PSR states, the
  image of p. That follows from Eq. 1, though the paper does not say it.
- **do-notation.** The paper's P(t|h) is conditional on the actions "being
  taken" in a model where actions are inputs. It reads naturally as
  intervention, but the paper uses no causal vocabulary and says nothing
  about confounding by a policy. It flags only that learning from data is
  harder because "outcomes are conditioned on behavior".
- **What the synthesis drops.** The paper's substance is finiteness,
  linearity and a recursive update (Eq. 3; Theorem 1). The synthesis's
  Proposition uses none of these. Its proof ("identical representations
  produce identical predictions") is the trivial direction of sufficiency.
- **"Developmental PSR."** Relabelling A as capability acquisitions keeps the
  formalism only if the acquisitions are a discrete action set and the joint
  learner–environment process is a fixed function P over action-conditional
  histories. Theorem 1's bound then needs that joint process to be a finite
  POMDP. The paper says nothing about a predictor whose own organization is
  part of the predicted system. It names learning under behaviour-dependent
  data as open.
- **Answer to the question asked.** Exactly as defined in §4, the
  "developmental predictive state" is the PSR/causal-state construction (the
  quotient by equal action-conditional predictions over a declared test
  family) with a relabelled action set. It adds no mathematics. It adds an
  interpretation: which tests, and which actions (acquisitions) count. §6
  itself concedes this ("need not require an entirely new mathematical
  theory"). §5's ε-approximation (d_𝒯 ≤ 2ε) has no counterpart in this
  paper.

## Bearing on the named codes

- **TERM-062 (causal state).** Supports, and calls for a note. A PSR state
  is a sufficient statistic for the action-conditional future, which makes it
  the input–output analogue of the target-relative partition. The paper does
  not give the coarsest-partition property. "Not interventional" holds of
  TERM-062. The PSR conditions on chosen actions, so a note should say that
  the action-conditional case conditions on inputs, without causal claims.
- **CLAIM-152 (sufficiency is target-relative).** Corroborates. The paper's
  sufficiency is "for the environment", i.e. for all tests, and its own
  float/reset example shows the same history being sufficient or not
  depending on the representation class (k-order vs PSR). A restricted test
  family gives a different partition, as the claim says.
- **THEORY-756.** Complementary. It supplies the minimality, for an
  uncontrolled stationary process, that the synthesis wants. This paper
  supplies the controlled and finite-dimensional side and no minimality.
- **CLAIM-401.** Fits its "predictive sufficiency … relative to a declared
  target". PSR sufficiency is target = all tests, at all horizons.
  Linearity is a further, separate restriction of the class of
  representation.
- **QUESTION-517.** Bears: it gives a fourth "predictive state dimension",
  the linear PSR dimension (number of linearly independent tests), bounded
  above by POMDP states and possibly much smaller (result 8), and conjectured
  additive over factored products (result 10). It does not answer the
  question.
- **CLAIM-1580.** Bears only as formal vocabulary. A model mapping to low
  error the distribution an acquisition brings about is an action-conditional
  predictor. If acquisitions are actions, the PSR is one candidate form for
  it. The paper says nothing about inquiry or capabilities.
- **LIT-2056 (Kaelbling, Littman, Cassandra 1998).** Cited by this paper
  (p. 1558) as its POMDP definition. Same POMDP sextuple and belief-state
  update. The PSR is offered as the alternative to that belief state.
  LIT-2056 should name this work as the PSR alternative.
- **LIT-2038 (Smallwood & Sondik).** No direct bearing. Not cited here.

## Limitations, including gaps in the paper's own argument

- P(t|h) = P(ht)/P(h) and Eq. 3 divide by probabilities that may be zero.
  Histories with probability zero are not addressed.
- Eq. 3 is derived for any PSR, but the paper does not show that a PSR's
  state is closed under update in general. It uses linearity, and for
  nonlinear PSRs it asserts the float/reset 2-test update without giving
  it.
- The 2-test float/reset PSR is asserted from an "informational analysis",
  not shown. "always a sufficient statistic to predict the next pair" holds
  from the rightmost state, as the text says, and is not proved.
- Theorem 1 is stated for the *minimal* POMDP. The proof works for any POMDP
  of n states, which is stronger, but no minimal linear PSR is constructed,
  and no lower bound or uniqueness is given.
- Linearity is a choice. The paper does not say which environments without
  a finite POMDP still have a finite linear PSR.
- The construction needs the true POMDP. No learning algorithm, no
  approximate PSR and no error analysis are given. Learnability,
  compactness, generalization and the options extension are stated as
  prospects. The factored-product size claim is "(apparent)".
- The "first specific formulation … both stochasticity and actions" priority
  claim is the authors'. I did not check it.
- The rhetoric about history-based methods breaking symmetry, and POMDP
  learning's "equipotential" states, is unargued.

## Candidate THEORY

**Sentence.** Littman, Sutton and Singh define a predictive state
representation as a vector of predictions for a set of action-observation
tests from which every test's prediction is a function. They show that any
environment with a finite POMDP model has a linear one whose number of tests
is at most the POMDP's number of states, updatable recursively from each new
action and observation.

**promote_when.** The construction is checked: on a finite POMDP (e.g.
float/reset), the `search` procedure returns at most n tests whose
pseudoinverse projections reproduce the POMDP's probabilities for all
action-observation sequences up to a stated length, and the linear update of
Eq. 3 keeps the predictions equal to those computed from the belief state.

## Recheck (record searched after reading)

Searched claims.d, theory.d, questions.d, terms.d, cases.d, distinctions.d and
leads.d for: core test, system-dynamics matrix, observable operator,
action-conditional, Moore–Nerode, transducer, float/reset, Rivest/Schapire,
k-order Markov. **None held** (Jaeger appears only in CLAIM-814, reservoir
computing, unrelated). No LIT or THEORY holds this paper. It is "named only in
passing" in curation.d/2026/10/31/084833.md, and NOTE-1091 (Aevyra, "The
Ledger of Will") names PSRs as a precedent for "memory defined by future
tests".

Held entries the first search missed, with their bearing:
- **THEORY-256** (Active; "predictive state embeds … in orthogonal
  per-factor subspaces of total dimension Σ(d_n − 1)"): the empirical
  counterpart of the paper's conjecture that factored products have PSRs
  additive in the components (result 10). Strong link. **QUESTION-157**
  (Open) is its follow-on.
- **THEORY-820** (Active; informational closure = causal closure): the
  υ-machine, a target-relative predictive partition. It sits beside the PSR as
  another choice of source and target.
- **THEORY-1395** (Active; POMDP belief state sufficient for control; from
  LIT-2056): the generative-model state the paper contrasts with PSRs.
  Related: **CASE-153**, **CLAIM-520** (POMDP notes), **TERM-079** (belief).
- **CLAIM-925** (Proposed; the Kalman filter as an exact Markov augmentation
  with finite memory coordinates): the linear-Gaussian analogue of "recursive
  state vs finite history". Same contrast as PSR vs k-order Markov.
- **THEORY-157** (Proposed; sufficiency theorems in Markov categories): the
  general notion of sufficiency the PSR definition instances.
- **THEORY-484** (Proposed; options-based hierarchical RL): the extension the
  conclusion proposes (predicting option outcomes).
- **THEORY-2205** (Proposed; macrostates are causal states of observables):
  target-relativity, which CLAIM-152 already carries.
- Not held: a reading of Barnett & Crutchfield's ε-transducer (another
  reader's task), or of any later PSR paper (core tests, the system-dynamics
  matrix, learning).
