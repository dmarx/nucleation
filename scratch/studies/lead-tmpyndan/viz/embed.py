# scratch/studies/lead-tmpyndan/viz/embed.py: weekly graph snapshots laid out by AlignedUMAP
"""python3 -I embed.py DS_PICKLE OUT_NPZ [--step_days=7]

Each snapshot is the graph as it stood then: entries created by then,
relations present then, co-noting so far. An entry is placed once it has
a link. Its features are a truncated SVD of the snapshot's degree-normalized
adjacency (self-loops added). AlignedUMAP lays the snapshots out together,
anchored on the entries present in consecutive snapshots, so a persisting
entry moves only as far as its neighbourhood changes.
"""
from __future__ import annotations

import pickle
import sys
from pathlib import Path

import numpy as np
import scipy.sparse as sp
from loguru import logger
from sklearn.decomposition import TruncatedSVD

sys.path.insert(0, str(Path(__file__).resolve().parent))
from data import DAY  # noqa: E402


def snapshot(ds: dict, t: float, index: dict[str, int]):
    """(present node indices, normalized adjacency over them) at time t."""
    con = ds["conoting"]
    rows, cols, w = [], [], []
    for a, b, t0, t1 in ds["edges"]:
        if t0 <= t < t1:
            rows.append(index[a]); cols.append(index[b]); w.append(1.0)
    for r in con[con["t"] <= t].itertuples():
        rows.append(index[r.a]); cols.append(index[r.b]); w.append(float(r.w))
    n = len(index)
    A = sp.coo_matrix((w, (rows, cols)), shape=(n, n)).tocsr()
    A = A + A.T
    present = np.flatnonzero(np.asarray(A.sum(1)).ravel() > 0)
    A = A[present][:, present] + sp.eye(present.size)
    d = np.asarray(A.sum(1)).ravel()
    Dm = sp.diags(1 / np.sqrt(d))
    return present, Dm @ A @ Dm


def main(ds: str, out: str, step_days: float = 7.0, dims: int = 32, n_epochs: int = 200, seed: int = 0) -> None:
    from umap import AlignedUMAP

    raw = pickle.load(open(ds, "rb"))
    nodes = raw["nodes"]
    codes = list(nodes.index)
    index = {c: i for i, c in enumerate(codes)}
    t0, T = float(nodes["t_created"].min()), float(raw["T"])
    times = list(np.arange(t0 + 14 * DAY, T - 1, step_days * DAY)) + [T - 1]
    slices, presents = [], []
    for t in times:
        present, M = snapshot(raw, t, index)
        k = min(dims, present.size - 2)
        X = TruncatedSVD(k, random_state=seed).fit_transform(M)
        X /= np.linalg.norm(X, axis=1, keepdims=True) + 1e-12
        slices.append(X)
        presents.append(present)
        logger.info(f"{len(slices)}: {present.size} entries placed")
    relations = []
    for a, b in zip(presents[:-1], presents[1:]):
        pos_b = {v: i for i, v in enumerate(b)}
        relations.append({i: pos_b[v] for i, v in enumerate(a) if v in pos_b})
    model = AlignedUMAP(n_neighbors=15, min_dist=0.05, metric="cosine", alignment_regularisation=0.02,
                        alignment_window_size=2, n_epochs=n_epochs, random_state=seed)
    model.fit(slices, relations=relations)
    np.savez_compressed(out, times=np.array(times), codes=np.array(codes),
                        **{f"present{k}": p for k, p in enumerate(presents)},
                        **{f"xy{k}": e for k, e in enumerate(model.embeddings_)})
    logger.info(f"wrote {out}")


if __name__ == "__main__":
    import fire
    fire.Fire(main)
