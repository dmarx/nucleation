# scratch/studies/lead-tmpyndan/viz/test_kleinberg.py: tests of the burst detector
import numpy as np

from kleinberg import bursts


def test_finds_a_burst_in_the_middle():
    d = np.full(30, 100)
    r = np.full(30, 1)
    r[12:17] = 12
    st = bursts(r, d)
    assert st[12:17].all() and not st[:10].any() and not st[20:].any()


def test_busy_record_day_is_not_a_burst():
    d = np.full(30, 100)
    d[15] = 1000
    r = np.full(30, 2)
    r[15] = 20  # the same share of a busy day
    assert not bursts(r, d).any()


def test_no_events():
    assert not bursts(np.zeros(5), np.ones(5)).any()
