### Changed

- The record runs on luria 3.1.0 and on mantle at its main after
  dmarx/mantle#101, in the Docs, Promote and Pages workflows (they were on
  luria 3.0.0 and mantle 3e2d44f1). Pages now exports the record with the
  same luria as the Docs workflow, instead of mantle's own pin.
- `views.yaml` binds the design principles (`dp-document`) and the record
  description (`record`). luria 3.1 refuses a scheme read as one page that
  no binding writes, so the record did not load on it before
  `luria upgrade publication` bound both.
- `docs/README.md` is in `code.globs`. luria 3.1 reads nothing under
  `docs/`, and this is the one page there that nothing generates. Its two
  links to the chain pages removed on 2026-12-24 point to the site, and
  its closing prose no longer tells readers to run `luria index`.

### Removed

- The generate steps' `verify` input, which luria 3.1 no longer has.
