# scratch/studies/lead-tmpyndan/viz/page.py: study 1, the attention weather map, as one self-contained HTML page
"""python3 -I page.py DS_PICKLE OUTDIR [--grid_hours=12]

Reads embed.npz and hawkes-fit.pkl from OUTDIR. Positions come from the
weekly AlignedUMAP layouts, interpolated; colour is the entry's tip
community; brightness and size are its fitted Hawkes intensity at that
moment, on a log scale from its 5th to its 99.9th percentile. Writes OUTDIR/1-weather-map.html.
"""
from __future__ import annotations

import base64
import json
import pickle
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from data import DAY, community_labels, short  # noqa: E402
from figs import colours  # noqa: E402
from hawkes import intensity_grid  # noqa: E402
from style import OTHER, SERIES  # noqa: E402

DARK = dict(zip(SERIES, ["#338ced", "#e76624", "#00a888", "#d28e05", "#e24d8b", "#0aac23", "#9887ef", "#eb6263"]))
DARK[OTHER] = "#7a7a7a"


def b64(a: np.ndarray) -> str:
    return base64.b64encode(np.ascontiguousarray(a).tobytes()).decode()


def main(ds: str, out: str, grid_hours: float = 12.0) -> None:
    out = Path(out)
    raw = pickle.load(open(ds, "rb"))
    emb = np.load(out / "embed.npz")
    fit = pickle.load(open(out / "hawkes-fit.pkl", "rb"))
    d, codes_fit, best = fit["d"], fit["codes"], fit["best"]
    codes = list(emb["codes"])
    assert codes == codes_fit, "the embedding and the fit index entries differently"
    times = emb["times"]
    K = len(times)
    placed = np.zeros(len(codes), bool)
    for k in range(K):
        placed[emb[f"present{k}"]] = True
    keep = np.flatnonzero(placed)
    # positions: per slice, scaled to int16, -32768 where absent
    allxy = np.vstack([emb[f"xy{k}"] for k in range(K)])
    lo, hi = np.percentile(allxy, 0.5, axis=0), np.percentile(allxy, 99.5, axis=0)
    pos = np.full((K, keep.size, 2), -32768, np.int16)
    where = {v: i for i, v in enumerate(keep)}
    for k in range(K):
        p = emb[f"present{k}"]
        xy = np.clip((emb[f"xy{k}"] - lo) / (hi - lo), 0, 1) * 30000
        pos[k, [where[v] for v in p]] = xy.astype(np.int16)
    # intensity on the grid, from the fit's time origin (days)
    tstart = (times[0] - fit_t0(raw)) / DAY
    grid = np.arange(tstart, d.T, grid_hours / 24)
    lam = intensity_grid(d, best, grid)[keep]
    pos_l = np.log10(lam[lam > 0])
    LO, HI = (float(x) for x in np.percentile(pos_l, [5, 99.9]))  # log10 intensity mapped to 0..255
    q = np.clip((np.log10(np.maximum(lam, 1e-9)) - LO) / (HI - LO), 0, 1)
    q[lam <= 0] = 0
    inten = np.round(q * 255).astype(np.uint8)  # node-major
    total = lam.sum(0)
    nodes = raw["nodes"]
    lab = community_labels(nodes, raw["act"])
    col = colours(lab)
    comm = nodes["comm"].to_numpy()[keep]
    named = [c for c in col if col[c] != OTHER]
    cidx = np.array([named.index(c) if c in named else len(named) for c in comm], np.uint8)
    meta = {
        "n": int(keep.size), "K": K, "F": int(grid.size),
        "step_days": round(float(np.median(np.diff(times))) / DAY, 1),
        "slice_days": ((times - times[0]) / DAY).tolist(),
        "grid_days": (grid - grid[0]).tolist(),
        "start": float(times[0]),
        "colors": [DARK[col[c]] for c in named] + [DARK[OTHER]],
        "names": [short(lab, c) for c in named] + ["other communities"],
        "codes": [codes[i] for i in keep],
        "titles": [str(nodes.at[codes[i], "title"])[:90] for i in keep],
        "total": np.round(total, 2).tolist(),
        "lo": LO, "hi": HI,
        "alpha": {k: round(float(v), 3) for k, v in best["alpha"].items()}, "beta": best["beta"],
    }
    html = TEMPLATE.replace("__META__", json.dumps(meta)).replace("__POS__", b64(pos)) \
        .replace("__INT__", b64(inten)).replace("__COMM__", b64(cidx))
    (out / "1-weather-map.html").write_text(html)
    print(f"{keep.size} entries, {K} layouts, {grid.size} frames, {len(html) / 1e6:.1f} MB")


def fit_t0(raw) -> float:
    """The fit's time origin: the first session start (run_hawkes.to_data)."""
    from data import sessions
    return float(min(sessions(raw["events"]["time"].to_numpy()).values()))


TEMPLATE = (Path(__file__).resolve().parent / "page.html").read_text()

if __name__ == "__main__":
    import fire
    fire.Fire(main)
