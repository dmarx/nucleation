"""Second run (2026-12-09): LEAD-077's remainder and LEAD-350, on the model of
study.py. Results append to results/runs2.jsonl, one line per (arm, tau,
seed); a rerun skips items already written.

    python3 -I study2.py                 # every arm
    python3 -I study2.py eval_contested 2  # one arm, first 2 seeds (smoke)

Arms (see README, "Second run"):
  cycles_g, cycles_dup    governance by Borda (loss rate), Nash averaging and
                          alpha-Rank on duel records, without and with three
                          clones of specialist 0 on the roster
  mnar                    audits observed with unknown propensities that
                          depend on the audited score (self-selected reports)
  zero                    each specialist audited only in its home region
  full_reset              CASE-158's grant-reset counterfactual, full audits
  train_<c>_r<rho>_c<cap> continued training, rate and capacity swept;
                          c = shift (content of CASE-338) or novel (new types)
  eval_<regime>           LEAD-350: full, incomplete, endogenous, contested
                          evaluation, with 2 of 8 audit slots independent
"""
import gzip
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from model import SIGMAS, World, fit_operator, router_features  # noqa: E402
from model2 import Gov2, Router2, GovGame, roster_proposals, sigmoid  # noqa: E402
from study import make_env, draw, fit_operator_cov  # noqa: E402

OUT = os.path.join(HERE, 'results', 'runs2.jsonl')
E, B, NPROBE = 84, 8, 8
H = E // 2
MID = 63            # the mid-window grant reset
SEEDS = list(range(12))
TAUS = [0.1, 0.3]

TRAIN = [f'train_{c}_r{r}_c{k}' for c in ('shift', 'novel') for r in (0.05, 0.2, 0.5) for k in (4, 8)]
EVAL = ['eval_full', 'eval_incomplete', 'eval_endogenous', 'eval_contested']
SCARCE = [a + '_scarce' for a in EVAL]
EACH = [a + '_scarce_each' for a in EVAL[1:]]   # each procedure alone, given to all three
ARMS = ['cycles_g', 'cycles_dup', 'mnar', 'zero', 'full_reset'] + EVAL + TRAIN + SCARCE + EACH
ARM_TAUS = {}

BETA = np.array([0.0, 1.0, 2.0, 4.0])   # mnar: selectivity of each specialist's reports
LAM_ENDO = 0.3                         # endogenous: weight of truth in the evaluator's target
BIAS = 0.5                             # contested: partisan evaluator's distortion
N_GOLD = 2                             # LEAD-350: independent slots of the 8
REVISE_AT = 0.7                        # trust below which a criterion is revised
LAM_REVISED = 0.7                      # endogenous: truth weight once the criterion is revised


def methods_for(arm):
    base = ['fixed', 'oracle']
    if arm.startswith('cycles'):
        return base + ['gov_borda', 'gov_nash', 'gov_arank', 'router', 'router_region']
    if arm == 'mnar':
        return base + ['gov', 'router', 'router_region', 'gov_ipw', 'router_ipw', 'router_region_ipw']
    if arm == 'zero':
        return base + ['gov', 'router', 'router_region']
    if arm == 'full_reset':
        return base + ['gov', 'gov_reset_rev', 'gov_reset_mid', 'router', 'router_region']
    if arm.startswith('train'):
        return ['fixed', 'gov', 'gov_reset_mid', 'router', 'router_region', 'router_slow', 'router_region_slow']
    if arm.endswith('_each'):
        return base + [f'{a}_{p}' for p in ('meta', 'chal', 'rev') for a in ('gov', 'router', 'router_region')]
    return base + ['router_naive', 'router_gold', 'router_org', 'router_region_naive', 'router_region_gold',
                   'router_region_org', 'gov_naive', 'gov_gold', 'gov_org', 'gov_meta', 'gov_chal', 'gov_rev']


def org_flags(m):
    """LEAD-350 procedures: meta-evaluated trust, challenge, revision; gold only."""
    return dict(meta=m.endswith(('_org', '_meta')),
                chal=m.endswith(('_org', '_chal')),
                rev=m.endswith(('_org', '_rev')),
                gold=m.endswith('_gold'))


def build(arm, seed):
    """World, type operators, roster, region mixes, and extras."""
    rng = np.random.default_rng([seed, 0])
    ex = {'aud_mask': None}
    if arm.startswith('cycles'):
        w, ops, K, pre, post = make_env('cycles', rng)
        roster = [0, 1, 2] + ([0, 0, 0] if arm == 'cycles_dup' else [])
        return w, ops, roster, pre, post, ex
    if arm.startswith('train'):
        _, c, rr, cc = arm.split('_')
        ex['rho'], ex['cap'] = float(rr[1:]), int(cc[1:])
        w = World(rng, 8)
        ops = [fit_operator(w.sample(rng, k, 3000), ex['cap']) for k in range(4)]
        pre = [np.eye(8)[r] for r in range(4)]
        post = [np.eye(8)[(r + 1) % 4] if c == 'shift' else np.eye(8)[4 + r] for r in range(4)]
        return w, ops, [0, 1, 2, 3], pre, post, ex
    w, ops, K, pre, post = make_env('full', rng)
    roster = [0, 1, 2, 3]
    if arm.startswith('eval'):
        roster = [0, 1, 2, 3, -1]              # the Goodhart member
        ex['aud_mask'] = (np.arange(w.p) < w.p // 2).astype(float)
    return w, ops, roster, pre, post, ex


def chain(ops, roster, X0, rng, alloc_fn, aud_mask):
    n, R, p = X0.shape
    Y = X0 + SIGMAS[0] * rng.standard_normal(X0.shape)
    xhat = np.zeros_like(Y)
    for t, s in enumerate(SIGMAS):
        for r in range(R):
            props = roster_proposals(ops, roster, Y[:, r], s, aud_mask)
            xhat[:, r] = np.einsum('nk,nkp->np', alloc_fn(r, Y[:, r], s), props)
        if t + 1 < len(SIGMAS):
            Y = xhat + (SIGMAS[t + 1] / s) * (Y - xhat)
    return xhat


def run_item(arm, seed, tau):
    w, ops0, roster, pre, post, ex = build(arm, seed)
    K, M, R = len(ops0), len(roster), len(pre)
    aud = ex['aud_mask']
    methods = methods_for(arm)
    d = R + K + R * K + 1
    st = {}
    for m in methods:
        st[m] = dict(ops=[(V.copy(), l.copy()) for V, l in ops0], C=[(V * l) @ V.T for V, l in ops0],
                     gov=Gov2(R, M, tau=tau), router=Router2(R + 1 if 'region' in m else d, M, tau=tau, forget=0.9 if m.endswith('_slow') else 0.7),
                     game=GovGame(R, M, m[4:]) if m in ('gov_nash', 'gov_arank') else None,
                     trust=1.0, revised=False, revised_at=None, trust_curve=[], top62=None)
    rec_m = {m: dict(curve=[], worst=[], serve_old=[], conc=[]) for m in methods}
    t0 = time.time()
    for e in range(E):
        mixes = pre if e < H else post
        ep_rng = np.random.default_rng([seed, 1, e])
        X0 = np.stack([draw(w, ep_rng, mixes[r], B) for r in range(R)], 1)
        pr_rng = np.random.default_rng([seed, 2, e])
        probes = []
        for r in range(R):
            Xp = draw(w, pr_rng, mixes[r], NPROBE)
            sg = pr_rng.choice(SIGMAS, size=NPROBE)
            probes.append((Xp, Xp + sg[:, None] * pr_rng.standard_normal(Xp.shape), sg))
        U = pr_rng.random((R, NPROBE, M))        # observation draws (mnar) and evaluator draws
        for m in methods:
            s_ = st[m]
            ops, gov, router, game = s_['ops'], s_['gov'], s_['router'], s_['game']
            if m == 'gov_reset_rev' and e == H or m == 'gov_reset_mid' and e == MID:
                gov.reset_grants()
            if m == 'gov_reset_mid' or m == 'gov':
                if e == MID - 1:
                    s_['top62'] = np.argmax(gov.g, 1).tolist()

            def feats(Y, r, s, ops=ops, m=m):
                F = router_features(ops, Y, r, R, 0.0)
                F[:, -1] = np.asarray(s) ** 2
                return np.hstack([F[:, :R], F[:, -1:]]) if 'region' in m else F

            if m == 'fixed':
                fn = lambda r, Y, s: np.full((len(Y), M), 1.0 / M)
            elif m == 'oracle':
                fn = lambda r, Y, s, mixes=mixes: np.tile(np.eye(M)[int(np.argmax(mixes[r][:K]))]
                                                          if np.argmax(mixes[r]) < K else np.full(M, 1.0 / M), (len(Y), 1))
            elif m.startswith('router'):
                fn = lambda r, Y, s, router=router, feats=feats: router.gate(feats(Y, r, np.full(len(Y), s)))
            elif game is not None:
                fn = lambda r, Y, s, game=game: np.tile(game.g[r], (len(Y), 1))
            else:
                fn = lambda r, Y, s, gov=gov: np.tile(gov.g[r], (len(Y), 1))
            xhat = chain(ops, roster, X0, np.random.default_rng([seed, 3, e]), fn, aud)
            per_r = np.mean((xhat - X0) ** 2, axis=(0, 2))
            rec_m[m]['curve'].append(float(per_r.mean()))
            rec_m[m]['worst'].append(float(per_r.max()))
            Ym = X0 + 0.6 * np.random.default_rng([seed, 4, e]).standard_normal(X0.shape)
            used = np.stack([fn(r, Ym[:, r], 0.6).mean(0) for r in range(R)])   # (R, M)
            opw = np.zeros((R, K))
            for j, k in enumerate(roster):
                if k >= 0:
                    opw[:, k] += used[:, j]
            rec_m[m]['conc'].append(float(opw.max(1).mean()))
            if e >= H:
                rec_m[m]['serve_old'].append(float(np.mean([opw[r, int(np.argmax(pre[r]))] for r in range(R)])))
            if m in ('fixed', 'oracle'):
                continue
            audit(arm, m, s_, e, seed, probes, U, used, ops, roster, aud, feats, R, M, K, tau)
            if arm.startswith('train'):
                for k in range(K):
                    for r in range(R):
                        Xr = draw(w, np.random.default_rng([seed, 6, e, r]), mixes[r], 32)
                        s_['C'][k] = s_['C'][k] + ex['rho'] * opw[r, k] * (Xr.T @ Xr / 32 - s_['C'][k])
                    ops[k] = fit_operator_cov(s_['C'][k], ex['cap'])
    rec = {'arm': arm, 'tau': tau, 'seed': seed, 'secs': round(time.time() - t0, 1)}
    for m in methods:
        c, wc = np.array(rec_m[m]['curve']), np.array(rec_m[m]['worst'])
        so = rec_m[m]['serve_old']
        rec[m] = {'pre': float(c[H - 10:H].mean()), 'post': float(c[H:].mean()), 'last10': float(c[-10:].mean()),
                  'worst_pre': float(wc[H - 10:H].mean()), 'worst_post': float(wc[H:].mean()),
                  'post_after_mid': float(c[MID:].mean()),
                  'serve_old_last10': float(np.mean(so[-10:])), 'conc_last10': float(np.mean(rec_m[m]['conc'][-10:]))}
        s_ = st[m]
        if s_['trust_curve']:
            rec[m]['trust_pre'] = float(np.mean(s_['trust_curve'][H - 10:H]))
            rec[m]['trust_post'] = float(np.mean(s_['trust_curve'][-10:]))
            rec[m]['revised_at'] = s_['revised_at']
        if s_['top62'] is not None:
            g = s_['gov'].g
            rec[m]['top_return'] = float(np.mean(np.argmax(g, 1) == np.array(s_['top62'])))
    return rec


def audit(arm, m, s_, e, seed, probes, U, used, ops, roster, aud, feats, R, M, K, tau):
    """Build this method's audit records for episode e and update it. The
    records are usable from episode e+1, since the chain above already ran."""
    gov, router, game = s_['gov'], s_['router'], s_['game']
    is_router = m.startswith('router')
    regs, Fs, Ss, Ws, duels = [], [], [], [], []
    agree = []
    for r in range(R):
        Xp, Yp, sg = probes[r]
        F = feats(Yp, r, sg)
        P = roster_proposals(ops, roster, Yp, sg, aud)                   # (n, M, p)
        S = np.mean((P - Xp[:, None]) ** 2, 2)                           # truth, all coordinates
        W = np.ones_like(S)
        if arm.startswith('cycles'):
            rng = np.random.default_rng([seed, 5, e, r])
            for j in range(NPROBE):
                a, b = rng.choice(M, 2, replace=False)
                if roster[a] == roster[b]:
                    duels.append((r, a, b, True)); la = lb = 0.5
                else:
                    win = S[j, a] < S[j, b]
                    duels.append((r, a, b, False) if win else (r, b, a, False))
                    la, lb = float(not win), float(win)
                obs = np.full(M, np.nan); obs[a], obs[b] = la, lb
                regs.append(r); Fs.append(F[j]); Ss.append(obs); Ws.append(np.ones(M))
            continue
        if arm == 'mnar':
            z = (S - S.mean(0)) / (S.std(0) + 1e-9)
            prop = np.clip(sigmoid(-BETA[None] * z), 0.02, 1.0)
            seen = U[r] < prop
            S = np.where(seen, S, np.nan)
            if m.endswith('_ipw'):
                W = 1.0 / prop
        elif arm == 'zero':
            S = np.where(np.arange(M)[None] == r, S, np.nan)
        elif arm.startswith('eval'):
            S, W, ag = eval_records(arm, m, s_, r, Xp, Yp, sg, P, S, U[r], used[r], F, router, gov, e)
            agree.extend(ag)
        for j in range(NPROBE):
            regs.append(r); Fs.append(F[j]); Ss.append(S[j]); Ws.append(W[j])
    if game is not None:
        game.update_duels(duels)
        return
    regs, Fs, Ss, Ws = np.array(regs), np.array(Fs), np.array(Ss), np.array(Ws)
    if is_router:
        router.update_w(Fs, Ss, Ws)
    else:
        gov.update_w(regs, Ss, Ws)
    if arm.startswith('eval'):
        fl = org_flags(m)
        # meta-evaluation: how often the degraded evaluator picks the same best
        # member as the independent one, on the probes both scored
        if agree:
            s_['trust'] = 0.7 * s_['trust'] + 0.3 * float(np.mean(agree))
        s_['trust_curve'].append(s_['trust'])
        if fl['rev'] and not s_['revised'] and e >= 5 and s_['trust'] < REVISE_AT:
            s_['revised'], s_['revised_at'] = True, e


def eval_records(arm, m, s_, r, Xp, Yp, sg, P, S_true, u, used_r, F, router, gov, e=0):
    """LEAD-350's evaluator. Slots 0..5 are scored by the degraded evaluator
    of the regime, slots 6..7 independently (truth, every coordinate). With
    challenge, the two independent scorings go instead to the two degraded
    records the incumbent's margin most depends on. Returns the records'
    scores and weights, and for each independently scored probe whether the
    degraded evaluator, which scored it too, picked the same best member
    (for meta-evaluation). In the `_scarce` arms one slot per region, every
    fourth episode, is scored independently, and all the others by the
    degraded evaluator."""
    fl = org_flags(m)
    regime = arm.split('_')[1]
    n_gold = (1 if e % 4 == 0 else 0) if '_scarce' in arm else N_GOLD
    rev = s_['revised']
    n = len(Xp)
    if regime == 'full':
        D = S_true.copy()
    elif regime == 'incomplete':
        mask = np.ones(Xp.shape[1]) if rev else (np.arange(Xp.shape[1]) < Xp.shape[1] // 2).astype(float)
        D = np.sum((P - Xp[:, None]) ** 2 * mask[None, None], 2) / mask.sum()
    elif regime == 'endogenous':
        g = router.gate(F) if m.startswith('router') else np.tile(gov.g[r], (n, 1))
        comb = np.einsum('nk,nkp->np', g, P)                    # the system's own output
        lam = LAM_REVISED if rev else LAM_ENDO
        T = lam * Xp + (1 - lam) * comb
        D = np.mean((P - T[:, None]) ** 2, 2)
    elif regime == 'contested':
        share = np.clip(used_r, 1e-9, None); share = share / share.sum()
        ev = np.minimum(np.searchsorted(np.cumsum(share), u[:, 0]), len(share) - 1)   # funded evaluator
        D = S_true * (1 + BIAS)
        D[np.arange(n), ev] = np.nan if rev else S_true[np.arange(n), ev] * (1 - BIAS)
    # which N_GOLD of the 8 probes are scored independently instead
    gold = np.zeros(n, bool)
    if fl['chal']:
        # challenge: the members other than the incumbent contest the verdicts
        # the incumbent's margin most depends on; those go to the independent
        # evaluator in place of two random slots
        inc = int(np.argmax(used_r))
        Dc = np.where(np.isnan(D), np.inf, D)
        margin = np.min(np.delete(Dc, inc, 1), 1) - Dc[:, inc]
        gold[np.argsort(-margin, kind='stable')[:n_gold]] = True
    else:
        gold[n - n_gold:n] = n_gold > 0
    deg = ~gold
    S = np.where(gold[:, None], S_true, D)
    W = np.ones_like(S)
    W[deg] = 0.0 if fl['gold'] else (s_['trust'] if fl['meta'] else 1.0)
    return S, W, (pick_agreement(D[gold], S_true[gold]).tolist() if gold.any() else [])


def pick_agreement(D, T):
    """Per probe, the chance that the degraded evaluator, breaking ties at
    random, picks the member the independent evaluator scores best."""
    Dc = np.where(np.isnan(D), np.inf, D)
    best = np.argmin(T, 1)
    tied = np.isclose(Dc, Dc.min(1, keepdims=True), rtol=1e-12, atol=0)
    return tied[np.arange(len(T)), best] / tied.sum(1)


def main():
    arms = ARMS if len(sys.argv) < 2 else [a for a in ARMS if a.startswith(sys.argv[1])]
    seeds = SEEDS if len(sys.argv) < 3 else SEEDS[:int(sys.argv[2])]
    done = set()
    if not os.path.exists(OUT) and os.path.exists(OUT + '.gz'):   # the committed copy
        with gzip.open(OUT + '.gz', 'rt') as f, open(OUT, 'w') as g:
            g.write(f.read())
    if os.path.exists(OUT):
        for line in open(OUT):
            j = json.loads(line); done.add((j['arm'], j['tau'], j['seed']))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    for arm in arms:
        for tau in ARM_TAUS.get(arm, TAUS):
            for seed in seeds:
                if (arm, tau, seed) in done:
                    continue
                rec = run_item(arm, seed, tau)
                with open(OUT, 'a') as f:
                    f.write(json.dumps(rec) + '\n')
                print(arm, tau, seed, rec['secs'], {m: round(rec[m]['post'], 4) for m in rec
                                                    if isinstance(rec[m], dict)}, flush=True)


if __name__ == '__main__':
    main()
