# Readings for LEAD-tmp7hpp8, strand 4 (adaptive forgetting in cognition)

Reader's findings, 2026-12-13. Works: LIT-tmpxnb1l (Anderson and Schooler
1991), LIT-tmpi6yze (Bjork and Bjork 1992), LIT-tmpprimi (Richards and
Frankland 2017). Read against QUESTION-552, CLAIM-1365, TERM-186,
CLAIM-1368, CLAIM-1594, CLAIM-1440, CLAIM-1455, CLAIM-758, CLAIM-1403, each
opened before reading. Proposals only; the filer decides.

## 1. Anderson and Schooler 1991, "Reflections of the Environment in Memory" (LIT-tmpxnb1l)

### Provenance

- Read: https://dyurovsky.github.io/learning-humans-machines/class/13-class/papers/anderson1991.pdf
  — a scan of the published article (Psychological Science 2(6), pp.
  396-408, November 1991), hosted by the course "Learning in Humans and
  Machines" (schedule page https://dyurovsky.github.io/learning-humans-machines/,
  reading for class 13). Kind: course-hosted copy of the published article
  (ADR-074). Fetched 2026-12-13, HTTP 200, PDF, 990,964 bytes; text
  extracted with pdftotext. Read whole: text, figure captions, equations
  where the OCR kept them, references. Some equations (7-11) were lost to
  OCR; their content is stated in the surrounding prose and quoted from
  there. Figure data skipped beyond captions and stated fits.
- Other copies located: none on the ACT-R site. A search of
  act-r.psy.cmu.edu's publication list (`?post_type=publications&s=Reflections+of+the+environment`,
  2026-12-13) returned no matching entry with a PDF; not pursued further
  since a lawful copy was read.
- Metadata check against the LIT: authors John R. Anderson and Lael J.
  Schooler (Carnegie Mellon); Psychological Science vol. 2 no. 6, November
  1991, pp. 396-408; received 1/18/91, revision accepted 7/1/91. The LIT's
  `published: '1991-11-01'` agrees to the month. Correct as registered;
  pages can be added.

### Summary

Memory faces the task of managing "a huge stockpile of memories", and "It
is just too expensive to maintain access to an unbounded number of items"
(p. 396). It would behave optimally "if it made most available those items
that were most likely to be needed". The authors define need probability
and test, in three environmental sources (730 days of New York Times
headlines; CHILDES speech to children; the first author's e-mail senders,
1985-1989), how the probability that an item is needed on the next day or
utterance depends on its past frequency, recency and spacing of use. In all
three, need odds are approximately a power function of frequency and of
time since last use, frequency and recency are approximately additive in
log odds, and there is a spacing-by-retention interaction like Glenberg's
(1976): items whose two past uses were spaced widely have flatter
"retention" in the environment. The same three regularities hold in human
memory. They conclude memory "has the structure it has because the
environment has the structure it has", and give a strength model (summed
power-decaying traces whose decay rate depends on spacing) that reproduces
the practice, retention and spacing data.

### Contribution

A rational, environment-first account of forgetting: lower availability is
the right response to lower estimated need, need is estimated from the
item's history of use, and the shape of forgetting (power, not
exponential) is the shape of need decay in the environment. It turns
"forgetting" from a failure into a retrieval-ordering policy under a
consideration cost.

### Key results

- Optimality criterion and stopping rule (p. 399): "memories are considered
  in order of their need probabilities until the need probability is so low
  that it no longer is worth considering any more. If we let p be the need
  probability, C be the cost of considering a memory, and G be the gain
  associated with a successful retrieval, one should stop when C > pG."
- Mechanism-neutral (p. 399): "We prefer a parallel model in which
  different memories are allocated different resources according to their
  need probability", and the analysis "does not imply a commitment as to
  the mechanism of retrieval"; "whatever memory is doing parallels a
  correct statistical inference."
- Forgetting is not loss but inaccessibility in a large store (p. 396): "In
  any system responsible for managing a vast data base there must be
  failures of retrieval."
- Frequency (pp. 400-401): future probability is proportional to past
  frequency; "The constant of proportionality (1.0 for New York Times, .76
  for child language, and .9 for mail messages) reflects the rate at which
  new terms are appearing"; log need odds linear in log frequency below
  frequency 50.
- Recency (p. 401): need odds against time since last use is a power
  function with exponents .73 (NYT), .77 (speech), .83 (mail); "in each
  case the data do not satisfy an exponential relationship."
- Spacing (pp. 402-403): "At short test lags, probability decreases with
  study lag, but the reverse relationship holds for long test lags";
  retention is "steeper for more massed practice".
- Practice and delay approximately additive in log-odds, in memory and in
  the environment (p. 403), with the caveat "we have no investment in the
  claim that the effects are truly additive".
- Causal reading hedged (p. 403): "We also believe that there is a causal
  link here ... However, it is possible to hold out for the hypothesis of
  an accidental correlation between the two."
- The environment model (p. 405, after Anderson and Milson 1989 and Burrell
  1980 on library loans): items vary in "desirability" that sets their rate
  of use, and desirability rises and falls with item-specific "volatility";
  "an item that has had a number of massed presentations a long while ago
  is identified as probably being a volatile item that had a momentary
  rise to high desirability and is no longer in use."
- Provenance of the analogy (p. 400): Anderson and Milson's earlier theory
  borrowed "mathematical models that were developed to explain library
  borrowings and accesses to files in computer systems"; this paper
  replaces that "argument by analogy" with data on human demands.

### Assumptions

- The demand stream is exogenous: the environment generates needs and
  memory estimates them. Nothing in the analysis lets retrieval itself
  produce later demand.
- Need is estimated from the item's own history of use only (frequency,
  recency, spacing); context and content enter only through later work.
- Gain G and cost C are uniform across items in the stopping rule as
  stated; need is the only item-specific term.
- The three sources stand in for the demands on human memory.

### Concepts

need probability; need odds; cost of considering a memory (C); gain of a
successful retrieval (G); stopping rule C > pG; power-law retention and
practice; spacing effect; desirability and volatility (Burrell, Anderson
and Milson); rational analysis.

### Verdict on the LIT's registered summary

Accurate in substance: "the odds that an item will be needed in the
environment fall with time and rise with use as memory retention does, so
forgetting tracks need." Two refinements: the paper also matches the
spacing interaction, and it states the claim as an optimality analysis with
a stopping rule (C > pG), not only a correlation. "Forgetting" here means
reduced availability ordering, not deletion. The keyword "need
probability" is right.

### Bearing on the entries

- QUESTION-552: background and partial answer to item 1 ("what to cool"):
  a principled rule for cooling by estimated need, with a cost per
  consideration and a gain per successful retrieval. It supplies the
  literature ground the line lacks for use-based availability. It is
  silent on condensing and erasing (items 2-3) and on governance (item 4).
- CLAIM-1365 (standing, availability, fidelity separate): parallels on
  availability. The paper's whole object is availability graded by need,
  independent of any truth-value; nothing in it bears on standing or
  fidelity. Weak support for availability as a separable dimension.
- TERM-186 (availability tiers): parallels and qualifies. Supports the
  idea of availability as a graded, retrieval-order property that is not
  storage ("too expensive to maintain access", not to store). Qualifies the
  discrete tiers: the paper's availability is continuous (need odds,
  resources allocated in proportion), with a single threshold set by C/G.
  Its "parallel model" of resources allocated "according to their need
  probability" is closer to graded ranking than to hot/warm/cold.
- CLAIM-1368 (retention by observed use confirms itself): bounds it, and
  shows exactly where the cache analogy and the cognitive analogy share
  the gap the claim names. Anderson and Schooler's optimality holds because
  the environment's demand stream is exogenous (NYT headlines, parents'
  speech, incoming mail are not produced by the reader's memory). They do
  not consider a system whose retrieval shapes its future demands. So the
  paper supports the use-based rule only where demand is exogenous, and is
  no counter-evidence to CLAIM-1368's self-confirmation loop; it is the
  condition under which CLAIM-1368's worry vanishes. The volatility model
  (desirability that rises and falls) is a second point: an item's need
  can change for reasons outside its use history, which is what CLAIM-1368's
  exploration budget is for.
- CLAIM-1594 (frequency prices one of four grounds): supports its first
  ground and bounds the reach of frequency. Need probability is "recurring
  economy" estimated from frequency, recency and spacing. The stopping rule
  C > pG makes G uniform; CLAIM-1594's other three grounds are cases where
  G (or the loss when the item is missing) is large and p small, which the
  paper's uniform-G analysis cannot represent. It thus parallels
  CLAIM-1403's expected-unavailability-loss term rather than contradicting
  CLAIM-1594. Recency and spacing are evidence beyond frequency: CLAIM-1594
  says "frequency"; the paper shows that recency and spacing pattern carry
  separate information about need.
- CLAIM-1440 (keeping costs retrieval): supports. The founding premise is
  the same: "It is just too expensive to maintain access to an unbounded
  number of items"; failures of retrieval are a necessary consequence of
  a vast store. The cost is per consideration (C), i.e. retrieval, not
  storage.
- CLAIM-1455 (capability-preserving condensation widens the frontier):
  none. The paper has no condensation and no capability formation.
- CLAIM-758 (overconsolidation): none directly. At most background: the
  spacing finding (massed use predicts steeper decay of need) is about
  estimating need, not about stabilization raising later acquisition cost.
- CLAIM-1403 (a tier priced by retrieval noise and recovery): parallels
  and partly supports. The stopping rule C > pG is a one-term version of
  CLAIM-1403's cost: C is "the attention it consumes in contexts that do
  not need it", pG the expected value of having it at hand. It qualifies
  CLAIM-1403's conclusion ("what saves most reconstruction, not what is
  used most often, earns easy reach"): in Anderson and Schooler, with
  uniform G, what is most likely to be needed earns easy reach. The two
  agree once G varies by item; the paper does not let it.

### Contribution to a theory of productive forgetting

- Criterion: an item may lose availability when its estimated need
  probability p falls below C/G, the ratio of the cost of considering it to
  the gain of retrieving it when needed. Need is estimated from frequency,
  recency and spacing of past use.
- Cost counted: the cost of considering an item in retrieval (time,
  resources), per consideration. Not storage.
- Guarantee: approximate optimality of retrieval order, relative to the
  environment's statistics, if those statistics are stationary in form and
  the demand stream is exogenous. No guarantee for any single item.
- Failure guarded against: a retrieval system swamped by an unbounded
  store; the misreading of forgetting as malfunction.

### Limitations

- The demand stream is exogenous by construction; the analysis does not
  cover systems whose retrieval shapes later need (CLAIM-1368's case).
- G is uniform; rare high-value needs (correction, accountability) cannot
  appear.
- The causal claim is hedged by the authors; the evidence is a parallel of
  functional forms between three environmental sources and lab data.
- Fits are below frequency 50; the authors exclude the high-frequency tail
  as unrepresentative of memory experiments.
- Availability only: nothing on whether forgotten items remain stored, are
  condensed, or are lost (that is the Bjorks' question).
- Equation 11's form is admitted to be "a bit arbitrary".

### Candidate THEORY

Sentence: Anderson and Schooler (1991) argue that human memory makes items
available in proportion to their estimated need, the probability they will
be needed now, which in three environmental sources (newspaper headlines,
speech to children, e-mail) falls as a power function of time since last
use, rises as a power function of past frequency, and decays more slowly
after spaced than after massed use, as memory retention does; a system
paying a cost C to consider an item with gain G from retrieving it should
stop considering items when C > pG.

promote_when: A second reading of the environmental analyses (Schooler and
Anderson's fuller report, or a later replication on other demand streams)
finds need odds again a power function of recency and frequency with the
spacing interaction, so that the parallel is not specific to the three
sources.

