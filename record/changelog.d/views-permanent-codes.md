### Fixed

- views.yaml names its composition roots by their permanent codes. Promotion concretized the ten passages but left their temporary codes in views.yaml (dmarx/luria#509 fixes `concretize`), so `mantle publish` failed on main.
- The Docs and Promote workflows run `luria link --fix --links-only docs` after `mantle publish`. mantle's line and work pages carry their codes bare, and lint demands links.
- The docs index lists `arguments-by-conclusion.md`, which the record now writes as a file.
