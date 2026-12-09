"""Is Nash averaging's invariance to copies kept when payoffs are estimated?

A three-member cycle (win probabilities below), with and without three
copies of member 0. Each pair's win probability is estimated from n duels
(copies against each other: 0.5); the mass that the maximum-entropy Nash
mixture and alpha-Rank put on member 0 and its copies is averaged over 40
draws. Writes results/clone_check.json.

    python3 -I clone_check.py
"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from model2 import nash_maxent, alpharank, win_prob  # noqa: E402

P = np.array([[.5, .45, .6], [.55, .5, .42], [.4, .58, .5]])


def estimate(rng, roster, n):
    M = len(roster)
    W = np.zeros((M, M))
    for i in range(M):
        for j in range(i + 1, M):
            p = 0.5 if roster[i] == roster[j] else P[roster[i], roster[j]]
            w = rng.binomial(n, p)
            W[i, j], W[j, i] = w, n - w
    return win_prob(W)


def main():
    rng = np.random.default_rng(0)
    out = []
    for n in (20, 80, 320, 100000):
        acc = {k: [] for k in ('nash', 'nash_clones', 'arank', 'arank_clones')}
        for _ in range(40):
            Q = estimate(rng, [0, 1, 2, 0, 0, 0], n)
            acc['nash_clones'].append(nash_maxent(Q - Q.T)[[0, 3, 4, 5]].sum())
            acc['arank_clones'].append(alpharank(Q)[[0, 3, 4, 5]].sum())
            Q = estimate(rng, [0, 1, 2], n)
            acc['nash'].append(nash_maxent(Q - Q.T)[0])
            acc['arank'].append(alpharank(Q)[0])
        row = {'duels_per_pair': n, **{k: round(float(np.mean(v)), 3) for k, v in acc.items()}}
        out.append(row)
        print(row)
    json.dump(out, open(os.path.join(HERE, 'results', 'clone_check.json'), 'w'), indent=1)


if __name__ == '__main__':
    main()
