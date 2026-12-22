---
status: Active
title: 'A reading bears on a claim through a THEORY per finding, or through an ARG when the bearing needs another premise'
version: 2
history:
- version: 2
  date: '2026-12-22'
  note: >-
    Accepted at the owner's word of 2026-12-22, "Accept and implement".
    Point 2 is revised: a THEORY's reading is the NOTE on its source,
    derived through the LIT, so it gets no field. Two rows of the sample
    are corrected on a closer reading. Point 6 now records what was done.
tags:
- record
- schema
date: '2026-12-22'
summary: >-
  At the owner's word of 2026-12-22. A bearing whose consequence for a
  claim is to be read structurally is first made addressable. The passage
  it rests on is filed as its own item, a THEORY of the work's finding,
  grounded in the reading (NOTE -> THEORY -> CLAIM). Where the finding
  bears on the claim with nothing added, the edge sits on that THEORY:
  `corroborates`, `objects_to` or `bounds`. Where it bears only with
  another premise (an analogy, a move across scale or domain, a model's
  assumption), the bearing is an ARG, whose value is that it takes
  several inputs. A THEORY's reading is the NOTE on its source, through
  the LIT, so no field is added. Accepted; the filing brief (v8) and the
  read-and-file skill apply it, and the bearings without an edge are left
  to a sweep by readers.
---
<!-- pattern-ok-file: retired-citations ADR-tmpobjth, ADR-tmpassmt, ADR-200, CLAIM-806, CLAIM-796, CLAIM-013, ARG-312, ARG-184, CLAIM-1076, THEORY-1663, THEORY-2181, THEORY-250 — Proposed or Rejected; the decisions this one builds on and the cases it was tried on -->

# ADR-tmpfindg: A reading bears on a claim through a THEORY per finding, or through an ARG when the bearing needs another premise

## Context

A reading records each of its bearings as a bullet in its NOTE's "Bearing on the record". Since [ADR-tmpassmt](ADR-tmpassmt.md) the NOTE's `bears_on` names the entry each bullet leads with. Since [ADR-tmpobjth](ADR-tmpobjth.md) a THEORY can `objects_to` a claim. But a bullet is not an item. Nothing can cite it, reply to it or count it. Its verdict on the claim reaches the record's structure only if some THEORY of the work happens to carry the matching edge.

The owner, on 2026-12-22, set out two ways to give it structure:

> "If we want NOTE-A.SNIPPET-1 to be read as having a consequence on CLAIM-B, the way to use an ARG to structure this would be to first move the snippet into its own item so it can be addressed directly, call it NOTE-A -[:supports]-> THEORY-C (snippet-1 promoted). Then we could do ARG-D, which applies THEORY-C to CLAIM-B, concludes with CLAIM-E, which objects to CLAIM-B. ... The alternative I was proposing was something closer to NOTE-A -[:supports]-> THEORY-C -[:opposes]- CLAIM-B. I'm not convinced that intermediate object should be a THEORY, but it reasonably could be."

And: "what makes ARGs useful is less that they can be used as intermediate objects, but that they can take multiple inputs."

**The record as it stands (staging, 2026-12-22).**
- **Several THEORYs per work is already usual.** Of the 2,485 works with a THEORY, 531 have more than one, and one has 8.
- **A NOTE does not name the THEORYs filed from it, and need not.** The two share a `source` LIT, and only 2 LITs have more than one reading that is not Superseded, so the LIT names the reading.
- **Most verdicts never reach an edge.** About 1,260 bearing bullets lead with a CLAIM. Sorted roughly by keyword:

| Bearing | THEORY with an edge to the claim | THEORY, no edge | No THEORY |
|---|---|---|---|
| supports | 232 | 240 | 19 |
| objects | 6 | 71 | 5 |
| qualifies | 9 | 95 | 0 |

## Decision

1. **The item is a THEORY of the finding.** The passage a structural bearing rests on is filed as a THEORY of its own, stating what the work finds, attributed to its authors. That is what [ADR-061](ADR-061.md) says a THEORY is: "a claim about what a source says". It is not a new scheme. A work gets one THEORY per finding that bears on the record, not one for "the work's central account". A bearing whose finding is already an existing THEORY's statement uses that THEORY.
2. **The THEORY's reading is derived, not stored.** The owner's NOTE-A → THEORY-C arrow already exists, through the LIT: the THEORY's `source` is the NOTE's `paper`. Of 2,696 THEORYs, 2,170 have exactly one live reading of their source; the rest are THEORYs of several works, or of works with no reading filed. Only 2 LITs have two live readings. Storing `grounds: NOTE` would be a hand-kept copy of that join, and would drift ([DP-003](../../docs/design-principles.md#dp-3)). Version 1 proposed the field; it is dropped.
3. **One input: an edge on the THEORY.** Where the finding bears on the claim with nothing added, the THEORY carries the verdict:
   - `corroborates` when it tells for the claim;
   - `objects_to` when it tells against it ([ADR-tmpobjth](ADR-tmpobjth.md));
   - `bounds` when it marks a limit the claim's text cites ([ADR-094](ADR-094.md)).
4. **More than one input: an ARG.** Where the finding bears on the claim only together with another premise, the bearing is an ARG with that premise named. Such premises include:
   - an analogy, as in a work on persons applied to organizations;
   - a move across scale or domain;
   - a model's assumption;
   - another claim of the record's own.

   The ARG concludes the claim, or a claim that `objects_to` it. Its status is the verdict on the inference ([ADR-061](ADR-061.md)). It does not put an edge on the THEORY: the inference is the record's, and an edge on the THEORY would credit the authors with it.
5. **No structure for what bears on nothing.** A parallel, a mapping or a test "not as evidence for or against" stays prose. It goes in the THEORY's Parallels where it is worth keeping ([ADR-200](ADR-200.md)), or nowhere. "None" gets no bullet ([ADR-tmpassmt](ADR-tmpassmt.md), point 6).
6. **Applied now.** The file-reading brief (v8) and the read-and-file skill ask for a THEORY per finding and apply points 3 to 5. Bearings already written are sorted by a sweep of readers, objections first, each into points 1, 3, 4 or 5. A bullet's words do not say its route.

## Tried on a sample

Eight of the 71 bullets the keyword sort calls objections with no edge were read beside their THEORY and the claim:

| NOTE → claim | What the bullet says | Route |
|---|---|---|
| [NOTE-2267](../notes.d/NOTE-2267.md) → [CLAIM-796](../claims.d/CLAIM-796.md) | Evidence for [CLAIM-806](../claims.d/CLAIM-806.md)'s objection to [CLAIM-796](../claims.d/CLAIM-796.md) | Point 3, on the objector: [THEORY-2181](../theory.d/THEORY-2181.md) grounds [CLAIM-806](../claims.d/CLAIM-806.md) through [ARG-184](../arguments.d/ARG-184.md). Already structured. |
| [NOTE-2493](../notes.d/NOTE-2493.md) → [CLAIM-1076](../claims.d/CLAIM-1076.md) | The claim cited the study, from its abstract, as showing what the full text does not | Point 4: [ARG-312](../arguments.d/ARG-312.md), Rejected, already says why. The claim's body already carries it. |
| [NOTE-1760](../notes.d/NOTE-1760.md) → [CLAIM-621](../claims.d/CLAIM-621.md) | Value projection is a direct instance (result 8, "boundary objects") | Point 3, on the existing THEORY. [THEORY-1663](../theory.d/THEORY-1663.md)'s statement already holds projection, the fifth disconnect, so it now `corroborates` [CLAIM-621](../claims.d/CLAIM-621.md), and the copied dated note comes off the claim. Version 1 of this decision called it a new finding, without having read the statement. |
| [NOTE-813](../notes.d/NOTE-813.md) → [CLAIM-013](../claims.d/CLAIM-013.md) | Qualifies the claim, as [CLAIM-097](../claims.d/CLAIM-097.md) does | Unsettled. [CLAIM-097](../claims.d/CLAIM-097.md) `objects_to` [CLAIM-013](../claims.d/CLAIM-013.md) for the same qualification, which would make [THEORY-250](../theory.d/THEORY-250.md)'s edge `objects_to`. But the claim was since narrowed to concede "interactive relations", which may already absorb Fu et al. Left for the sweep. Version 1 said `bounds`, which is for a limit the claim itself states. |
| [NOTE-1717](../notes.d/NOTE-1717.md) → [CLAIM-266](../claims.d/CLAIM-266.md) | Consistent "by analogy only" | Point 5, or point 4 if anyone leans on it. |
| [NOTE-2174](../notes.d/NOTE-2174.md) → [CLAIM-596](../claims.d/CLAIM-596.md) | An analogy | Point 5. |
| [NOTE-2037](../notes.d/NOTE-2037.md) → [CLAIM-732](../claims.d/CLAIM-732.md) | "Related, not filed as a relation": a mapping onto stages | Point 5. |
| [NOTE-1867](../notes.d/NOTE-1867.md) → [CLAIM-664](../claims.d/CLAIM-664.md) | An external test, "not as evidence for or against" | Point 5. |

None of the eight is a direct objection lacking its edge. The keyword sort put "against", "objects" and "contradicts" in a bullet's text for a direct objection. In this sample, those words came instead from:
- naming another claim's objection;
- phrases such as "evidence for or against";
- the claim's own subject.

Two of the eight were already structured, through an ARG. One needed only an edge on the existing THEORY, which is now written. One is unsettled, and four need nothing. Two of version 1's eight calls were wrong on a closer reading, which is the case for readers. So the counts in the table above overstate what a sweep would find. A sweep needs readers: the bullet's words do not say its route.

## Alternatives considered

- **A new scheme for the passage**, between NOTE and THEORY. Rejected for now. A THEORY of a finding is already what [ADR-061](ADR-061.md) calls a THEORY, and 531 works already have several. A new scheme would split one kind of claim across two. This is revisited if THEORYs of findings turn out to need fields that accounts do not, or the reverse.
- **The ARG route for every bearing**: THEORY → ARG → a claim that objects. Kept for bearings with more than one input. For a finding that bears alone it adds two items to carry one edge, the "bit convoluted" path the owner described.
- **Edges straight from the NOTE** (`corroborates` or `objects_to` from a reading). Rejected. The NOTE is the reading, not a statement of what the work finds. One NOTE bears on many entries with different verdicts. And a verdict on the NOTE cannot be answered without answering the whole reading.

## Consequences

- A verdict on a claim is something that can be cited and replied to: the THEORY, or the ARG.

- Works gain THEORYs: one per finding that bears on the record, where no existing THEORY's statement already holds it.
- The prose verdicts already written are not converted by this decision. Sorting them takes readers.
