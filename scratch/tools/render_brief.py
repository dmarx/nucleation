# scratch/tools/render_brief.py: render one brief for a run, from the tree as it stands
"""A brief's page, `docs/briefs/<name>.md`, is published on the default
branch. A lead whose branch changes a brief (its BRIEF document in
`record/briefs.d/`, or the standing instructions in `record/passages.d/`)
renders the brief here for its run and points the worker at the rendered
file (ADR-189). It runs mantle's own publication, as CI does, into a
temporary directory, and copies out the one page: a brief is laid out by
one implementation, never a second one here (DP-004).

    python3 scratch/tools/render_brief.py promotion-look /path/in/scratchpad/promotion-look.md

Run it from the repository root, with luria installed. `--mantle` (or the
MANTLE environment variable) names a checkout of dmarx/mantle at the commit
the Docs workflow pins, installed (`pip install -e .` and `npm ci` in it).
It exports the whole record, so it takes a few minutes. With no output
path it prints the page.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import fire

ROOT = Path.cwd()


def _pin() -> str:
    """The mantle commit the Docs workflow publishes with."""
    found = re.search(r"dmarx/mantle/publish@([0-9a-f]{40})", (ROOT / ".github/workflows/docs.yml").read_text())
    return found[1] if found else "the commit .github/workflows/docs.yml pins"


def _copy_stubs(out: Path) -> None:
    """Give the publication the README stubs it reads from its root, as it finds them in CI."""
    for stub in (ROOT / "record").glob("*/README.stub"):
        target = out / stub.relative_to(ROOT)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(stub, target)


def render(name: str, mantle: str = "") -> str:
    """The page of brief `name`, laid out by mantle from the tree."""
    home = Path(mantle or os.environ.get("MANTLE", "")).expanduser()
    if not (home / "scripts/publish.mjs").is_file():
        sys.exit("render_brief: name a mantle checkout with --mantle or MANTLE:\n"
                 f"  git clone https://github.com/dmarx/mantle <dir> && cd <dir> && git checkout {_pin()}\n"
                 "  pip install -e . && npm ci")
    with tempfile.TemporaryDirectory() as tmp:
        build, out = Path(tmp) / "build", Path(tmp) / "out"
        build.mkdir()
        out.mkdir()
        _copy_stubs(out)

        def run(*cmd: str, cwd: Path) -> None:
            subprocess.run(cmd, cwd=cwd, check=True)

        run("luria", "export", "-o", str(build / "record.sqlite"), cwd=ROOT)
        run(sys.executable, "-m", "mantle.record_meta", "--root", str(ROOT), "--out", str(build / "meta.json"), cwd=home)
        run(sys.executable, "-m", "mantle.make_data", "--db", str(build / "record.sqlite"),
            "--meta", str(build / "meta.json"), "--views", str(ROOT / "views.yaml"),
            "--out", str(build / "data"), "--root", str(ROOT), cwd=home)
        run("node", "scripts/publish.mjs", "--data", str(build / "data"), "--root", str(out), cwd=home)
        page = out / "docs/briefs" / f"{name}.md"
        if not page.is_file():
            briefs = sorted(p.stem for p in (out / "docs/briefs").glob("*.md") if p.stem != "README")
            sys.exit(f"render_brief: no brief named {name!r}; the briefs are {', '.join(briefs)}")
        return page.read_text(encoding="utf-8")


def main(name: str, out: str = "", mantle: str = "") -> None:
    text = render(name, mantle)
    if out:
        Path(out).write_text(text, encoding="utf-8")
        print(f"rendered {name} to {out}")
    else:
        print(text, end="")


if __name__ == "__main__":
    fire.Fire(main)
