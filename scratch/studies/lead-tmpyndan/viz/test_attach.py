# scratch/studies/lead-tmpyndan/viz/test_attach.py: tests of the attachment kernel
import numpy as np
import pandas as pd

from attach import WEEK, kernel, panel, slope


def test_linear_kernel_has_slope_one():
    rng = np.random.default_rng(1)
    k = rng.integers(0, 200, 20000)
    gain = rng.poisson(0.05 * (k + 1))
    t = kernel(k, gain, np.unique(np.round(np.logspace(0, np.log10(200), 12))).astype(int) - 1)
    b, se = slope(t)
    assert abs(b - 1) < 0.1


def test_panel_counts_state_and_gain():
    created = pd.Series({"A": 0, "B": 0})
    ev = pd.DataFrame({"code": ["A", "A", "B"], "t": [10, WEEK + 5, WEEK + 6], "what": ["act", "act", "in"]})
    p = panel(created, ev, 1, 1 + 2 * WEEK)
    w2 = p[p["week"] == 1 + WEEK]
    assert w2.loc["A", "k_act"] == 1 and w2.loc["A", "g_act"] == 1 and w2.loc["B", "g_in"] == 1
    w1 = p[p["week"] == 1]
    assert w1.loc["A", "g_act"] == 1 and w1.loc["B", "g_in"] == 0
