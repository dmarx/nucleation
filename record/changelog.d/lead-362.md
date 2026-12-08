### Added

- The two companion papers of the reusable holdout, Dwork and colleagues' STOC 2015 and NeurIPS 2015 papers, have been read, each with a NOTE. Their expected readings are confirmed.
- A claim answers whether Thresholdout keeps adaptively chosen queries valid on a holdout logarithmic in their number. It does, as proved, on conditions the record had left out: the guarantee covers only answers given before the overfitting budget is spent, and the number of queries must be fixed in advance.
- A claim records that a moment lemma in the STOC paper is false as stated. This leaves a gap in the written proof of one transfer theorem, which Thresholdout's guarantee does not use.
- A numeric check of the bounds is filed as a case. The proven guarantee beats a fresh holdout for every query only once the number of queries reaches a few thousand times the budget.
- An argument from the papers supports, for statistical estimation, the claim that an unchanged evaluation channel can be depleted by repeated disclosure.
- Nissim and Stemmer's paper on the generalization properties of differential privacy is registered, unread. Thresholdout's guarantee relies on its theorem.

### Changed

- The record's statement of Thresholdout's sample-size bound had τ outside the square root. Dated notes correct it where it appears.
- Dated notes say what the readings imply for the claims on independent evidence, coupling, beacons and miscalibrated references.
