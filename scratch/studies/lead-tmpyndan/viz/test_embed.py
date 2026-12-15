# scratch/studies/lead-tmpyndan/viz/test_embed.py: tests of the snapshot graph
import numpy as np
import pandas as pd

from embed import snapshot


def test_snapshot_keeps_edges_present_then():
    ds = {"edges": [("A", "B", 0, 10), ("B", "C", 5, 6)],
          "conoting": pd.DataFrame({"a": ["A"], "b": ["D"], "w": [0.5], "t": [20]})}
    idx = {c: i for i, c in enumerate("ABCD")}
    present, M = snapshot(ds, 7, idx)
    assert list(present) == [0, 1]  # B-C closed at 6; A-D not co-noted until 20
    present, M = snapshot(ds, 20, idx)
    assert list(present) == [0, 3]
    assert np.allclose(M.toarray(), M.toarray().T)


def test_template_has_slots():
    from pathlib import Path
    t = (Path(__file__).parent / "page.html").read_text()
    assert all(s in t for s in ("__META__", "__POS__", "__INT__", "__COMM__"))
