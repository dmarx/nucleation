---
status: Read
paper: LIT-3092
title: 'Canales-Johnson et al., front-to-back information flow tracking bistable perception with and without report'
version: 1
history:
- version: 1
  date: '2026-12-08'
  note: >-
    Read on 2026-12-08 for LEAD-112 by the lead worker, from PMC10194963
    (open access, CC BY), fetched as JATS XML through the Europe PMC REST
    API's documented full-text route
    (www.ebi.ac.uk/europepmc/webservices/rest/PMC10194963/fullTextXML;
    ADR-101), after its search API gave isOpenAccess Y, and converted to
    text. Read in full: abstract, Introduction, Results, Discussion, and
    the Methods on participants, stimulus, design and EEG recording.
    Skimmed: the Methods on OKN analysis, the CNN, the information measures
    and statistics. Not read: the supporting information and the figures
    themselves (only their captions). The article has no page numbers;
    sections are cited. Every quotation was rechecked by script against
    the downloaded text. No email address sent.
date: '2026-12-08'
summary: >-
  Forty observers viewed an ambiguous moving plaid, seen either as one
  pattern (integrated) or two sliding gratings (differentiated), in
  alternating runs with and without report; percepts were inferred from
  the optokinetic nystagmus (OKN). Scalp-EEG front-to-back directed
  information rose before switches to the integrated percept with and
  without report; frontal information differentiation, and frontal theta,
  followed the percept only with report. So one measure followed the
  percept and another followed report. The authors concede it is a
  no-report, not a no-cognition, design. For [LEAD-112](../leads.d/LEAD-112.md)'s question: it
  separates report from perception, not access from experience.
---
<!-- inactive-ok-file: THEORY-094 CLAIM-643 — Proposed or new; the account read from this work and the entries it bears on -->

# NOTE-tmpvrlfx: Canales-Johnson et al., front-to-back information flow tracking bistable perception with and without report

## Contribution

A within-subject contrast of report and passive viewing of the same
bistable stimulus, with the percept read from eye movements in both, to
"disentangle perception from report" (abstract) for two information-theory
measures: directed information between frontal and parietal electrodes
(dir-INFO) and information differentiation within each (diff-INFO).

## Key results

- **Percept read from the eyes** (Results, "Oculomotor signals"). A CNN
  trained on OKN epochs classified switch direction at 85% against button
  presses and 80% in the no-report runs; switch counts from buttons and from
  the CNN correlated at r = 0.88; dominance durations were gamma
  distributed in both conditions. "Participants were not informed about the
  relationship between perception and oculomotor signals".
- **Report condition** (Results). Feedback (front-to-back) dir-INFO rose
  before switches to the integrated percept, not in the feedforward
  direction; frontal diff-INFO rose before the differentiated percept, but
  only when locked to the button press: "this measure may capture processes
  involved in (manual) report, rather than in the experience of a
  perceptual state".
- **No-report condition** (Results). Feedback dir-INFO again distinguished
  the percepts; diff-INFO did not: "directed information distinguishes
  visual contents even in the absence of explicit report, while
  information differentiation in anterior locations is dependent upon
  report". Frontal 1-18 Hz power before the integrated percept appeared
  only in the button-locked report analysis.
- **Eye movements** (Results). Five arguments, and a reanalysis of an
  auditory bistability data set with the same feedback pattern, against
  the effects being an oculomotor artefact.
- **Scope, by the authors** (Discussion): "The experiment designed here
  can be regarded as a so-called 'no-report paradigm' and not the stricter
  'no-cognition paradigm'"; "We cannot and did not control what observers
  were doing during passive viewing"; and "it is possible that participants
  were preparing an overt response in both conditions but just withheld
  their response in the no-report condition".
- **What it is about** (Discussion): not the threshold of consciousness
  but "which neural processes influence the competition between
  alternative interpretations of ambiguous visual input".

## Assumptions

- That OKN tracks the percept, not only the stimulus motion, in passive
  viewing as in report; the decoder that reads it was trained on
  report-labelled data.
- That dir-INFO and diff-INFO measure integration and differentiation of
  the percept's content, a premise taken from the group's earlier auditory
  work.
- That the integrated and differentiated percepts are each consciously
  seen in both conditions.

## Concepts

- **Directed information (dir-INFO)**: how far the past of one EEG signal
  predicts the future of another beyond the second's own past; a
  model-free directed connectivity measure.
- **No-report versus no-cognition**: removing the report does not remove
  thinking about the percept, which the authors name and do not control.

## Bearing on the record

The lead's question, plainly: **no**. It shows two measures coming apart,
one following the percept with or without report and one following report.
That is a dissociation of perception from report, which is what no-report
designs give. Both percepts are seen and, by the design, available
throughout, so access and experience are not separated, and the authors
say thought about the percept is not removed.

- **[THEORY-094](../theory.d/THEORY-094.md)** (supports, does not meet its promote_when). The authors
  state [THEORY-094](../theory.d/THEORY-094.md)'s diagnosis in their own words ("no-report" is not
  "no-cognition") and leave it unaddressed. The measure that survived the
  removal of report is the one that would also carry percept-aligned
  thought; the one that vanished is report-specific. It is scalp EEG and
  a non-content-specific measure, not the intracranial within-study
  contrast with switches made inconspicuous that the promote_when asks
  for.
- **[QUESTION-048](../questions.d/QUESTION-048.md)** (evidence on the no-report kind). The no-report
  evidence follows the percept, and with it whatever cognition tracks the
  percept; it does not follow experience apart from access. The percept is
  read from OKN through a decoder trained on report, so the no-report
  marker is validated through report.
- **[CLAIM-643](../claims.d/CLAIM-643.md)** (corroborates, no-report limb). A held no-report study
  that, by its authors' own account, does not remove differential
  post-perceptual cognition. Argued in [ARG-tmpbbaxq](../arguments.d/ARG-tmpbbaxq.md).
- **[NOTE-2317](NOTE-2317.md) and [NOTE-2318](NOTE-2318.md)** (context). The Discussion describes
  Brascamp et al.'s unnoticed switches ([LIT-3089](../literature.d/LIT-3089.md)), though its reference
  [31] is a different Brascamp paper (Brascamp, Klink and Levelt 2015, on
  Levelt's propositions) and [LIT-3089](../literature.d/LIT-3089.md) is not in the reference list: a
  citation slip. It sets its result beside macaque prefrontal firing
  before switches, citing a 2020 preprint by Kapoor, Dwarakanath et al.,
  apparently the preprint of [LIT-3094](../literature.d/LIT-3094.md). Their frontal
  feedback reading sides with a frontal role in resolving ambiguity, which
  Brascamp et al.'s switch-BOLD result argued against for switch
  transients. The two measure different things and do not conflict
  directly.
- **[QUESTION-061](../questions.d/QUESTION-061.md)** (left out). Nothing in it measures whether one content
  reaches one consumer and not another; no bearing is written.

## Limitations

- Scalp EEG: "The low spatial resolution of our EEG measurements, however,
  precludes any claims about the specific origins of these observed
  feedback signals".
- The measures distinguish two percepts that differ in integration itself,
  so dir-INFO may track the kind of percept (one object or two) rather
  than which content is held, for any content.
- Alternating report and no-report runs may carry the report set into
  passive viewing, as the authors concede.
- Gap in the argument: that dir-INFO "reflects bistable perception"
  without report is shown; that it reflects the experience rather than
  percept-aligned cognition is not, and the paper does not claim it.
