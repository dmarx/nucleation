### Changed

- A pull request's docs check no longer renders luria's views to verify
  them (`luria index --verify`, which took 1m45s for views main never
  writes), and neither docs lint writes the status reports nor uploads
  them as an artifact (a minute of every run). The reports are deprecated:
  each is to become a mantle query view.
