---
number: 32
status: Active
title: Give documents a short label
short_label: "Write short labels"
slug: short-labels
summary: naming each document in 24 characters or fewer, for its dot in the graph
revision: 4
date: '2026-12-29'
preface:
- SEC-008
purpose: Give each document on a worksheet the short name a graph node shows, so
  a reader can tell it from the documents drawn around it.
---

# BRIEF-032: Give documents a short label

## Parameters

- `{SHEET}`: the worksheet. Each document has a heading with its code, then its
  title, statement and summary, and the documents it is linked to. A label
  already given is in square brackets after the code. After each linked document
  is how it is linked: `grounds` means it grounds this document, `its grounds`
  that this document grounds it.
- `{OUT}`: the file to write your labels to.
- `{TREE}`: the record's working tree, read-only.
- `{FINDINGS}`: the file to write your report to.

## The brief

A document's page on the site draws it among up to ten documents it is linked
to ([ADR-tmpoi811](../decisions.d/ADR-tmpoi811.md)). Each is a dot with a label under it, and the label is all a reader sees
without pointing at it. The dot's colour says its kind (claim, question, case,
paper), so a label need not. Give every document on the sheet a label.

**What a label must do**

1. **Tell it from its neighbours.** Read the linked documents first. Name what
   this one adds. An objection and the claim it answers, or an argument and its
   conclusion, sit side by side: their labels must not read as the same thing.
2. **Say its subject on its own.** The same document is also drawn beside others
   that share none of that context. "The confirming direction fails" could be
   about anything; "Locked-in loops untestable" could not.
3. **Use the name a reader of the field would**, where there is one ("Frege-Geach
   problem", "Discursive dilemma"). Do not coin a term or an acronym. Take a name
   only from the sheet, the document or a close reading of it.
4. **Not mislead.** A label is too short to be the claim, but it may not suggest
   the opposite, nor drop a "not" the claim turns on. A hedge ("may", "in part",
   "tends to") can go: the title keeps it.
5. **Not assert what the record has retired.** The graph does not show status. A
   document whose status is Rejected or Superseded gets the name of its idea, a
   noun phrase. A duplicate is named as one: "Marionette case (dup)".

**Form**

- **24 characters at most, counting spaces.** Use fewer when nothing is lost; do
  not drop the subject to get there.
- **If the title is already 24 characters or fewer and keeps these rules, use the
  title.** Most terms and many papers are like this.
- Sentence case, no full stop, no document code. A title in lower case, as a
  TERM's is, gets a capital. A question may end in "?".
- Abbreviate AI, LM, LLM, RL, US, what the document's own title abbreviates, and
  what readers of the field write in place of the full name (HMM, SGD, IIT, PTSD,
  RLHF, SEO). Spell out the rest: a reader from the next field has to follow it. A symbol only where the title or the field uses one ("x²").
- No two documents of one kind share a label. Two of different kinds may, but not
  if they are linked.

**By kind**

- **LIT, a work**: the name it is known by, else author and subject ("Frankfurt on
  freedom", "Kuramoto model"). The author's name earns its place where several
  works share a subject.
- **THEORY, an account it has read**: the finding, with its verb if it fits
  ("Plans need strong goals"). Where one account reports what a source holds and
  another states the thesis itself, name the source on the first ("Cohen-Levinthal
  on R&D", "Absorption needs own R&D").
- **CLAIM**: what the record holds, with its verb if it fits ("Promises bind
  successors").
- **QUESTION**: the question, cut down ("Can groups have beliefs?").
- **ARG, an argument**: its route, not its conclusion: the claim it concludes is
  beside it. Make the route say the subject ("From base-model scaling", not
  "From scaling").
- **CASE**: the example's name or scene ("Plato's marionette").
- **TERM**: the term, and its sense in brackets if the record holds several.
- **DISTINCTION**: the two sides ("Control vs guidance").
- **LEAD**: the work to be done, as an instruction ("Test loops in robots").
  One that asks for a decision ("Decide whether ...") is the question to be
  settled, ending in "?" ("Widen assistance study?"): an instruction would
  presume the answer.
- **SYNTHESIS, EXEC**: the scope it covers.
- **ADR, DP, SEC, BRIEF, RETRO, POSTMORTEM**: the decision, principle, passage,
  task or event in a few words.

**Read the sheet in parts of 25 KB**, since longer tool output is cut off, and
append each part's labels to `{OUT}` before reading the next, so a run that stops
loses little. Write each label yourself from what you read; do not generate labels
with a script. Count the characters as you write: one over is the usual miss.

**When the sheet does not settle it**, open the document. Say in your report
which ones you opened.

Before you report, run this from `{TREE}` and fix what it names (it needs
`pip install fire pyyaml`):

    python3 scratch/tools/short_labels.py check {OUT}

## Your report

`{OUT}` holds one line per document, the code, a tab, and the label, and nothing
else. In `{FINDINGS}`:

- How many labels you wrote.
- **The labels you are least sure of**, with the runner-up and why.
- Documents you opened, and any whose title or summary seemed wrong.
- **For the retro**, as the standing instructions say.

## Known failure modes

From the anthology's runs over 1,721 documents, under the brief this one is
adapted from:

- Works came out the same from two workers; claims and practices did not.
- Retired documents were labelled as advice, or as fact.
- A label made sense only beside its neighbours.
- One thing was spelled two ways in one graph.

From the pilot here, 367 documents:

- An objection and the claim it answers were labelled as a pair, and neither made
  sense alone ("Frozen rules only know", "Frozen rules understand").
- A label named what a claim denies, not what it holds.

## Changes

- v4 (2026-12-29): an account that reports a source is told from the thesis it states.
- v3 (2026-12-29): any acronym the field uses is allowed, not a closed list. Many of
  the first 14 workers of the full run asked, and most had met a different one.
- v2 (2026-12-29): after the pilot. A decision lead is a question; an argument's
  route says its subject; a hedge may be dropped, at the owner's word; terms get
  a capital; RLHF and SEO are allowed; labels are saved with each part read,
  since no worker kept to 25 documents at a time.
- v1 (2026-12-29): adapted from the anthology's (its fifth revision) for this
  record's kinds.
