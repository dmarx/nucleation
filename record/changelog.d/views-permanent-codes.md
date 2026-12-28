### Fixed

- views.yaml names its composition roots by their permanent codes. Promotion concretized the ten passages but left their temporary codes in views.yaml so `mantle publish` failed on main. `views.yaml` joins `code.globs`, so promotion rewrites it from now on, and lint reports a code there that names no document.
- The docs index lists `arguments-by-conclusion.md`, which the record now writes as a file.
