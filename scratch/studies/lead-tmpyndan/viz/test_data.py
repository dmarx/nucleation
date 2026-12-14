# scratch/studies/lead-tmpyndan/viz/test_data.py: tests of the data layer
import numpy as np

from data import sessions


def test_sessions_chain_short_gaps():
    m = sessions(np.array([0, 100, 1000, 5000, 5100, 9000]), gap=1800)
    assert m[1000] == 0 and m[5100] == 5000 and m[9000] == 9000
