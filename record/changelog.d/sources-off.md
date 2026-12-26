### Removed

- The `luria-sources` extension is off. It checked each LIT's arXiv identifier against the title arXiv serves, and a mismatch failed lint (`source-mismatch` in `fail_on`). The check depended on arXiv answering CI, so the same tree passed or failed by whether arXiv answered ([LIT-2318](record/literature.d/LIT-2318.md)'s identifier resolves to a different title). luria.yaml no longer names it, `fail_on` no longer lists its class, and CI no longer installs it. The `source-ok:` notes stay in the record, unread, in case the check returns.
