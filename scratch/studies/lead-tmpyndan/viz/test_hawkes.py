# scratch/studies/lead-tmpyndan/viz/test_hawkes.py: tests of the pooled Hawkes model
import numpy as np

from hawkes import Data, decayed, fit, tail_mass


def test_decayed_strict_and_value():
    out = decayed(np.array([0.0, 1.0]), np.array([1.0, 2.0]), np.array([1.0, 2.0]), 1.0)
    assert np.isclose(out[0], np.exp(-1.0))  # the source at t=1 does not count at t=1
    assert np.isclose(out[1], np.exp(-2.0) + 2 * np.exp(-1.0))


def test_tail_mass_integrates_kernel():
    m = tail_mass(np.array([0.0]), np.array([1.0]), 0.0, 1e6, 2.0)
    assert np.isclose(m, 1.0)
    m = tail_mass(np.array([0.0]), np.array([1.0]), 1.0, 1e6, 2.0)  # created after the source
    assert np.isclose(m, np.exp(-2.0))


def simulate(n, mu, a_self, beta, T, rng):
    """Ogata thinning of independent self-exciting nodes."""
    events = []
    for _ in range(n):
        t, ev = 0.0, []
        while True:
            lam_bar = mu + a_self * beta * sum(np.exp(-beta * (t - s)) for s in ev) + a_self * beta
            t += rng.exponential(1 / lam_bar)
            if t >= T:
                break
            lam = mu + a_self * beta * sum(np.exp(-beta * (t - s)) for s in [0.0] + ev)
            if rng.random() < lam / lam_bar:
                ev.append(t)
        events.append(np.array(ev))
    return events


def test_recovers_self_excitation():
    rng = np.random.default_rng(0)
    n, T = 150, 40.0
    ev = simulate(n, 0.2, 0.5, 1.0, T, rng)
    d = Data(created=np.zeros(n), events=ev, comm=np.zeros(n, int), edges=[], T=T)
    best = fit(d, betas=(0.5, 1.0, 2.0))
    assert best["beta"] == 1.0
    assert abs(best["alpha"]["self"] - 0.5) < 0.12
    assert abs(best["mu"][0] - 0.2) < 0.05
    assert best["alpha"]["nbr"] < 0.05


def test_pooled_tail_matches_tail_mass():
    from hawkes import pooled_tail
    src = np.sort(np.random.default_rng(2).uniform(0, 10, 50))
    starts = np.array([0.0, 3.3, 7.1, 9.9])
    got = pooled_tail(src, starts, 12.0, 0.7)
    want = [tail_mass(src, np.ones(50), s, 12.0, 0.7) for s in starts]
    assert np.allclose(got, want)


def _driven(src, mu, a, beta, T, rng):
    """Events of a node excited only by the given source times (thinning)."""
    t, ev = 0.0, []
    while True:
        lam_bar = mu + a * beta * (np.exp(-beta * (t - src[src < t])).sum() + (src >= t).any())
        t += rng.exponential(1 / lam_bar)
        if t >= T:
            return np.array(ev)
        lam = mu + a * beta * np.exp(-beta * (t - src[src < t])).sum()
        if rng.random() < lam / lam_bar:
            ev.append(t)


def test_neighbour_channel_detects_planted_contagion_only():
    rng = np.random.default_rng(3)
    T, pairs = 40.0, 120
    events, edges = [], []
    for p in range(pairs):
        a = np.sort(rng.uniform(0, T, rng.poisson(0.3 * T)))
        b = _driven(np.concatenate(([0.0], a)), 0.05, 0.6, 2.0, T, rng)
        events += [a[a > 0], b]
        edges.append((2 * p, 2 * p + 1, 0.0, T))
    n = 2 * pairs
    d = Data(created=np.zeros(n), events=events, comm=np.zeros(n, int), edges=edges, T=T)
    real = fit(d, betas=(1.0, 2.0, 4.0))
    assert real["alpha"]["nbr"] > 0.2
    # shift each node's events independently: the cross-node timing goes
    shifted = [np.sort((e + rng.uniform(0, T)) % T) for e in events]
    shifted = [e[e > 0] for e in shifted]
    null = fit(Data(created=np.zeros(n), events=shifted, comm=np.zeros(n, int), edges=edges, T=T),
               betas=(1.0, 2.0, 4.0))
    assert null["alpha"]["nbr"] < real["alpha"]["nbr"] / 3


def test_relabelled_keeps_daily_counts():
    from run_hawkes import relabelled
    rng = np.random.default_rng(4)
    ev = [np.sort(rng.uniform(1, 10, 20)) for _ in range(6)]
    d = Data(created=np.full(6, 0.5), events=ev, comm=np.zeros(6, int), edges=[], T=10.0)
    r = relabelled(d, rng)
    before = np.bincount(np.floor(np.concatenate(ev)).astype(int))
    after = np.bincount(np.floor(np.concatenate(r.events)).astype(int))
    assert before.sum() - after.sum() <= 6  # only same-instant collisions merge
    assert np.abs(before - after).max() <= 2


def test_rate_mass_integrates_piecewise():
    d = Data(created=np.zeros(1), events=[np.zeros(0)], comm=np.zeros(1, int), edges=[], T=3.0,
             rate=np.array([1.0, 2.0, 0.5]))
    assert np.allclose(d.rate_mass(np.array([0.0, 0.5, 1.5, 3.0])), [3.5, 3.0, 1.5, 0.0])
    assert np.allclose(d.rate_at(np.array([0.2, 1.0, 2.9])), [1.0, 2.0, 0.5])


def test_rhythm_baseline_absorbs_a_busy_day():
    """Unlinked entries whose activity follows a shared daily rhythm, with no
    excitation: with the rhythm in the baseline, no channel should take it."""
    rng = np.random.default_rng(5)
    T, n = 30, 200
    rate = np.where(np.arange(T) % 5 == 0, 4.0, 0.25)
    ev = []
    for _ in range(n):
        days = rng.poisson(0.2 * rate)
        ev.append(np.sort(np.concatenate([d + rng.uniform(0, 1, k) for d, k in enumerate(days)])))
    base = dict(created=np.zeros(n), events=ev, comm=np.zeros(n, int), edges=[], T=float(T))
    flat = fit(Data(**base), betas=(1.0, 2.0))
    rhythm = fit(Data(**base, rate=rate / rate.mean()), betas=(1.0, 2.0))
    assert flat["alpha"]["comm"] > 0.05  # without the rhythm the community channel takes it
    assert rhythm["alpha"]["comm"] < flat["alpha"]["comm"] / 3
