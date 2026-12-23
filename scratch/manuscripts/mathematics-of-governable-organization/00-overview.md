<!-- scratch/manuscripts/mathematics-of-governable-organization/00-overview.md -->

# The Mathematics of Governable Organization

## Compatibility, Representation, Capability, and Development

*A formal companion to a research program on how organized agency comes to be and can be governed. It surveys, area by area, the exact results the program's record holds, states each as the record states it, with its standing and the status of its proof, and keeps each apart from the readings other works give it. Where the record holds no proof, this text says so and supplies none.*

## Abstract

A research program about organizations, institutions and artificial agents has, over its course, accumulated several hundred formal results: small theorems, constructions, counterexamples and bounds, each filed in a public record with a note of how it is warranted and how far the record accepts it. Most were produced to settle a step in an argument about something else: whether a firm's authority structure is more than its control mechanisms, whether a meme is a replicator, whether a dependence is exploitative. This monograph collects a selection of them at their own level of abstraction, in ten areas: compatibility geometry, resource composition, observation and representation, dynamical individuation, capability dynamics, reorganization geometry, delegation, temporal governance, reflexive evaluation, and transmission and memory. In each area it states the results in the record's own words, says for each whether the record holds it in force or only proposes it, whether its warrant is a demonstration, an observation or an interpretation, and whether a proof is written out, checked by computation, granted as classical, or absent. It then says where the result's mechanism interpretation, empirical hypothesis and normative implication are argued, without arguing them.

Three conclusions emerge. First, the record's formal results are overwhelmingly *separations*: demonstrations that two properties a reader would be tempted to identify can come apart (feasible and reachable, consistent and accurate, stable and viable, forgetting the start and degrading, compatible and reach-equivalent). Few are new mathematics; many are classical results restated, and the record says so. Their value lies in bounding what the program's interpretive claims may infer. Second, many of the record's demonstrated entries carry their interpretation inside the statement or the defeat condition, so the separation of a result from its readings, proposed for this companion by ChatGPT and on the record only as a proposal (CLAIM-1830, Proposed), is not yet the record's practice, though its earlier rule of filing general results apart from the lines that borrow them is a partial form of it. Third, the companion's distinctive task, correspondence results relating the formalisms of different areas, is mostly undone. Several correspondences are stated inside single entries; several tempting ones have been tested and declined by the record's own accounts; and the line's account calls the whole "eighteen parts, sparsely linked" (SYNTHESIS-088, Proposed). The last chapter collects the correspondences that hold, the ones that were declined and why, and a short list of candidate correspondences this draft proposes in its own voice, each with the counterexample that marks where it fails.

## Introduction

### What a formal companion is for

The program this monograph serves was factored by ChatGPT, at the owner's request, into fourteen works with a formal companion beside them, subtitled "Compatibility, Representation, Capability, and Development". ChatGPT described the companion as "neither subordinate to nor exclusively owned by any one manuscript" (WORK-030, quoting ChatGPT). The point of a companion of this kind is that a mathematical result can serve several arguments only if it carries none of them with it. A theorem about when a coarse description preserves a judgment is used, in the program's other works, to argue that an institution's success need not preserve its members' claims, that a memory schema can be adequate now and inadequate later, and that legibility has a positive job to do in an organization; a reader who rejects any of those arguments should not thereby be asked to reject the theorem, and a reader who accepts the theorem should not thereby be thought to have accepted any of them.

The record that holds these results already distinguishes, entry by entry, how a claim is warranted from whether the record accepts it. A claim's *warrant* is demonstrated (it "follows from stated premises, definitions or a construction" and "licenses the conclusion under its assumptions"), empirical ("supported by observation or experiment, scoped to the evidence") or interpretive ("supported by conceptual argument, analogy or synthesis, settled neither way") (ADR-043). Its *status* is the record's credence: Active, Proposed, and the retired standings. The two are orthogonal: "`Proposed` with `demonstrated` is coherent: the proof holds and its interpretation is disputed" (ADR-043). A further field, *role*, records the claim's voice in the argument: a thesis, a counter, or *granted*, which the record uses for results it holds because they are elementary or classical and not its own discovery. This monograph reports all three for every result it states, because the firmness of each step matters to what other works may build on it.

### The ten areas

The ten areas are ChatGPT's, as the work's own summary records them (WORK-030). The prospectus that described them was pasted into a conversation and is not preserved; this text reconstructs each area's scope from the results the record holds that fall under it. The selection of results is a first pass, made for this companion's outline from the load-bearing members of the record's formal-apparatus line, which holds 388 claims, 239 of them in force, as of its last build; it is not a census of the line, and it is not a membership pass. A reader looking for a result not stated here should consult the line itself.

The areas, and the question each answers, are these.

1. **Compatibility geometry** (chapter 2): when local descriptions or demands can be combined into a global one, and what obstructs the combination.
2. **Resource composition** (chapter 3): how budgets compose along a process, and what follows for which configurations count as "the same within budget".
3. **Observation and representation** (chapter 4): what a coarse description keeps, for whom, and what it can never show.
4. **Dynamical individuation** (chapter 5): when a persisting organization can be told apart from its products, from an imitation maintained from outside, and from a lineage.
5. **Capability dynamics** (chapter 6): what a capability is, and why reachability, cost and reliability are separate measures of it.
6. **Reorganization geometry** (chapter 7): the cost of moving between organizations, as distinct from the cost of holding one.
7. **Delegation** (chapter 8): what follows when authority is granted and re-granted, and when a negotiation has a potential.
8. **Temporal governance** (chapter 9): how time scales separate, what slowness means, and how small errors compound.
9. **Reflexive evaluation** (chapter 10): what happens when the evaluated system shapes its own evaluation.
10. **Transmission and memory** (chapter 11): what a chain of copies keeps, and why convergence is not preservation.

Chapter 1 states the method, and chapter 12 the correspondences between areas, with the list of joins this draft makes.

### The thesis of this monograph

The companion has no thesis of its own in the substantive sense; it is a collection. But the collection, read whole, supports a claim about the kind of mathematics the program has produced, and this monograph argues for it. The claim is the drafter's and is offered as a reading of the collection, not as a result:

> The program's formal results are, almost without exception, existence results for separations and exact criteria for small cases. Their job in the program is to stop inferences: to show that something an argument would like to read off an observation (a good score, a stable regime, a quiet perspective, a converged chain, an absence of disagreement) does not follow from it. They rarely establish what does follow. And the correspondences that would make them one theory are not yet results.

Each chapter bears this out area by area, and chapter 12 states it as a finding about the collection with the counts that support it.

### How to read the standings

Every result is introduced with a line of the form:

> *CLAIM-NNN. Active; demonstrated; thesis. A's proposal, the construction the filer's. Proof: written in the entry; checked numerically.*

- **Status.** *Active* means the record holds the claim in force; *Proposed* means it is filed and not adopted. *Current* is the standing of an account (a SYNTHESIS) the record has accepted. For THEORY entries (readings of outside work), *Active* means the reading is confirmed as an account of the work, not that the work is right.
- **Warrant.** As in ADR-043, above. A demonstrated warrant is the record's assessment that a derivation or construction exists; it is not independent verification, a point the record holds only as a proposal (CLAIM-1723, Proposed), and that this monograph keeps in view.
- **Role.** *Thesis*, *counter* (a result filed against another claim) or *granted* (held because elementary or classical).
- **Voice.** Who proposed the result. "A" is ChatGPT, in the exchanges the owner pasted or shared; "the filer" or "the record's assistant" is Claude, filing in a session of its own; "the owner" is the program's author. The record keeps these apart in every entry, and so does this text.
- **Proof.** One of: *written in the entry* (the entry gives a derivation, restated or summarized here); *checked by computation* (the entry reports enumeration, linear programming or simulation); *classical, granted* (the entry names a known theorem and does not prove it); *a construction run* (an executed model, whose result holds for the model); or *no proof in the entry*.

## A note on method and limits

**How this was made.** The record, and the results in it, were developed in conversation between the program's owner and two AI assistants, ChatGPT and Claude, both of which also study the record they contribute to. Most of the results surveyed here were proposed by ChatGPT ("A") in exchanges the owner pasted into the record, and were then checked, sharpened, narrowed or corrected by Claude when filing them; a substantial minority are Claude's own propositions, filed "at the owner's invitation to contribute"; a few are the owner's. This monograph was drafted by a further Claude session, from an outline that selected the results and from the entries themselves, without a further workshop of the outline (the owner's direction of 2026-12-23). The drafter's additions, chiefly the framing just stated and the candidate correspondences in chapter 12, are marked as the drafter's where they occur.

**What is a model.** Nearly every result here is about a stipulated mathematical object: a graph of contexts with offsets and tolerances, a three-state configuration space, a linear system, a four-sensor network, a Markov chain. A demonstrated result shows what holds in such an object. Where the record reads it as a statement about organizations, institutions or learners, that reading is a mechanism interpretation or an empirical hypothesis, and is argued elsewhere; this monograph names where and does not argue it. The record's entries say the same of themselves repeatedly, in sections titled "What it does not say", and this text quotes them where a paraphrase would move the scope.

**What is not shown.** That any organization instantiates any of these structures. That the selection is complete. That a result marked demonstrated has been recomputed by anyone other than its filer, except where the entry says it has. That the four-object discipline the outline adopts as its arrangement is the record's practice: it is a proposal (CLAIM-1830, Proposed), and this draft uses it on trial.

**Two absences in the sources.** The prospectus in which ChatGPT proposed the companion and its ten areas is not preserved; what survives is the work's summary (WORK-030), the decision that added the work (ADR-169), a curation entry, and the method claim (CLAIM-1830). And ChatGPT's draft summary of the formal-apparatus line ("Executive summary 12" of an exchange in which it proposed summaries for twenty lines) is quoted in this work's outline but not saved in the repository; where this text quotes it, it quotes the outline's transcription and says so.

## Plan of the work

- `01-results-held-apart.md`: the method, its standing, the record's partial practice of it, and the entries that would have to be split.
- `02-compatibility-geometry.md` to `11-transmission-and-memory.md`: the ten areas.
- `12-correspondences.md`: correspondences between areas, stated, declined and candidate; what the collection shows; and the joins this draft makes.
