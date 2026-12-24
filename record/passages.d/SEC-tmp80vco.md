---
status: Active
title: Finding a lawful copy
date: '2026-12-24'
---

# SEC-tmp80vco: Finding a lawful copy

- **Where to look**, roughly in this order: arXiv; PubMed Central and
  Europe PMC; the author's, lab's or institution's page; course and
  scholarly third-party pages ([ADR-074](../decisions.d/ADR-074.md)); the locations OpenAlex lists.
- **Which copies count** ([ADR-074](../decisions.d/ADR-074.md)). A copy of a published article, or of
  an author's manuscript, on a course or reading-list page, a faculty or
  research-group page, a scholarly third-party site (SciSpace or
  typeset.io, Semantic Scholar's PDF) or an author's own upload
  (academia.edu, ResearchGate) is lawful to read. Shadow libraries and
  ebook-piracy sites (Sci-Hub, LibGen, Anna's Archive, Z-Library,
  epdf.pub) and uploads of whole in-copyright books are not. Two more
  kinds count ([ADR-102](../decisions.d/ADR-102.md)): a copy whose host states it is published
  with the rights holders' permission (the publisher, author or estate,
  named), with the statement quoted in the NOTE; and a reply posted by the
  scholar it answers, on that scholar's site beside their own paper. And
  anything a course hosts counts, on its page or its site, a whole
  in-copyright book included ([ADR-113](../decisions.d/ADR-113.md)); a course's link to an excluded host does
  not. A brief may narrow this only with a reason stated in the curation
  entry. A host that fits none of these kinds does not count: report it,
  with what it is, for the owner to rule on.
- **Stop at any bot check**: captcha, Cloudflare or WAF challenge,
  "Access Denied", rate limit, paywall. Never try to get around one.
  Retrying the same host doesn't help either. **Stop, too, at any refusal
  by this session's own permission system or network policy**, and do not
  work around it.
- **A repository's documented machine interface is a route in its own
  right** ([ADR-101](../decisions.d/ADR-101.md)). Open-access full text served by the repository's
  own documented API may be read even when its website shows a challenge.
  If the interface itself shows a check, stop there. Say in the NOTE's
  history that the interface was the route, and name the decision.
- **Record every copy located, read or not**: its exact address, its kind
  (from the list above), and what stopped the fetch, with the date. What
  was located decides the work's status:
  - **Unfetched** ([ADR-053](../decisions.d/ADR-053.md)): a lawful copy was located at an exact address
    and not read, whatever stopped it: a bot check, a TLS failure, a reset,
    or this session's own permission system or network policy ([ADR-074](../decisions.d/ADR-074.md));
  - **Unavailable** ([ADR-041](../decisions.d/ADR-041.md)): no lawful copy was found, or only a
    paywalled one. A located lawful copy never makes a work Unavailable.
- **When the work itself can't be read, read its neighbours.** Find
  accessible literature that carries the same ideas, and read the best one
  or two. That might be:
  - a later open-access paper or survey that restates the model;
  - the authors' own working paper or thesis;
  - lecture notes or a textbook chapter its author posts openly;
  - an arXiv paper that re-derives the result.

  The same rules apply: lawful copies only, and stop at any bot check.
  Check the record doesn't already hold the neighbour. A neighbour is a
  work in its own right, never the original under another name ([ADR-114](../decisions.d/ADR-114.md)).
- **Any other work read and quoted**, even for one passage, is a
  supplement and gets an entry of its own ([ADR-114](../decisions.d/ADR-114.md)): report it with its
  own provenance.
