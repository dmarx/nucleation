---
number: 1451
status: Active
formerly:
- CLAIM-tmpxl7dc
title: 'A grammar revision can make an inert distinction consequential'
statement: >-
  How much a distinction matters to a governed record's machinery can be
  measured as the difference its perturbation makes to the findings the
  record's governing rules produce, Δ_M(R, δ) = d(F_M(R), F_M(R ⊕ δ)); and a
  revision of those rules, M → M′, can make a distinction that produced no
  finding produce one, Δ_M = 0 while Δ_M′ > 0, so that changing the grammar
  is a third kind of intervention beside changing an entry and changing a
  relation, one that changes what can become consequential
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
warrant: empirical
defeated_if: >-
  A showing that every documented change of the record's rules that
  altered its findings did so only by making a distinction expressible that
  could not be written before, so that no expressible but inert
  distinction was ever made consequential; or that the findings difference
  is not a measure of how much a distinction matters to the machinery,
  because the same findings difference arises from perturbations the
  machinery treats alike.
tags:
- design-rationale
- software-engineering
- epistemology
date: '2026-11-26'
line:
- record-as-apparatus
works:
- organizational-origins-of-misalignment
grounds:
- CASE-131
summary: >-
  A25 §§3–4 and §11 of the exchange "Alignment consequences brainstorm"
  (ChatGPT, 2026-11-26), after the owner's "let's circle back to luria and
  how it ties into all of this" (U14). A writes luria's governing knowledge
  and subject knowledge as M and R (luria's README, M; R ⊢ x), measures a
  distinction by the findings difference under M, and reads the
  `corroborates` decision ([ADR-044](../decisions.d/ADR-044.md), [CASE-131](../cases.d/CASE-131.md)) as "a new distinction in how
  changes to evidence ought to become consequential". The argument for the
  existence clause is [ARG-268](../arguments.d/ARG-268.md), which narrows the instance: [ADR-044](../decisions.d/ADR-044.md) made
  a distinction expressible, and [ADR-069](../decisions.d/ADR-069.md) made an expressible one
  consequential. A's measure covers only machine findings; A says whether
  they move attention, decisions or action "is a further empirical
  question". The wording is A's (ChatGPT, in the exchange of 2026-11-26);
  adopting it is the owner's call.
---
<!-- inactive-ok-file: ARG-268 CLAIM-472 CLAIM-181 — Proposed; the argument filed beside this claim, and held claims cited -->
<!-- inactive-ok-file: NOTE-147 NOTE-832 NOTE-1437 LIT-536 LIT-1004 — Skimmed notes and unreached works, cited in the note of 2026-12-02 as the perturbations of the Δ run -->

# CLAIM-1451: A grammar revision can make an inert distinction consequential

## The claim

A25 §4. Let F_M(R) be the findings produced by evaluating record R under
governance regime M, and δ a controlled perturbation of the record:

  Δ_M(R, δ) = d(F_M(R), F_M(R ⊕ δ)),

where d "could initially be something as simple as the symmetric difference between
the sets of findings produced". This "measures how much a distinction in the
record matters to the currently implemented governance mechanisms". Since M
can change, one can have Δ_M(R, δ) = 0 while Δ_M′(R, δ) > 0: "A distinction
that was previously mechanically inconsequential becomes mechanically
consequential through the development of the apparatus."

A's three experimental objects:

| Intervention | What it investigates |
|---|---|
| Change an entry | The consequences of subject-level revision |
| Change a relation | The consequences of reorganizing dependencies |
| Change the grammar | The consequences of changing what can become consequential |

## The research programme A builds on it

A25 §11 widens the measure into a profile and an envelope, which the claim
does not assert:

- a record as L = (R, M, Π, A): represented knowledge, governing grammar,
  repertoire of operations and projections, and the organization of
  authority through which findings acquire practical standing;
- a consequentiality profile C_L(δ) = (C_finding, C_attention,
  C_decision, C_action), whether δ produces a finding, receives attention,
  changes a decision, or modifies later activity;
- a developmental envelope Reach_{B,T}(L), the record organizations
  constructible within a declared budget and horizon, and the potential
  consequentiality of δ as the set of its profiles over that envelope.

Only the first component is machine-detectable; A25 §11: "For the human and
organizational parts, we would need observations of actual participation,
adjudication and activity." [LEAD-300](../leads.d/LEAD-300.md) measures the first.

## Its instance

A25 §3 reads [CASE-131](../cases.d/CASE-131.md) and [ADR-044](../decisions.d/ADR-044.md) as the instance: before
`corroborates`, a claim filed with `supports` had its converse written as
`rests_on`, so the grammar asserted an inference nobody made; after it,
retiring a corroborating claim lowers support without breaking the
argument. [ARG-268](../arguments.d/ARG-268.md) finds that this shows a distinction becoming
expressible, and supplies an instance of the stronger thing from [ADR-069](../decisions.d/ADR-069.md).

## What it does not say

- That a findings difference is a measure of epistemic importance. A25:
  "The formalization above measures only machine-detectable consequences."
- That a grammar should make every distinction consequential. A25 §14:
  "Some distinctions should be ignored", and §10 warns that every
  configuration "makes some activities easier, some distinctions more
  visible", which is [CLAIM-181](CLAIM-181.md) and [CLAIM-472](CLAIM-472.md)'s point.

## Note of 2026-12-02: the exchange "Branch · Branch · Propose Executive Summaries", A67 §11.9.3 to §11.11, with the Δ for [ADR-069](../decisions.d/ADR-069.md) run

**Expressible is not consequential.** A67 §11.9.3: "The corroboration case
establishes that a missing relationship became appropriately expressible
… However, establishing a particular change in validation sensitivity
requires specifying and comparing the relevant outputs. … We must
distinguish expressive, computational and governing consequences." It
then offers [ADR-069](../decisions.d/ADR-069.md) as "a more direct example of mechanically
consequential differentiation", with a truth table (A67 §11.10.5) that
matches [ADR-069](../decisions.d/ADR-069.md), and its Proposition 11.2: "An existing substantive
distinction can become newly consequential to a record's implemented
governance when the organization acquires an executable condition
relating that distinction to detectable findings." This is [ARG-268](../arguments.d/ARG-268.md)'s
narrowing, reached independently; A adds nothing to it but the table. No
one had computed the Δ, so it was run here.

### The run

M′ is luria.yaml as it stands; M is the same file without [ADR-069](../decisions.d/ADR-069.md)'s three
patterns and their `fail_on` lines (the clone's history starts at
2026-11-19, so the file of 2026-11-01 is not in it; [ADR-069](../decisions.d/ADR-069.md) says those
lines are the whole decision). Because M′ = M plus three patterns,
F_M′(X) = F_M(X) ∪ P(X) for any record X, where P is the patterns'
matches, so Δ_M′(R, δ) − Δ_M(R, δ) = |P(R ⊕ δ) △ P(R)| for every δ.
The rest of M is the same on both sides and cancels; Δ_M itself was not
computed (a full lint is minutes a run, [ADR-054](../decisions.d/ADR-054.md)).

Two checks. With luria's own engine (`pattern_rules.reported()`, luria
1.13.0) on copies of the tree at the filing branch's head:

| Record | Under M′ | Under M |
|---|---|---|
| R | no match of any `report: true` pattern | none |
| R with [NOTE-1437](../notes.d/NOTE-1437.md) and [NOTE-832](../notes.d/NOTE-832.md) set Skimmed → Read | ([NOTE-1437](../notes.d/NOTE-1437.md), [LIT-536](../literature.d/LIT-536.md)) `read_but_unfetched`; ([NOTE-832](../notes.d/NOTE-832.md), [LIT-1004](../literature.d/LIT-1004.md)) `read_but_unreached` | none |
| R with [LIT-022](../literature.d/LIT-022.md) set Active → Deferred | ([NOTE-001](../notes.d/NOTE-001.md), [LIT-022](../literature.d/LIT-022.md)) `read_but_unreviewed` | none |

And over the history this clone holds (`delta_history.py`, below: the
newest first-parent commit of each day, read from git without a
checkout), for the 13 days from 2026-11-19 to 2026-12-02:

- **On R, Δ = 0 every day.** |P(R)| = 0 at every sampled commit: the rule
  has never fired on the record, as [ADR-069](../decisions.d/ADR-069.md) said of 2026-11-01. Its whole
  effect is on perturbations, so no history of findings would show it.
- **NOTE-side perturbations: 11, every day.** The notes not Read whose
  work is Unavailable (4), Unfetched (4) or Deferred (3), each set to
  Read: Δ_M′ − Δ_M = 1 each. They are the same eleven skims [ADR-069](../decisions.d/ADR-069.md)
  counted on 2026-11-01 ([NOTE-147](../notes.d/NOTE-147.md), -179, -335, -457, -734, -823, -832,
  -1355, -1375, -1382, -1437); none carries `superseded_by`, which a Read
  note may not.
- **LIT-side perturbations: 1,993 on 2026-11-19, 2,210 at head.** Each work
  with a Read note, set to one of the three statuses: Δ_M′ − Δ_M = 1 each
  (no work has two Read notes).
- **Controls, Δ_M′ − Δ_M = 0:** at head, 212 notes on reached works set to
  Read, and 174 reached works with no Read note set to an unreached
  status.

Pairings at head (note status / LIT status): Read with Active 2,159,
Proposed 32, Rejected 15, Superseded 4; Skimmed with Active 172, Deferred
3, Unavailable 4, Unfetched 4; Superseded with Active 40.

### What it shows

- CLAIM-1451's stronger clause holds on the record's own data, for the
  findings the distinction itself produces: for 2,221 single-entry
  perturbations expressible under both rule sets, Δ_M′ exceeds Δ_M by
  exactly one finding, the Read/unreached pairing, which M never reports;
  for the controls the two agree. Δ_M is not shown to be 0 for these
  perturbations: the eleven notes are each cited by 1 to 10 other files,
  and a note moving into force can change reference findings, equally
  under M and M′. This is the domain-fixed kind of revision [ARG-268](../arguments.d/ARG-268.md)
  separates from [CASE-131](../cases.d/CASE-131.md)'s domain-enlarging kind, and the two should be
  reported apart.
- The rule is a negative control for "more findings": on R it produced
  none, so its value is invisible to a count of findings over time.
  That is A67 §11.11.3's point, "The number of findings is not
  independently an appropriate optimization criterion", in the record's
  own case.
- Only C_f of A's profile ([CLAIM-523](CLAIM-523.md)'s note of today) is measured. Whether
  a finding would be attended to, decided on and acted on is not.
- It is step 4 of [LEAD-300](../leads.d/LEAD-300.md) for one rule. [LEAD-300](../leads.d/LEAD-300.md) is left Open: other
  rules and the full lint are not run.

### Script

`delta_history.py`, run with `python3 -I delta_history.py <tree>`
(PyYAML; about 95 s):

```python
"""The delta for ADR-069 over the record's own history.

Usage: python3 -I delta_history.py <tree>

For each commit sampled from the tree's history (the last commit of each day
on the first-parent line, and HEAD), read every NOTE's status, paper and
superseded_by, and every LIT's status, straight from git (no checkout), and
compute:

  P(R)       the matches of ADR-069's three patterns: a NOTE with status Read
             whose paper is a LIT with status Unavailable, Unfetched or
             Deferred. M' = M + these three patterns and nothing else, so
             F_M'(X) = F_M(X) + P(X) for every record X, and
             Delta_M'(R, d) - Delta_M(R, d) = |P(R+d) symdiff P(R)|.
  D_note(R)  the single-entry perturbations that ADR-069 makes consequential
             on the NOTE side: a NOTE not Read, on an unreached LIT, set to
             Read. Each has |P(R+d) symdiff P(R)| = 1.
  D_lit(R)   on the LIT side: a LIT not unreached, with k >= 1 Read notes, set
             to one of the three statuses. Each has |P symdiff| = k.
  controls   perturbations of the same form that the rule treats alike: a
             NOTE on a reached LIT set to Read (|P symdiff| = 0), and a LIT with
             no Read note set to an unreached status (0).

Delta_M of each perturbation, the findings the rest of the grammar gives,
is checked only where the grammar can see it: a Read note may not carry
superseded_by (NOTE's forbidden_when), so those are counted apart.
"""
import collections
import re
import subprocess
import sys

import yaml

CODE = re.compile(r"\bLIT-\d+\b")
UNREACHED = ("Unavailable", "Unfetched", "Deferred")
TREE = sys.argv[1]


def git(*args, inp=None):
    return subprocess.run(["git", "-C", TREE, *args], input=inp,
                          capture_output=True, check=True).stdout


def frontmatter(text):
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    try:
        return yaml.safe_load(text[3:end]) or {}
    except yaml.YAMLError:
        return {}


def load(commit):
    """{code: fm} for NOTE and LIT at a commit, via one cat-file batch."""
    names = git("ls-tree", "-r", "--name-only", commit, "--",
                "record/notes.d", "record/literature.d").decode().split("\n")
    names = [n for n in names if n.endswith(".md") and "/_" not in n
             and n.rsplit("/", 1)[1][:4] in ("NOTE", "LIT-")]
    batch = "".join(f"{commit}:{n}\n" for n in names).encode()
    raw = git("cat-file", "--batch", inp=batch)
    out, i = {}, 0
    for n in names:
        nl = raw.index(b"\n", i)
        size = int(raw[i:nl].split()[2])
        body = raw[nl + 1: nl + 1 + size].decode("utf-8", "replace")
        i = nl + 1 + size + 1
        out[n.rsplit("/", 1)[1][:-3]] = frontmatter(body)
    notes = {c: fm for c, fm in out.items() if c.startswith("NOTE")}
    lits = {c: fm for c, fm in out.items() if c.startswith("LIT")}
    return notes, lits


def measure(notes, lits):
    lit_status = {c: fm.get("status") for c, fm in lits.items()}
    pairs = collections.Counter()
    P, d_note, d_note_sup, ctrl_note = [], [], [], 0
    read_on = collections.Counter()
    for c, fm in notes.items():
        paper, st = fm.get("paper"), fm.get("status")
        if isinstance(paper, list):
            paper = paper[0] if paper else None
        if isinstance(paper, str):        # luria reads the code out of a
            m = CODE.search(paper)        # value with prose after it
            paper = m.group(0) if m else None
        ls = lit_status.get(paper)
        pairs[(st, ls)] += 1
        if st == "Read":
            read_on[paper] += 1
            if ls in UNREACHED:
                P.append((c, paper, ls))
        elif ls in UNREACHED:
            (d_note_sup if fm.get("superseded_by") else d_note).append(c)
        elif ls is not None:
            ctrl_note += 1
    d_lit = {l: k for l, k in read_on.items()
             if k and lit_status.get(l) not in UNREACHED and l in lit_status}
    ctrl_lit = sum(1 for l, s in lit_status.items()
                   if s not in UNREACHED and not read_on.get(l))
    return dict(P=P, pairs=pairs, d_note=d_note, d_note_sup=d_note_sup,
                ctrl_note=ctrl_note, d_lit=d_lit, ctrl_lit=ctrl_lit,
                n_notes=len(notes), n_lits=len(lits))


def samples():
    log = git("log", "--first-parent", "--format=%H %cs", "HEAD").decode()
    by_day = {}
    for line in log.strip().split("\n"):
        h, day = line.split()
        by_day.setdefault(day, h)        # newest commit of each day
    return sorted(by_day.items())


def main():
    rows = []
    for day, h in samples():
        m = measure(*load(h))
        rows.append((day, h[:9], m))
        print(f"{day} {h[:9]} notes={m['n_notes']} lits={m['n_lits']} "
              f"|P(R)|={len(m['P'])} |D_note|={len(m['d_note'])} "
              f"(+{len(m['d_note_sup'])} superseded) "
              f"|D_lit|={len(m['d_lit'])} (sum k={sum(m['d_lit'].values())}) "
              f"ctrl_note={m['ctrl_note']} ctrl_lit={m['ctrl_lit']}")
    day, h, m = rows[-1]
    print("\nHEAD pairings (note status, LIT status): count")
    for (ns, ls), n in sorted(m["pairs"].items(), key=lambda x: (str(x[0][0]), str(x[0][1]))):
        print(f"  {ns} / {ls}: {n}")
    print("\nHEAD P(R):", m["P"])
    print("HEAD D_note:", sorted(m["d_note"]))
    print("HEAD D_note with superseded_by:", sorted(m["d_note_sup"]))
    top = sorted(m["d_lit"].items(), key=lambda x: -x[1])[:5]
    print("HEAD D_lit, largest k:", top)
    print("HEAD D_lit k distribution:",
          sorted(collections.Counter(m["d_lit"].values()).items()))


if __name__ == "__main__":
    main()
```

The engine check ran `luria.pattern_rules.reported()` with `LURIA_ROOT`
set to a copy made by `git archive HEAD luria.yaml record`, perturbed with
`sed` on the `status:` line, and for M with the three `read_but_*`
declarations and `fail_on` lines removed from the copy's luria.yaml.

The wording is the assistant's (Claude, in this session); adopting it is
the owner's call.

## Note of 2026-12-04: the synthesis on the governance of becoming, and its two turns on configuration and inductive priors

A applies this measure to a configuration change. The change's effect is
Δχ = χ_(g′) − χ_g, and a discrepancy with χ_g = 0 and χ_(g′) > 0 becomes
mechanically visible. A adds that a finding is not a correction. The
study is [LEAD-353](../leads.d/LEAD-353.md).
