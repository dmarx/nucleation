### Changed

- Briefs are now BRIEF documents in `record/briefs.d/`, and mantle
  publishes them to `docs/briefs/` with their standing instructions. The
  standing instructions and the shared rules for copies and routes are
  passages. The Jinja templates in `.claude/briefs/` are gone. A brief page
  drops its frontmatter block and its "Brief: " prefix, and its standing
  instructions gain subheadings by role.
- `scratch/tools/render_brief.py` renders a brief through mantle from a
  branch. It needs a mantle checkout (`--mantle` or `MANTLE`).
