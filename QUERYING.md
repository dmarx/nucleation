# Querying the record

The published site is more than the Markdown: it carries two search indexes
(by meaning and by keyword) and every typed link from both ends. A link is
usually written on one entry only, so the other entry's file doesn't show it.
Grep finds neither meaning nor those links. The rule is [ADR-214](record/decisions.d/ADR-214.md).

## Which tool for which question

| Question | Use |
|---|---|
| Does the record already hold this idea? | `search`, both engines, several wordings |
| What rests on, answers or objects to this entry? | `links` |
| Which entries have this status, tag or line? | `list`, `terms` |
| Where is this phrase or code mentioned in prose? | grep the checkout |
| What is on `staging` or in an open pull request? | grep the branches ([ADR-154](record/decisions.d/ADR-154.md)) |
| What exactly does the source file say, before I edit it? | the file |

The site is a snapshot of `main`, published at most every two hours, so it
lags `staging`. Every answer carries `asOf`: the commit it was built from.

## 1. The record server

`.mcp.json` registers Mantle's record server for Claude Code as `nucleation`,
which asks you to approve it the first time. For another client, register this
stdio command:

```sh
npx -y -p github:dmarx/mantle mantle-mcp --source https://dmarx.github.io/nucleation/
```

**Check it once before relying on it.** `search` for something, then
`links` for [CLAIM-1611](record/claims.d/CLAIM-1611.md) with `direction: "in"`. Most of what comes back is not
in that entry's own file. A registered server can still fail to reach its
source, so a listed tool proves nothing.

**A session opened above this checkout doesn't get the registration.** A
cloud session with several repositories starts in their parent folder, which
has no `.mcp.json`, so the server's tools are absent and nothing says so.
`CLAUDE.md` and the skills load all the same. If no `nucleation` tools are
listed, use the shell command below from the start, before any grep.

**No registration, but a shell?** The server takes one request per line:

```sh
echo '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"links","arguments":{"code":"CLAIM-1611","direction":"in"}}}' |
  npx -y -p github:dmarx/mantle mantle-mcp --source https://dmarx.github.io/nucleation/
```

The tools are `search`, `show`, `links`, `list`, `terms` and `graph`;
`{"jsonrpc":"2.0","id":1,"method":"tools/list"}` gives their arguments.
`search` names its engines `blink8m` (by meaning) and `bm25` (by keyword); run
both.

## 2. If the site can't be reached: download the build

The Pages workflow uploads the whole site as an artifact named
`github-pages`, which GitHub access alone can fetch. It is about 145 MB. Don't
rebuild the record just to read it, and don't start a deployment yourself.

1. **Find the newest one that hasn't expired**, on `main`:

   ```sh
   gh api 'repos/dmarx/nucleation/actions/artifacts?name=github-pages&per_page=5' \
     --jq '.artifacts[] | select(.expired | not) | [.id, .created_at, .workflow_run.head_sha, .digest] | @tsv'
   ```

   With a GitHub connector that can't list artifacts by name, list the runs of
   the Pages workflow on `main` and then each run's artifacts. Most successful
   runs have none: they skipped the build because the last deploy was recent
   or the commit was already published. Only the latest
   build is kept, until the next deploy replaces it ([ADR-214](record/decisions.d/ADR-214.md)), so if a
   download fails, list again. If there is none, ask the owner to run the
   Pages workflow by hand, which always builds.
2. **Download it** as a ZIP, with the connector's artifact download or:

   ```sh
   gh api repos/dmarx/nucleation/actions/artifacts/ARTIFACT_ID/zip > pages.zip
   ```

   Check its SHA-256 against the artifact's `digest`. Never put a signed
   download URL in the repository or an answer.
3. **Extract the data**, into a new directory outside the repository
   (Python 3.12 or later):

   ```sh
   python3 -I - pages.zip site <<'PY'
   import sys, tarfile, zipfile
   from pathlib import Path
   out = Path(sys.argv[2])
   out.mkdir(parents=True)
   with zipfile.ZipFile(sys.argv[1]) as z, z.open("artifact.tar") as f, tarfile.open(fileobj=f, mode="r|*") as tar:
       for m in tar:
           if m.name.removeprefix("./").split("/")[0] in {"data", "search"} and (m.isfile() or m.isdir()):
               tar.extract(m, out, filter="data")
   PY
   ```

4. **Note which build it is**: `build.commit` and `build.exported` in
   `site/data/manifest.json`. The commit should be the run's head commit.

## 3. Query the downloaded build

Use the same server with `--source site`. From a checkout of
[mantle](https://github.com/dmarx/mantle)'s `main`, which is what builds the
site ([ADR-198](record/decisions.d/ADR-198.md)):

```sh
echo '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"search","arguments":{"query":"power authority morality","engine":"bm25","scheme":"CLAIM"}}}' |
  node mantle/src/mcp/server.js --source site
```

**`search` needs Node and nothing installed.** If you can only fetch single
files, take `package.json` and `src/mcp/server.js` and follow the relative
imports, keeping the paths (19 files on 2026-12-29). Don't write a substitute
search: it would rank differently from the site.

**`show`, `links`, `list` pages, `terms` and `graph` also need DuckDB**: run
`npm ci --ignore-scripts` in the mantle checkout. If npm is blocked, any
Parquet reader gives an entry and its links. With PyArrow:

```sh
python3 - site CLAIM-1611 <<'PY'
import sys
from pathlib import Path
import pyarrow.dataset as ds
data, code = Path(sys.argv[1]) / "data", sys.argv[2]
def rows(name, field):
    files = sorted(map(str, data.glob(f"{name}.*.parquet")))
    return ds.dataset(files, format="parquet").to_table(filter=ds.field(field) == code).to_pylist()
doc, = rows("documents", "code")
print(doc["code"], doc["status"], doc["title"], doc["body"], sep="\n")
for e in rows("links", "doc"):
    print(e["dir"], e["relation"], e["other"])
PY
```

## 4. What an answer lets you say

- **"The record holds nothing on X"** takes both engines, several wordings,
  and a look at the nearest entries' links and at open pull requests. A
  search that couldn't run is not an empty result.
- **Open the entry before saying anything about it**: its voice, status and
  source ([ADR-181](record/decisions.d/ADR-181.md)). A Proposed claim isn't held, and a THEORY is another
  author's account, not the record's own argument.
- **Say what you couldn't reach.** If only some of this worked, name the
  build, the method and what was missing.
