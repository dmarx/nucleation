"""Does a lossless compression (Hopkins et al. 2021, Def. 11) answer every
label-inference query exactly after later insertions?

Finite classes: a hypothesis is a vector f of nonzero integers on X; its
label at x is f(x) > 0; a comparison on (x, y) answers f(x) >= f(y).
q(S) is every label on S and, with comparisons on, every comparison on
pairs in S. I(q(S)) is the set of points every consistent hypothesis
labels alike. For a monochromatic S and a W within S with I(q(W)) =
I(q(S)), the check asks whether I(q(W u T)) = I(q(S u T)) for every T.

Run: python3 -I insertion_check.py
"""
import itertools
import random


def responses(f, S, comparisons):
    r = {("L", x): f[x] > 0 for x in S}
    if comparisons:
        for x, y in itertools.permutations(sorted(S), 2):
            r[("C", x, y)] = f[x] >= f[y]
    return r


def version_space(H, h, S, comparisons):
    target = responses(h, S, comparisons)
    return [g for g in H if responses(g, S, comparisons) == target]


def inferred(V, X):
    return frozenset(x for x in X if len({g[x] > 0 for g in V}) == 1)


def search(comparisons, trials, seed, n=5, size=10):
    rng = random.Random(seed)
    X = list(range(n))
    vals = [v for v in range(-3, 4) if v != 0]
    found = None
    checked = 0
    for _ in range(trials):
        H = [tuple(rng.choice(vals) for _ in X) for _ in range(size)]
        h = rng.choice(H)
        pos = [x for x in X if h[x] > 0]
        for r in range(1, len(pos) + 1):
            for S in itertools.combinations(pos, r):
                IS = inferred(version_space(H, h, S, comparisons), X)
                for k in range(1, len(S)):
                    for W in itertools.combinations(S, k):
                        if inferred(version_space(H, h, W, comparisons), X) != IS:
                            continue
                        rest = [x for x in X if x not in S]
                        for t in range(1, len(rest) + 1):
                            for T in itertools.combinations(rest, t):
                                checked += 1
                                a = inferred(version_space(H, h, set(S) | set(T), comparisons), X)
                                b = inferred(version_space(H, h, set(W) | set(T), comparisons), X)
                                if a != b and found is None:
                                    found = (H, h, S, W, T, sorted(a), sorted(b))
    return checked, found


def test_label_only_never_fails():
    checked, found = search(False, 300, 1)
    assert checked > 0 and found is None


def test_comparisons_can_fail():
    checked, found = search(True, 300, 2)
    assert found is not None


if __name__ == "__main__":
    for comps, seed in ((False, 1), (True, 2)):
        checked, found = search(comps, 300, seed)
        print("comparisons" if comps else "labels only", "pairs (S,W,T) checked:", checked)
        if found:
            H, h, S, W, T, a, b = found
            print("  counterexample: h =", h, "S =", S, "W =", W, "T =", T)
            print("  I(q(S u T)) =", a, " I(q(W u T)) =", b)
            print("  H =", H)
        else:
            print("  no counterexample")
