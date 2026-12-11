### Added

- Five works on learning with bounded memory have been read and filed, each with a reading note: Hopkins, Kane, Lovett and Moshkovitz's paper on bounded-memory active learning (COLT 2021) and its first author's exposition, Kane, Lovett, Moran and Zhang on inference dimension (FOCS 2017), the noise-tolerant companion by Hopkins, Kane, Lovett and Mahajan (COLT 2020), and Bhattacharjee and Mahajan's *Learning What to Remember* (ALT 2022). The four papers each have an account.
  - A memory that keeps a small subset inferring what its sample infers learns in constant memory with as few queries as without a memory bound. It assumes a realizable target and correct answers, and nothing it keeps lets an answer be withdrawn.
  - Inference dimension is defined relative to the queries a learner may ask.
  - Under noise, reliability comes from admitting only answers aggregation has made reliable, never from withdrawing wrong ones.
  - The regret-based memory model keeps facts that are never false and imply nothing of one another. It does not cite the bounded-memory paper.
- A claim of the assistant's: with label queries alone, such a compressed memory stays exact after any insertions, and with comparisons the definition alone does not ensure it. A counterexample was found by search, and the script is in the study directory.
- An argument, rejected, that the bounded-memory theorem shows a trade between queries and memory: for that pair it is a corner point.

### Changed

- The five works are now Active. Dated notes record the readings' bearing on the question of what a memory that keeps its inferences must keep besides, on the claim about correction-safe condensation, on the question of recovery cost and its lead, on the claim that resource-bounded learning is a frontier, and on the claim about budgets of deletion.
