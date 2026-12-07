# scratch/tools/render_brief.py: render one brief for a run, from the tree as it stands
"""A brief's page, `docs/briefs/<name>.md`, is regenerated on the default
branch. A lead whose branch changes a brief's template, or the standing
instructions, renders the brief here for its run and points the worker at
the rendered file (ADR-tmp8hac8). It renders the configured `brief` view
for that term, exactly as `luria index` would, and writes nothing else.

    python3 scratch/tools/render_brief.py promotion-look /path/in/scratchpad/promotion-look.md

Run it from the repository root. With no output path it prints the page.
"""
import sys
from pathlib import Path

import fire


def render(name: str) -> str:
    """The page of brief `name`, rendered from the tree."""
    from luria import views
    from luria.config import current

    for view in current().views.values():
        if view.each == "briefs" and view.output.name == f"{name}.md":
            return views.render(view)
    sys.exit(f"no brief named {name!r}: not a term of the `briefs` vocabulary")


def main(name: str, out: str = "") -> None:
    text = render(name)
    if out:
        Path(out).write_text(text, encoding="utf-8")
        print(f"rendered {name} to {out}")
    else:
        print(text, end="")


if __name__ == "__main__":
    fire.Fire(main)
