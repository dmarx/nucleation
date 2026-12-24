### Changed

- On luria 2.4.0. A relation is stated once, on the document its author
  wrote it in, and read from either end ([LU-ADR-174](https://github.com/dmarx/luria/blob/main/record/decisions.d/ADR-174.md)). A pair with no derived
  side no longer keeps a second copy on the other document. The second
  copies, 753 values on 476 documents, are dropped, and every relation still
  reads the same from both ends: in the site's "Relations" list, in the
  export by target, and in every check. A relation you remove now takes one
  edit.
