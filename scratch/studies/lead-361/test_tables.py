import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from tables import fit_gap, gap_slope, null_sd_diff, saturation_index  # noqa: E402


def test_gap_slope_recovers_known_line():
    # new = 1.1*orig - 20  ->  gap = -0.1*orig + 20
    pairs = [(x, 1.1 * x - 20) for x in (40.0, 60.0, 80.0)]
    slope, intercept = gap_slope(pairs)
    assert math.isclose(slope, -0.1, abs_tol=1e-9)
    assert math.isclose(intercept, 20.0, abs_tol=1e-9)


def test_fit_gap():
    assert math.isclose(fit_gap(1.0, -10.0, 70.0), 10.0)
    assert fit_gap(1.11, -20.2, 80.0) < fit_gap(1.11, -20.2, 60.0)


def test_null_sd_diff():
    # p = 0.5, n1 = n2 = 10000: sqrt(0.25 * 2e-4) = 0.00707
    assert math.isclose(null_sd_diff(0.5, 10000, 10000), math.sqrt(0.25 * 2e-4))


def test_saturation_index_limits():
    assert saturation_index(0.9, 0.9, 1000) == 1.0
    # larger n, same spread -> less "saturated"
    assert saturation_index(0.9, 0.85, 10000) < saturation_index(0.9, 0.85, 100)
    # alpha = 1 uses nominal n, so it is never more saturated than alpha = 0.5
    assert saturation_index(0.9, 0.85, 1000, 1.0) <= saturation_index(0.9, 0.85, 1000, 0.5)
