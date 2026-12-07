---
number: 182
status: Active
formerly:
- CLAIM-tmpdj0qe
title: 'Addressability, not storage, anchors'
statement: >-
  Storage is not anchoring, addressability is: a structure that is kept but
  cannot be pointed at part by part does not stop re-derivation, and the
  same content becomes an anchor once its parts get addresses
version: 5
history:
- version: 2
  date: '2026-10-29'
  note: >-
    Tenth status review (ADR-057). CLAIM-185 moves from rests_on to
    complements: this claim refines it, persistence being necessary
    but not enough, and needs only the notion of an anchor, which
    QUESTION-038 states, not CLAIM-185's thesis. The claim is
    unchanged.
- version: 3
  date: '2026-11-15'
  note: >-
    Note of 2026-11-15 added: phase-coded memory, Plate's holographic
    reduced representations, holographic embeddings and angle-multiplexed
    volume holography as models of keyed retrieval from a superposed store,
    with CASE-271. An address need not be a location; keyed readout is
    noisy until a clean-up memory makes it exact. An analogy, not evidence
    about records. No status change.
- version: 4
  date: '2026-11-25'
  note: >-
    Joins the work atlas (ADR-149): the hyperarticle atlas v0.3
    states its proposition or uses it as a step, in scope 02. No other
    change.
- version: 5
  date: '2026-12-07'
  note: >-
    Active in the promotion review of 2026-12-07 (ADR-tmp0ao99; the
    curation entry of 2026-12-07 08:56), at the owner's word: "promote the
    652". A manuscript's argument works it in, or it is a premise of
    entries that are, and the review found nothing on the record against
    holding it. It answers QUESTION-038, set Answered in the same change.
role: thesis
warrant: empirical
defeated_if: >-
  A record whose content is stored but not addressable at the level of
  its parts (a transcript, a draft) is found to suppress re-derivation
  and silent redefinition about as well as one whose parts carry codes.
  Or giving addresses to stored content is found not to change how often
  it is built on.
tags:
- design-rationale
- epistemology
date: '2026-10-11'
line: nucleating-argument
works:
- atlas
- from-obstruction-to-reorganization
- organizational-origins-of-misalignment
answers:
- QUESTION-038
rests_on:
- CLAIM-177
summary: >-
  An answer to [QUESTION-038](../questions.d/QUESTION-038.md), proposed by the assistant on 2026-10-11
  and filed at the owner's request. The evidence is in the record
  already: the two shared transcripts persisted throughout, and ideas
  were re-derived inside them anyway. Their moves became citable only
  when the workbench reconstructions gave each turn a label. Two
  exchanges, and the comparison is not controlled, so Proposed.
complements:
- CLAIM-303
- CLAIM-185
---
<!-- inactive-ok-file: CLAIM-1023 CLAIM-1291 CLAIM-1405 — Proposed; cited in the note of 2026-12-02 for what they hold on discoverability, separable guarantees and legibility cost -->
<!-- inactive-ok-file: CLAIM-004 CLAIM-178 CLAIM-185 — Proposed; open, and cited as open: the theses and objections of the nucleating-argument line are under test, not settled -->
<!-- inactive-ok-file: CLAIM-017 — Superseded; cited as the history of a thesis, whose change is the point -->
<!-- inactive-ok-file: ARG-004 — Rejected; cited as an analogy that came back after it was rejected, which is the point -->

# CLAIM-182: Addressability, not storage, anchors

## The claim

Both exchanges that this record reconstructed were stored the whole time,
as shared transcripts (workbench 2026/10/07/011440 and 2026/10/09/025539
give the links). The participants could have scrolled back. They
re-derived instead. The permissiveness objection came back six or more
times as though new ([ADR-032](../decisions.d/ADR-032.md)). The passive/active distinction came back
after the manuscript dropped it ([CLAIM-004](CLAIM-004.md)). The relativity analogy came
back after it was rejected ([ARG-004](../arguments.d/ARG-004.md)). Storage did not stop any of it.

What changed things was giving the content addresses. The reconstructions
labelled every turn, U for the owner and A for the assistant, and filed the
recurring moves under codes. From then on a claim could cite "A125" or
[CLAIM-017](CLAIM-017.md), and a later entry could rest on it, object to it or supersede
it. The transcript's content did not change. Its parts became addressable.

The same holds for a manuscript draft ([CLAIM-178](CLAIM-178.md)). A draft persists,
but its claims cannot be pointed at one by one. Nothing rests on them, so
when a draft drops one, no reference breaks and nothing reports the loss.

So for anchoring ([CLAIM-185](CLAIM-185.md)), the trigger that matters is the one
that gives a thing an address. Persistence is necessary but not enough.

## What it does not say

- It does not say storage is useless. Without the transcripts nothing
  could have been reconstructed. Storage is what makes addressing possible
  later.
- It does not say an address is enough. A code that nothing points at
  anchors nothing. Stable identity and discoverability may matter too
  ([QUESTION-038](../questions.d/QUESTION-038.md)).
- The comparison is not controlled. Re-derivation inside a live exchange
  and citation after reconstruction happened at different times, for
  different reasons.

## Note of 2026-10-29: what holds it back

The comparison is not separated from who was reading. The re-derivations
happened inside live exchanges with collaborators who kept no memory, and
the citations came after reconstruction, from readers with the record open.
No case counts re-derivation of the same stored content before and after its
parts got addresses, which [CASE-183](../cases.d/CASE-183.md)'s inbound references per code could
begin to supply.

## Note of 2026-11-15: keyed retrieval from superposed storage, an analogy

<!-- inactive-ok-file: THEORY-1876 THEORY-1882 CASE-271 — Proposed; the readings and the case of 2026-11-15, cited as analogies, nothing here rests on them -->

CLAIM-182's distinction between keeping content and being able to address it has exact computational and physical models. Three readings of 2026-11-15 give them: Plate's holographic reduced representations ([LIT-2644](../literature.d/LIT-2644.md), [THEORY-1876](../theory.d/THEORY-1876.md)), holographic embeddings ([LIT-2624](../literature.d/LIT-2624.md)) and angle-multiplexed volume holography ([LIT-2618](../literature.d/LIT-2618.md), [THEORY-1882](../theory.d/THEORY-1882.md)). A phase-coded memory is another. In each, many contents are kept superposed in one medium, with nothing spatially separate, and each is still recovered part by part through a key: a cue vector, a relation vector or a reference angle, retrieving by correlation with cross-talk from the rest. The key's selectivity comes from the reader or the medium (dimension, or thickness through Bragg selectivity), not from where the content sits. An address there is a relation between a cue and the stored pattern, not a location. That would sharpen "What it does not say": an address need not be a location.

[CASE-271](../cases.d/CASE-271.md) shows three further things:
- the same association can be retained but unaddressed under one cue and addressed under another;
- readdressing, suppression and deletion look the same at a single query;
- a designed extra query restores what a suppressed readout hid.

HRR adds a qualification. Keyed readout of a superposed store is noisy, and it becomes exact only through a second, content-addressed clean-up memory.

These are models of addressability in a memory. They are not evidence about records or archives, the claim's own domain, and none bears on whether codes suppress re-derivation. No status change.

## Note of 2026-11-18: what holds it back

Rechecked against what moved since the note of 2026-10-29. [CASE-183](../cases.d/CASE-183.md)'s
inbound references per code were counted on 2026-11-06 ([CLAIM-185](CLAIM-185.md)'s note of
that date), and almost every code is cited; that tells an anchor from a kept
structure only among things already coded, and does not count re-derivation
of the same stored content before and after its parts got addresses, which
is the comparison the claim needs. The readings of [LIT-2618](../literature.d/LIT-2618.md), [LIT-2624](../literature.d/LIT-2624.md) and
[LIT-2644](../literature.d/LIT-2644.md) (the note of 2026-11-15) are models of keyed retrieval, not
evidence about records. The before-and-after count is still not made.

## Note of 2026-11-23: a before-and-after count, censored

[CASE-393](../cases.d/CASE-393.md) attempts the count this claim waits on. In the
reconstructions, 21 items were re-derived before they had codes. Four of
them were re-derived again after their codes existed: [TERM-072](../terms.d/TERM-072.md),
[CLAIM-414](CLAIM-414.md), [QUESTION-271](../questions.d/QUESTION-271.md) and [CASE-156](../cases.d/CASE-156.md). None is reported cited.

The count is censored. The reconstructions report a restatement almost
only when it fails ([CLAIM-1056](CLAIM-1056.md)), so silence about an item after its
code may mean either that it was cited or that it did not come up.
Content held under codes was re-derived without them in 20 of the 48
reconstructions. [CLAIM-1023](CLAIM-1023.md) reads that as a failure to discover the
code, which this claim's "Stable identity and discoverability may matter
too" allows. It reads the count as silent on the thesis itself. The
before-and-after comparison the thesis needs still wants a transcript
coded for every restatement. No change of status or title.

## Note of 2026-11-23: what holds it back

Checked [CLAIM-185](CLAIM-185.md)'s note of 2026-11-22 (entrenchment readings, background)
and [QUESTION-271](../questions.d/QUESTION-271.md)'s ([LEAD-077](../leads.d/LEAD-077.md)'s run): neither counts re-derivation before and
after addressing. [CASE-393](../cases.d/CASE-393.md)'s count is censored, since silence after a
code may mean citation or absence ([CLAIM-1056](CLAIM-1056.md)); the comparison still
wants a transcript coded for every restatement.

## Note of 2026-12-02: the exchange "Philosophical Discourse on Care Transfer", A10 §5 and A14

A10 §5 reads this claim as specifying what a duty to keep one's reasons ([CLAIM-1672](CLAIM-1672.md)) requires: "a duty of justificatory stewardship cannot ordinarily be satisfied merely by retaining information somewhere." An engineer who answers that the rationale "can be found somewhere in six months of Slack messages" has "transferred the burden of identifying, interpreting, and contextualizing it to the recipient." A sets out "four increasingly demanding forms of preservation": **Persistence** ("The information has not been destroyed"), **Discoverability** ("The relevant information can be located"), **Addressability** ("Particular decisions and reasons can be referenced reliably") and **Practical intelligibility** ("The collaborator can bring the relevant reasons to bear on their own judgment"). "The last is the normative objective. The others are possible enabling conditions." It ties this claim to [CLAIM-1405](CLAIM-1405.md): "Addressability is a way of reducing the cost that future collaborators must pay to participate in an existing practice."

A14 of the same exchange gives the repair analogy: "A repository may contain every transcript, every draft, and every historical record without enabling a newcomer to recover the relevant inferential relationships. Likewise, software can be open source while remaining exceedingly difficult to understand, maintain, or modify. Open access and effective repairability are separate properties." A calls this "exactly the lesson of CLAIM-182". Open is not repairable, as stored is not anchored.

What it qualifies. A's ladder orders properties that this claim's "What it does not say", [CLAIM-1023](CLAIM-1023.md) and [CLAIM-1291](CLAIM-1291.md) treat as separable: an address can exist that nobody discovers ([CLAIM-1023](CLAIM-1023.md)), and a host can give discoverability without stable identifiers ([CLAIM-1291](CLAIM-1291.md)). The steps need not nest. The ladder is A's and is not evidence for this claim. No change of status or title. The wording of this note is the assistant's (Claude, in this session), reporting A's (ChatGPT's) text; adopting what it reports is the owner's call.
