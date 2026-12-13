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

## 2. Bjork and Bjork 1992, "A new theory of disuse and an old theory of stimulus fluctuation" (LIT-tmpi6yze)

### Provenance

- Read: https://bjorklab.psych.ucla.edu/wp-content/uploads/sites/13/2016/07/RBjork_EBjork_1992.pdf
  — a scan of the published chapter (Erlbaum, pp. 35-67), posted on the
  Bjork Learning and Forgetting Lab's own site at UCLA, the authors' lab.
  Kind: research-group page, authors' own posting (ADR-074). Located
  through the lab site's WordPress media API
  (`https://bjorklab.psych.ucla.edu/wp-json/wp/v2/media?search=1992`), the
  site's own documented interface, since the lab's research page
  (https://bjorklab.psych.ucla.edu/research/, the LIT's `url:`) summarizes
  the theory but does not link the chapter and the lab has no publications
  page (`/publications/` 404). Fetched 2026-12-13, HTTP 200, PDF, 1,638,957
  bytes, 17 scanned leaves (a title page, then two-page spreads rotated),
  no text layer. Text obtained by rotating each leaf and running tesseract
  OCR, checked against page images of leaves 1-4. Read whole, pp. 35-66;
  the scan ends partway through the references (p. 66), so the last
  reference page (67) was not seen. OCR errors are corrected silently in
  the quotes below where unambiguous ("retrieval" for "retricval").
- Other copies located: https://andymatuschak.org/prompts/Bjork1992.pdf (a
  personal site of a researcher who is neither author nor a course; not a
  kind ADR-074 lists; not fetched, not needed). Lab summary page above
  (read, for the record only; it adds Kornell, Bjork and Cheung 2009 and
  later work, not quoted here).
- Metadata check against the LIT: authors Robert A. Bjork and Elizabeth
  Ligon Bjork (UCLA); chapter 2 of A. Healy, S. Kosslyn and R. Shiffrin
  (eds.), From Learning Processes to Cognitive Processes: Essays in Honor
  of William K. Estes, vol. 2, pp. 35-67, Hillsdale, NJ: Erlbaum, 1992 (the
  scan's header gives this citation). The LIT's `url:` should become the
  chapter's PDF address above; `published: '1992-01-01'` is to the year and
  can stay; pages and publisher can be added. Title case on the LIT is
  sentence case; the chapter's own is "A New Theory of Disuse and an Old
  Theory of Stimulus Fluctuation".

### Summary

The chapter starts from three "peculiarities" of human memory that set it
apart from a tape recorder or computer: storage capacity is "virtually
unlimited" while retrieval is "erratic, highly fallible, and heavily cue
dependent"; retrieval modifies memory, strengthening what is retrieved and
weakening its competitors (retrieval practice and retrieval competition,
from Bjork and Geiselman 1978 and Richardson-Klavehn 1988); and with disuse
older representations regain access relative to newer ones (regression,
spontaneous recovery, recency-to-primacy shifts in pigeons, monkeys and
humans). The new theory of disuse gives each item two strengths. Storage
strength (how well learned) only accumulates and is never lost; retrieval
strength (current ease of access) alone determines recall, is limited in
total and within a cue's set, and is lost through the learning and
retrieval of other items, not through time alone. Storage strength slows
the loss and speeds the regain of retrieval strength; high retrieval
strength retards gains in storage strength. The authors argue the
arrangement is adaptive: losing access to out-of-date items reduces
interference and speeds access to current ones, while keeping them stored
lets them be relearned fast when they become relevant again, and cue
reinstatement restores them when one returns to their context. The second
half compares the theory with Estes's (1955) stimulus-fluctuation model
(habit strength vs response strength), setting out formal similarities and
differences, and reports an unpublished AB-AC experiment the fluctuation
model predicts against common sense.

### Contribution

A two-variable account of forgetting in which loss of access and loss of
content are separate, with access competitive and capacity-limited and
content cumulative; and an adaptive argument that forgetting by loss of
access, not by erasure, is the better updating mechanism, since it removes
interference while keeping fast relearning and cue-triggered recovery.

### Key results

- Storage and retrieval capacities differ (p. 36): storage "appears to be
  one of virtually unlimited capacity. Rather than using up storage
  capacity ... the act of storing new information in memory appears to
  create the opportunities for additional storage"; overlearned items
  become "nonretrievable over years of disuse, though it is a simple matter
  via tests of relearning or recognition to demonstrate that such items
  still exist in storage."
- Retrieval modifies the store (p. 37): "The information retrieved becomes
  more retrievable in the future, and other information can become less
  retrievable"; benefits are "a positive function of retrieval
  difficulty." Richardson-Klavehn's data (p. 39): List 1 recall 63%
  untested, 84% when itself tested, 49% when the competing List 2 response
  was tested.
- Forgetting is adaptive (p. 41): "it is a mistake to view the frequent
  retrieval failures that characterize human memory as simply a weakness
  of the system. In terms of keeping the system current -- in part because
  our storage capacity is so enormous -- it is adaptive that we lose
  retrieval access to information with disuse." Prior addresses "have, for
  the most part, become nonretrievable (though they remain stored)
  [which] reduces confusion and speeds access to our current address" (pp.
  41-42).
- Assumption 1 (p. 42): two strengths; "The probability that an item can
  be recalled ... is completely determined by its retrieval strength ...
  storage strength is a latent variable that has no direct effects on
  performance."
- Assumption 2 (p. 42): "storage strength once accumulated is never lost
  ... there is no limit on the amount of information that can be stored";
  gains in storage strength fall with current storage and current
  retrieval strength (p. 43).
- Assumption 3 (p. 43): "Whereas there is no limit on storage capacity,
  there is a limit on retrieval capacity", global ("a kind of dynamic
  equilibrium is reached where any gain in retrieval strength ... is offset
  by a corresponding loss ... summed across other items") and cue-specific
  (discrimination by relative retrieval strength within "the cued set";
  reconstruction by absolute retrieval strength). "As items are added to
  memory, or as the retrieval strengths of certain items are increased,
  other items become less recallable."
- Assumptions 4-5 (pp. 43-44): retrieval is a more potent event than
  study; gains in retrieval strength are larger for items low in retrieval
  strength and high in storage strength; loss of retrieval strength is
  greater for items high in retrieval strength and low in storage strength.
- Loss of access is by competition, not time (p. 44): it "is not a
  consequence of the mere passage of time, but, rather, is a consequence
  of the learning and practice of other items." "The memory-as-a-box
  analogy, which is so wrong on the storage side ... may have some truth on
  the retrieval side" (pp. 44-45; the Jordan fish-names anecdote).
- Cue-specific inhibition (p. 48, Anderson and Bjork 1990): recall of
  practised items, unpractised categories and unpractised items in
  practised categories .73, .49, .37: "the primary negative impact of the
  retrievals of RP+ items is on RP- items in the same category."
- Adaptive consequences (p. 49): "because the storage capacity of human
  memory is so enormous, we need something to filter or direct access to
  the subset of items most relevant to our current needs. In our theory of
  disuse, retrieval strength plays that role." "It is also adaptive that
  items lose retrieval strength rather than storage strength with disuse:
  Because they become nonretrievable, they are noninterfering, but they
  are relearnable at an accelerated rate should they become pertinent
  again." Loss of retrieval strength "has several advantages over decay or
  displacement processes that leave no representation of the item in
  memory (such as the kind of destructive updating or overwriting
  characteristic of a tape recorder or a computer memory" (pp. 49-50).
- Cue reinstatement (p. 50): "By virtue of our very return to an old
  context or situation, our need for access to information associated with
  that setting becomes greater."
- Regression adaptive, hedged (p. 50): "although the argument is somewhat
  tenuous, the relative or absolute recovery of older memory
  representations with time may frequently be adaptive."
- Status of the theory (p. 44): "we stay at the qualitative level in this
  chapter"; a formal version as "interdependent linear difference
  equations" is promised. Concluding (p. 64): "our conjecture as to the
  adaptive interplay of storage and retrieval processes"; adaptiveness
  taken "as an article of faith".
- Estes contrast (p. 61): "storage strength, once accumulated, is never
  lost, whereas habit strength is reduced in the fluctuation model"; from
  complete extinction relearning would be as slow as original learning in
  Estes, much faster in the theory of disuse. Spacing as productive
  forgetting (p. 54): forgetting before a second presentation "is exactly
  what is necessary to maximize the effectiveness of the second
  presentation" (Estes's fluctuation reading of Melton's paradox).
- Allies itself with rational analysis (p. 41): cites Anderson (1989),
  "Human memory behaves as an optimal solution to the
  information-retrieval problems facing humans".

### Assumptions

- Storage is unlimited and lossless to a first approximation; all
  forgetting is loss of access.
- Retrieval capacity is bounded, so access is zero-sum within a cue's set
  and globally.
- Disuse correlates with irrelevance or replacement (the friend's maiden
  name, the old locker combination); items stop being used because they
  are replaced or their context is gone.
- The cue set is fixed by the probe's context; reinstating the context
  restores access.

### Concepts

storage strength; retrieval strength; retrieval capacity (global and
cue-specific); retrieval practice; retrieval competition (later
retrieval-induced forgetting); regression and spontaneous recovery;
relearning savings; cue reinstatement, encoding specificity; disuse;
habit strength and response strength (Estes); stimulus fluctuation.

### Verdict on the LIT's registered summary

Accurate in its core: "storage strength and retrieval strength separated;
items are not lost from storage, they become hard to retrieve." Missing,
and central to this lead: that retrieval capacity is limited and access is
competitive, so loss of access is caused by the use of other items, not by
time; that retrieval itself modifies strengths; and the adaptive argument
that access-loss is better than erasure because stored items relearn fast
and return on cue. "Never lost" is the authors' first approximation, not
a finding. The venue and editors are right; pages 35-67 can be added.

### Bearing on the entries

- QUESTION-552: bears on items 1, 3 and 4. On erasure (item 3), the
  strongest literature argument the line has for keeping content while
  removing access: erasure loses relearning savings and cue-triggered
  recovery. On governance and reactivation (item 4), cue reinstatement is
  a reactivation mechanism of the kind TERM-186's triggers name. On what
  to cool (item 1): disuse, here measured by the use of competitors, not
  by time.
- CLAIM-1365 (standing, availability, fidelity separate): supports the
  split of availability from what is kept. Storage strength and retrieval
  strength are separate variables with separate dynamics, and the chapter
  argues adaptively for keeping them apart. It is an analogy at most for
  "fidelity": storage strength is how well learned, not at what level of
  detail; the chapter has nothing on condensation. Nothing on standing.
  So: supports the availability/retention separation, silent on fidelity
  as representation and on standing.
- TERM-186 (availability tiers): supports and qualifies. Supports cold as
  "in storage, out of retrieval", and reactivation by trigger (cue
  reinstatement). Qualifies three ways: (a) availability in the chapter is
  relative and competitive within a cue set, so an entry's tier cannot be
  set alone; raising some entries lowers others (CLAIM-314's
  non-independence, which QUESTION-552 already cites); (b) availability is
  per cue, not per entry: an item can be cold to one probe and hot to
  another, which the tiers' per-entry grading does not express; (c) the
  purged tier is exactly what the chapter argues against: relearning
  savings are lost only by erasure.
- CLAIM-1368 (retention by use confirms itself): parallels and partly
  supports the mechanism. In the theory, retrieval strengthens what is
  retrieved and weakens its cue-set competitors ("retrieval competition"),
  so use-driven availability is self-reinforcing within a cue set, the
  same loop CLAIM-1368 names. The chapter treats this as adaptive, under
  the assumption that disuse tracks replacement or loss of relevance; it
  gives no guard against an item disused because of the loop itself.
  Bounds CLAIM-1368's worry: in the theory nothing is lost from storage, so
  the loop costs access, not content, and is recoverable by cue or
  relearning.
- CLAIM-1594 (four grounds): parallels "corrective readiness" through the
  regression and recovery argument: an old procedure that comes back into
  use when the new one is dropped (p. 50). Does not distinguish the four
  grounds; its keeping ground is uniform (keep everything in storage).
- CLAIM-1440 (keeping costs retrieval): supports, with a mechanism. "As
  items are added to memory ... other items become less recallable"; the
  cost of keeping is interference with retrieval, not storage, and it
  falls on items in the same cue set. Qualifies: in the theory, the
  remedy is lowered access to the old, not removal; the cost CLAIM-1440
  names is met by access-loss alone.
- CLAIM-1455 (condensation widens the frontier): background at most. The
  spacing and "forgetting helps relearning" results (p. 54; Assumption 4:
  larger gains for items low in retrieval strength) are a different
  generative role for forgetting: lowered access makes later learning of
  the same item stronger. Not condensation, and not new capabilities.
- CLAIM-758 (overconsolidation): parallels a mechanism. Assumption 2's
  "high retrieval strength is assumed to retard the accumulation of
  additional storage strength" and the regression findings (entrenched old
  habits return under stress, p. 39) are cases where strong prior learning
  raises the cost of later updating. Background, not evidence, for
  CLAIM-758's specific signature (rising acquisition cost under continued
  stabilization, held capabilities kept).
- CLAIM-1403 (tier priced by noise and recovery): supports two of its
  terms. Retrieval noise: interference within a cue set. Recovery cost:
  relearning savings make recovery cheap for items high in storage
  strength. Qualifies the per-entry sum, as ARG-262 already does: the noise
  term is relative to the cue set.

### Contribution to a theory of productive forgetting

- Criterion: an item loses access when other items in its cue set are
  used and it is not; disuse relative to competitors, standing in for
  replacement or loss of relevance. Erasure is not a criterion at all:
  nothing should go from storage.
- Cost counted: interference (confusion, intrusion of out-of-date items)
  and retrieval time within a cue set; the bounded retrieval capacity.
- Guarantee: reversibility. A forgotten item is relearned "at an
  accelerated rate", may still be recognized, and returns when its cues
  are reinstated. No guarantee that it is recalled when needed without
  those cues.
- Failure guarded against: interference by out-of-date items (proactive
  interference), and the loss of relearning savings that destructive
  overwriting would cause.

### Limitations

- Qualitative; the formal model is promised, not given. Predictions are
  "accommodated", the authors say, not tested, except the cue-specific
  inhibition experiment (Anderson and Bjork 1990) and the Estes AB-AC
  study.
- "Never lost" is assumed to a first approximation; the chapter gives
  relearning and recognition as evidence, not a test of losslessness.
- The adaptive argument rests on disuse tracking irrelevance; it is
  "an article of faith", and the regression argument is "somewhat
  tenuous" in the authors' words.
- Unbounded storage is the crux. For a record, storage is cheap but the
  chapter's argument does not price storage at all, so it cannot say when
  erasure would be right.
- The cue-set is not specified beyond context and semantic similarity.

### Candidate THEORY

Sentence: Bjork and Bjork (1992) propose that each item in memory has a
storage strength, how well learned it is, which only accumulates, and a
retrieval strength, its current accessibility, which alone determines
recall, is limited in total and within the set of items a cue designates,
and is lost through the learning and retrieval of other items rather than
through time; they argue that losing access rather than storage is
adaptive, because out-of-date items stop interfering while remaining
quickly relearnable and recoverable when their cues are reinstated.

promote_when: A formal statement of the theory, by the authors or
others, fits data showing both that retrieving some items lowers the
recall of their unretrieved cue-set competitors and that items no longer
recallable are relearned faster than new items, so that the two-strength
account is tested beyond the qualitative accommodation given in the
chapter.

## 3. Richards and Frankland 2017, "The Persistence and Transience of Memory" (LIT-tmpprimi)

### Provenance: not read; Unfetched

- Located, lawful, not read: the publisher's free copy. Neuron's open
  archive makes the article free to read (OpenAlex `oa_status: bronze`,
  `pdf_url` https://www.cell.com/article/S0896627317303653/pdf; Semantic
  Scholar `openAccessPdf` the same address). Tried 2026-12-13:
  https://www.cell.com/neuron/fulltext/S0896-6273(17)30365-3 and
  https://www.cell.com/action/showPdf?pii=S0896-6273%2817%2930365-3 both
  returned 403 with a Cloudflare "Just a moment..." challenge;
  https://www.sciencedirect.com/science/article/pii/S0896627317303653
  returned 403 with a Cloudflare-marked "There was a problem providing the
  content" page. Stopped there, as the brief says; the bronze PDF address
  is on the same host, so not retried. **Status for the filer: Unfetched
  (ADR-053), at https://www.cell.com/article/S0896627317303653/pdf,
  obstacle Cloudflare challenge at cell.com and sciencedirect.com,
  2026-12-13.**
- Europe PMC (REST search on the DOI, 2026-12-13): PMID 28641107, no PMCID,
  `isOpenAccess: N`, `inEPMC: N`. No PMC route.
- Course copy, gone: http://cbmm.mit.edu/sites/default/files/documents/Week3_RichardsFrankland2017.pdf
  (MIT CBMM, a course's week-3 reading; would count under ADR-074)
  redirects to https and returns 404 (2026-12-13). Not a copy any longer.
- Located, not a kind that counts, not fetched:
  https://public.3.basecamp.com/p/8vUmWMnbvEhA5bz7X7qSaEkS/attachments/33022474-9435-11ee-9030-82252566b7e4/download/persistence-transience-memory.pdf
  (an anonymous Basecamp attachment; no course, author or permission
  shown) and https://sherpapg.com/wp-content/uploads/2017/12/Persistance-and-Transience-of-Memory-STUDY.pdf
  (a company's site, no permission statement). SciSpace's page
  (https://scispace.com/papers/the-persistence-and-transience-of-memory-5676m7h68c)
  lists the paper but carries no PDF. ResearchGate lists it (expected
  challenge; not tried). No copy found on either author's lab pages by
  search.
- Metadata from the indexes (not from the text): Blake A. Richards and
  Paul W. Frankland, Neuron 94(6), 1071-1084, 21 June 2017, a Perspective.
  Agrees with the LIT. Nothing here is from the text: the LIT's summary
  stays unverified.

### Neighbours read instead (step 5)

Neither restates the Perspective as a whole. Both are later open-access
papers co-authored by Richards (one also by Frankland) that cite it for
the hypothesis they test, so they show what its authors take it to claim
and test two of its ideas in models. Neither is held in the record
(grep for titles, "neurogenesis", "episodic control", "beneficial
forgetting": NOTE-1249 is a moth-metamorphosis paper, NOTE-865 Dasgupta and
Gershman; neither is these).

#### 3a. Tran, Santoro, Liu, Josselyn, Richards and Frankland 2022, "Adult neurogenesis acts as a neural regularizer", PNAS 119(45) e2206704119

- Provenance: Europe PMC REST,
  https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9659416/fullTextXML
  (ADR-101 route; search filter OPEN_ACCESS:y), 2026-12-13, HTTP 200,
  JATS XML; licence in the XML: "Copyright © 2022 the Author(s). Published
  by PNAS. This article is distributed under Creative Commons
  Attribution-NonCommercial-NoDerivatives License 4.0 (CC BY-NC-ND)."
  Read: abstract, significance, introduction, results, discussion, figure
  captions. Skipped: methods detail, SI.
- Summary: models adult hippocampal neurogenesis as turnover, reinitialising
  the weights of a small random subset of hidden units during training of
  a CNN on CIFAR-10, and finds it improves test accuracy (74.36 ± 0.16% to
  76.20 ± 0.20%) while lowering training accuracy, i.e. it regularizes, as
  well as dropout and better than weight decay or Gaussian noise. Targeting
  turnover at low-L1 units does no better than random; at high-L1 units it
  hurts. Neurogenic networks are less robust to ablation and to turnover
  after training.
- Key passages: "these new neurons are naive and therefore do not encode
  any aspects of past experience. Second, their integration gradually
  reconfigures hippocampal networks"; "neurogenic networks do not improve
  training accuracy, and in fact, they sacrifice training accuracy in
  order to achieve the previously observed higher test accuracy";
  "turning over 3.2% of neurons every 640 minibatch updates ... had the
  greatest impact"; "whereas low levels of neurogenesis may promote
  overfitting (i.e., memorization or no forgetting), high levels of
  neurogenesis may promote underfitting (i.e., forgetting). In between
  these extremes, moderate levels of neurogenesis may prevent overfitting
  and promote generalization"; "when neurogenesis-like turnover occurs at
  the time of testing we observed a decrease in performance ... neurogenic
  networks need to keep training if they are to retain high performance."
  It cites Richards and Frankland 2017 (its ref. 5) for "neural noise may
  be one such strategy by which the brain performs regularization".
- What of the original it restates: the regularization reading of
  forgetting (transience prevents overfitting to particular episodes and
  aids generalization), attributed to the Perspective and to the authors'
  group. What it does not restate: the Perspective's framing that memory's
  goal is decision-making, not faithful transmission; its review of
  forgetting mechanisms; any claim about outdated information in changing
  environments.
- Bearing: CLAIM-758 parallels and bounds (an inverted U: no forgetting
  overfits, too much underfits; forgetting as protection against
  overfitting, inside the training distribution, which is the case
  CLAIM-758 is kept apart from); CLAIM-1455 parallels weakly (lost detail
  buys generalization, not new capabilities, and it is noise, not
  condensation); CLAIM-1365, TERM-186, CLAIM-1368, CLAIM-1594, CLAIM-1440,
  CLAIM-1403, QUESTION-552: none, except that the "targeting by importance
  did not help" finding is a caution for any importance-scored pruning.
- Theory of productive forgetting: criterion: none per item; a rate of
  random turnover tuned on held-out data. Cost: training fit, and
  robustness to later perturbation. Guarantee: none; an empirical optimum
  on one task. Failure guarded: overfitting to the training set.
- Limitations: one dataset, one architecture; turnover is weight reset,
  not forgetting of memories; the link to hippocampus is by analogy, as
  the authors say ("caution is warranted").
- Candidate THEORY: Tran and colleagues (2022) find that resetting the
  weights of a small random fraction of a network's hidden units during
  training, as a model of adult neurogenesis, raises test accuracy while
  lowering training accuracy, as dropout does, and argue that moderate
  turnover regularizes memory while too little overfits and too much
  forgets. promote_when: The regularizing effect of turnover is found
  again on another task or architecture, or in an animal study that
  manipulates neurogenesis and measures generalization.

#### 3b. Yalnizyan-Carson and Richards 2022, "Forgetting Enhances Episodic Control With Structured Memories", Frontiers in Computational Neuroscience 16:757244

- Provenance: Europe PMC REST,
  https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8991683/fullTextXML,
  2026-12-13, HTTP 200, JATS XML; licence: "This is an open-access article
  distributed under the terms of the Creative Commons Attribution License
  (CC BY)." Read: abstract, introduction, methods (environments,
  controller, forgetting rule, representations), results, discussion.
  Skipped: equations of the representations, supplementary figures.
- Summary: an episodic-control RL agent keeps a dictionary of states and
  returns, capped at a fraction of the environment's states; when full it
  overwrites the least recently accessed entry. With structured state
  representations (place cell, successor representation) moderate
  forgetting (cap at 60-70%) slightly improves foraging over unbounded
  memory; with unstructured ones any cap hurts. Random overwriting removes
  the benefit; least-recently-accessed overwriting keeps bottleneck states
  and states near the reward and drops peripheral ones.
- Key passages: "the mammalian brain forgets more than is required based
  on limitations of mnemonic capacity"; "forgetting reduces the influence
  of outdated information and states which are not frequently visited on
  the policies"; "restricting the size of the memory bank to 60-70% of its
  full capacity conferred the greatest advantage in most environments";
  "the structured representation performance advantage was eliminated
  when random items were deleted from memory, and instead, more forgetting
  always led to performance reductions"; "Agents which replaced the oldest
  entry in memory showed a greater tendency to preserve bottleneck states
  and states near the reward location"; "our forgetting mechanism did not
  use anything other than time since last retrieval to determine what gets
  over-written"; "It is possible that systems with a 'meta' process on the
  storage and recall of memories ... but without forgetting, could perform,
  as well as our model with partial forgetting." It cites Richards and
  Frankland 2017 for the "beneficial forgetting" hypothesis that
  "transient memories may provide a better substrate for decision making,
  as they would render animals more flexible and better at generalization",
  and for forgetting that "minimizes interference from outdated or noisy
  information".
- What of the original it restates: the normative hypothesis that
  forgetting serves decision-making by removing outdated and noisy
  information and aiding generalization, in its own words, attributed to
  the Perspective. What it does not: the review of mechanisms
  (neurogenesis, synaptic decay, interference), and the claim about
  changing environments is in its discussion only; its mazes are
  stationary (one fixed reward location).
- Bearing: CLAIM-1368 qualifies: a recency rule (LRU) worked here, but
  only because access is driven by an exogenous task through a fixed
  environment, and with the representation doing the work: forgetting
  helps only when what remains can stand in for what went (structured
  representations let neighbours answer for forgotten states). CLAIM-1455
  parallels: forgetting under a cap improved behaviour when the kept
  representation preserved relational structure, a weak analogue of
  "condensation that preserves operational capability"; the paper's own
  caveat (a meta-process without forgetting might do as well) is the
  CLAIM-1455 defeater's shape. CLAIM-1440 supports in the model: unbounded
  memory performed worse than capped memory, through interference of
  outdated or rarely visited entries. TERM-186, CLAIM-1403: background
  (eviction by recency; no tiers, no recovery). CLAIM-1594: bounds: the
  agents' kept states were the high-traffic bottlenecks, so recency served
  recurring economy; nothing here tests the rare-but-critical grounds.
  CLAIM-758: background (generalization, not acquisition cost).
- Theory of productive forgetting: criterion: least recently accessed,
  under a capacity cap. Cost: interference of outdated or rarely visited
  entries on the policy. Guarantee: none; it holds when the representation
  lets kept neighbours stand in for forgotten items. Failure guarded:
  incoherent, low-confidence policy from noisy or outdated entries.
- Limitations: small gridworlds; stationary task; forgetting is
  overwrite, not access loss; effect sizes "modest".
- Candidate THEORY: Yalnizyan-Carson and Richards (2022) find that an
  episodic-control agent whose memory is capped and overwrites its least
  recently accessed entries forages slightly better than one with
  unbounded memory when states are stored with structured representations,
  and worse when they are not or when entries are overwritten at random,
  because recency-based forgetting keeps bottleneck and near-goal states
  and drops rarely visited ones. promote_when: The benefit of capped,
  recency-based forgetting over unbounded memory for structured
  representations is found again in another task, or a non-stationary
  version of these.

### What the record can and cannot say of the original

Through the neighbours, only that its authors and a co-author cite it for
the "beneficial forgetting" hypothesis: transience aids generalization and
decision-making by removing outdated or noisy information. The LIT's
registered summary ("memory's goal is to optimize decisions, not to
transmit information faithfully") is consistent with how the neighbours
cite it, but is not verified from the text. No bearing on the entries is
claimed for the original itself.

## Recheck (grep of record/, case-insensitive, after reading)

Terms: rational analysis, need probability, Anderson and Milson, Schooler,
retrieval-induced, retrieval strength, storage strength, spacing effect,
relearning, encoding specificity, proactive interference, neurogenesis,
episodic control, beneficial/active/adaptive forgetting, transience,
noise injection, dropout, least recently, Burrell, library loan.

Held entries the first search (by the LEAD's plan) missed:

- QUESTION-095 (lines 146-149) already names "Anderson and Milson 1989,
  whose need probability is the formal 'expected reuse' for internal
  memory", unread. Anderson and Schooler 1991 is the empirical companion
  of Anderson and Milson; its reading bears on QUESTION-095 and on
  CLAIM-303's expected reuse (recurrence as evidence of reuse: the paper
  shows recency and spacing are evidence too).
- NOTE-873 / THEORY-359 (Lieder and Griffiths, resource-rational analysis,
  Active): quote Anderson and Milson second-hand ("presorts memories
  optimally ... a resource-rational stopping rule that trades off the cost
  of continued memory search"). Anderson and Schooler's C > pG is that
  stopping rule from a primary source; NOTE-873 can now be tied to it.
- NOTE-865 (Dasgupta and Gershman, "Memory as a computational resource",
  Read): bias and interference among reused results in a capacity-limited
  network, and episodic control "most valuable when experience is scarce";
  a neighbour of both Bjork (interference) and Yalnizyan-Carson (episodic
  control under forgetting).
- NOTE-887 (Risko and Gilbert, cognitive offloading): names proactive
  interference; Bjork and Bjork give the mechanism and the adaptive reading.
- CLAIM-074 (Active, "Fidelity is relative to learning history") uses
  "fidelity" in a different sense from CLAIM-1365 (fidelity of an
  interpreter, not level of detail kept); a terminological neighbour only,
  not evidence. Worth a filer's note so the two senses are not conflated.
- NOTE-864 (Gray and Fu) uses "retrieval strength" informally (a group
  differs "in more than retrieval strength"); not the Bjorks' construct.

Not held (searches empty): retrieval-induced forgetting; storage strength
and retrieval strength as constructs (only in LIT-tmpi6yze and NOTE-864's
informal use); "beneficial forgetting" or "active forgetting"; Burrell's
library-loan model; least-recently-used eviction by name. "Spacing effect"
appears only in two systematic reviews of spaced training (LIT-2094,
LIT-2102) and NOTE-1610, not as a memory-theory account. No "not held"
verdict above is overturned.

## Across the strand: what it offers a theory of productive forgetting

- Two separable questions the line already separates (CLAIM-1365), now
  with literature behind them: how available an item is (Anderson and
  Schooler; Bjork retrieval strength) and whether it is kept at all
  (Bjork storage strength). Both cognitive sources argue for lowering
  access, not erasing; Bjork argues explicitly that erasure loses fast
  relearning and cue-triggered recovery.
- A rule for access (Anderson and Schooler): lower access when estimated
  need falls below the cost-to-gain ratio; estimate need from frequency,
  recency and spacing. Valid where demand is exogenous; CLAIM-1368 is the
  case where it is not, and none of the readings addresses that case.
- A cost the line names (CLAIM-1440) with a mechanism (Bjork; Yalnizyan-
  Carson): interference within a cue set, which makes access relative,
  not per entry (CLAIM-314, ARG-262, CLAIM-1403's caveat).
- Forgetting as generalization (the neighbours of Richards and Frankland):
  a different benefit, protection against overfitting, bounded by an
  optimum (too little overfits, too much underfits), and depending on a
  representation that lets what is kept stand in for what went.
- Gaps the strand leaves: none of the works prices a rare, high-value need
  (CLAIM-1594's last three grounds; CLAIM-1403's unavailability loss);
  none treats a store whose retrieval shapes its own demand.

## For the retro

- Going right: the lab site's WordPress media API found the Bjork chapter
  when the lab's pages did not link it and no publications page exists;
  worth adding to the brief's known routes ("for a WordPress lab site, try
  /wp-json/wp/v2/media?search=<year or name>").
- Going right: OCR of a rotated, text-less scan with tesseract worked once
  the leaves were rotated and run in parallel; the first unrotated serial
  run stalled for minutes and produced nothing. Note for briefs: rotate
  first, `xargs -P`, `OMP_THREAD_LIMIT=1`.
- Going wrong: the one course copy of Richards and Frankland (MIT CBMM)
  has gone 404, and the publisher's bronze copy sits behind Cloudflare, so
  a work that is free to read is Unfetched; the owner can supply it or
  allow cell.com.
- Judgement call to check: I treated andymatuschak.org, a Basecamp
  attachment and sherpapg.com as copies that do not count under ADR-074
  (none is a course, author, group or listed scholarly host, and none
  states permission). The filer may want a ruling on personal researcher
  sites that host papers for their own study notes.

## Filing

Filed 2026-12-13 in /home/user/nucleation on claude/lead-forgetting-theory,
under brief file-reading v2 and the lead's {CHANGES}. Nothing committed by
me there; some of these files already appear in the lead's
work-in-progress commits.

FILES CREATED
record/literature.d/LIT-tmp0ozha.md
record/literature.d/LIT-tmpft3pf.md
record/literature.d/LIT-tmpoeeg7.md
record/notes.d/NOTE-tmplypih.md
record/notes.d/NOTE-tmpx4xos.md
record/notes.d/NOTE-tmp4gulr.md
record/notes.d/NOTE-tmpgsg2o.md
record/theory.d/THEORY-tmpf2eat.md
record/theory.d/THEORY-tmp2msrw.md
record/theory.d/THEORY-tmpppus8.md
record/theory.d/THEORY-tmpn2aqp.md
record/arguments.d/ARG-tmp0n928.md

FILES EDITED
record/literature.d/LIT-tmpxnb1l.md
record/literature.d/LIT-tmpi6yze.md
record/literature.d/LIT-tmpprimi.md
record/questions.d/QUESTION-552.md
record/questions.d/QUESTION-095.md
record/claims.d/CLAIM-1368.md
record/claims.d/CLAIM-1440.md
record/claims.d/CLAIM-1365.md
record/claims.d/CLAIM-1594.md
record/claims.d/CLAIM-1403.md
record/claims.d/CLAIM-1455.md
record/claims.d/CLAIM-758.md
record/terms.d/TERM-186.md

### What was filed

- LIT-tmpxnb1l: Deferred to Active, version 2; pages 396-408 added;
  summary rewritten. NOTE-tmplypih (Read), THEORY-tmpf2eat (Proposed,
  empirical, `bears_on` QUESTION-552 and QUESTION-095).
- LIT-tmpi6yze: Deferred to Active, version 2; `url:` replaced by the
  chapter PDF on the Bjork lab site; Erlbaum, pp. 35-67 (read to p. 66)
  added; version 2's history says version 1's url was the lab's research
  page, not a copy (version 1's note left as written). NOTE-tmpx4xos
  (Read), THEORY-tmp2msrw (Proposed, interpretive, `bears_on`
  QUESTION-552).
- LIT-tmpprimi: Deferred to Unfetched (ADR-053), version 2; status note
  gives https://www.cell.com/article/S0896627317303653/pdf, the Cloudflare
  challenge at cell.com and sciencedirect.com, 2026-12-13, the dead CBMM
  copy, and the ruling that non-author personal sites (andymatuschak.org
  and the like) do not count, owner's ruling pending; "Standing in the
  record" names both stand-ins and how far each stands in. No NOTE or
  THEORY.
- Stand-ins (ADR-114), each registered with `luria new lit`, Active, with
  history saying so: LIT-tmp0ozha (Tran et al. 2022, NOTE-tmp4gulr,
  THEORY-tmpppus8) and LIT-tmpft3pf (Yalnizyan-Carson and Richards 2022,
  NOTE-tmpgsg2o, THEORY-tmpn2aqp). Both THEORYs `bears_on` QUESTION-552.
  Searched first by DOI across the tree and every remote head
  (10.1073/pnas.2206704119, 10.3389/fncom.2022.757244): not held.
- LIT-tmpoeeg7: Anderson and Milson 1989, Deferred, registered because
  NOTE-tmplypih relies on its model of the environment at second hand
  (ADR-114); not held before (tree and the 40 most recent remote heads
  searched by DOI and title).
- ARG-tmp0n928 (Proposed, form analogy, grounds THEORY-tmpf2eat, concludes
  CLAIM-1368): Anderson and Schooler's optimality rests on exogenous
  demand, so it lends no support to use-based availability in a record.
  Change 3: filed as an ARG rather than `bounds`, since CLAIM-1368's own
  text does not cite this paper as its limit. Bjork qualifying TERM-186 is
  a dated note, per the lead.
- Dated notes, each appended below the existing ones: QUESTION-552 (3),
  QUESTION-095 (1), CLAIM-1368 (3), CLAIM-1440 (3), CLAIM-1365 (2),
  CLAIM-1594 (2), CLAIM-1403 (2), TERM-186 (2), CLAIM-1455 (3),
  CLAIM-758 (2). All analogies or parallels from human memory or models,
  so no `corroborates` or `bounds` edge was written; the only relations are
  the THEORYs' `bears_on` to QUESTION-552 and QUESTION-095, and the ARG.
  No note on LEAD-tmp7hpp8 (change 4).

### Quotes the filing leans on

- THEORY-tmpf2eat and ARG-tmp0n928: "would be behaving optimally if it
  made most available those items that were most likely to be needed" (p.
  396); "one should stop when C > pG" (p. 400); "in each case the data do
  not satisfy an exponential relationship" (p. 403); "steeper for more
  massed practice" (p. 405); the causal hedge (p. 405); desirability and
  volatility (p. 407). Pages from the scan's page breaks.
- THEORY-tmp2msrw and the TERM-186 note: Assumption 1 "completely
  determined by its retrieval strength ... a latent variable" (p. 42);
  "storage strength once accumulated is never lost" (p. 42); "Whereas
  there is no limit on storage capacity, there is a limit on retrieval
  capacity" and "As items are added to memory ... other items become less
  recallable" (p. 43); "not a consequence of the mere passage of time"
  (p. 44); "relearnable at an accelerated rate should they become
  pertinent again" (p. 49); "decay or displacement processes that leave no
  representation" (pp. 49-50). Quotes are from OCR of the scan, with
  unambiguous OCR errors corrected; the lead may want to check them
  against the page images.
- THEORY-tmpppus8: 74.36 ± 0.16% vs 76.20 ± 0.20%; "sacrifice training
  accuracy"; the overfitting/underfitting passage (Discussion). Checked
  verbatim against the XML text.
- THEORY-tmpn2aqp: "60–70% of its full capacity"; "eliminated when random
  items were deleted from memory"; "bottleneck states and states near the
  reward location" (Results 3.1, 3.5). Checked verbatim against the XML
  text.

### promote_when met

None. No held THEORY's `promote_when` is met by these readings.

### Bearings left out

- CLAIM-1427, CLAIM-1389, CLAIM-1412, CLAIM-1361, QUESTION-105: none of
  the four readings bears on correction-safe condensation, retention
  requirements, roots and liveness, or generations beyond a loose
  analogy; left out as too loose.
- CLAIM-1440 from Tran et al., CLAIM-1594 and CLAIM-1403 from Tran et al.:
  none.
- NOTE-873 / THEORY-359 (Lieder and Griffiths): the stopping rule there is
  quoted second-hand from Anderson and Milson; the tie is named in
  NOTE-tmplypih's Connections, with no dated note on THEORY-359 (Active,
  not in {SHARED}); the lead may add one.

### Works quoted that I could not identify

None. Works mentioned only in passing (Glenberg 1976, Burrell 1980,
Estes 1955, Richardson-Klavehn 1988, Anderson and Bjork 1990, Woodworth
and Schlosberg 1954) are not quoted or relied on and have no LIT.

### For the retro (filing)

- Going right: checking each neighbour's quotes programmatically against
  the extracted XML text caught one quote-mark difference (“meta” vs
  'meta') before filing.
- Going wrong: the remote-head search over all 1,174 heads by `git grep`
  ran past two minutes; I cut it to recent heads after the DOI searches had
  finished across all heads. A brief could say: search by DOI across all
  heads, by title across the recent ones.
- Going wrong: I created the two stand-in LITs before the remote-head
  search had finished; it came back clean, but the order was wrong.
