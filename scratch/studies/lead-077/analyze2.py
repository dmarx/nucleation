"""Summarize results/runs2.jsonl into results/summary2.md.

Every comparison is paired by seed, each method at the gate temperature it
does best at BEFORE the reversal (chosen on pre-reversal error, never on the
scored post-reversal window). "A wins" counts seeds on which A had the lower
error; p is a two-sided sign test over the seeds that are not tied. The "best" of a family is the member with
the lowest pre-reversal error, each at its own best temperature.
"""
import gzip
import json
import os
from math import comb

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
_p = os.path.join(HERE, 'results', 'runs2.jsonl')
rows = [json.loads(l) for l in (open(_p) if os.path.exists(_p) else gzip.open(_p + '.gz', 'rt'))]
by_arm = {}
for r in rows:
    by_arm.setdefault(r['arm'], []).append(r)


def sign_p(w, n):
    k = min(w, n - w)
    return min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n)


def methods_of(ar):
    return [m for m in ar[0] if isinstance(ar[0][m], dict)]


def best_tau(ar, m):
    taus = sorted({r['tau'] for r in ar})
    return min(taus, key=lambda t: np.mean([r[m]['pre'] for r in ar if r['tau'] == t]))


def vals(ar, m, key, tau=None):
    t = best_tau(ar, m) if tau is None else tau
    return {r['seed']: r[m][key] for r in ar if r['tau'] == t and key in r[m]}


def best_of(ar, family):
    fam = [m for m in family if m in ar[0]]
    return min(fam, key=lambda m: np.mean(list(vals(ar, m, 'pre').values())))


def pair(ar, a, b, key='post'):
    A, Bv = vals(ar, a, key), vals(ar, b, key)
    s = sorted(set(A) & set(Bv))
    d = np.array([A[i] - Bv[i] for i in s])
    w, t = int(np.sum(d < -1e-12)), int(np.sum(np.abs(d) <= 1e-12))
    p = sign_p(w, len(d) - t) if len(d) > t else 1.0
    ties = f' ({t} tied)' if t else ''
    return (f'| {a} (τ {best_tau(ar, a)}) | {b} (τ {best_tau(ar, b)}) | {key} | {np.mean([A[i] for i in s]):.4f} | '
            f'{np.mean([Bv[i] for i in s]):.4f} | {w}/{len(d)}{ties} | {d.mean():+.4f} | {p:.3g} |')


HEAD = ['| A | B | criterion | A mean | B mean | A wins | mean A−B | p |', '|---|---|---|---|---|---|---|---|']
out = ['# LEAD-077 second run and LEAD-350: results', '',
       'Held-out MSE after the reversal (episodes 42–83) unless named; `worst` is the worst region\'s. '
       'Per-τ tables give mean over seeds; comparisons are paired by seed, each method at its best '
       'pre-reversal τ.', '']


def table(arm, extra=()):
    ar = by_arm[arm]
    ms = methods_of(ar)
    keys = ['pre', 'post', 'worst_post'] + list(extra)
    o = [f'## {arm}', '', '| τ | n | method | ' + ' | '.join(keys) + ' |', '|---|---|---|' + '---|' * len(keys)]
    for t in sorted({r['tau'] for r in ar}):
        rt = [r for r in ar if r['tau'] == t]
        for m in ms:
            cells = []
            for k in keys:
                v = [r[m][k] for r in rt if k in r[m] and r[m][k] is not None]
                cells.append(f'{np.mean(v):.4f}' if v else '')
            o.append(f'| {t} | {len(rt)} | {m} | ' + ' | '.join(cells) + ' |')
    return o + ['']


def comps(arm, pairs, keys=('post', 'worst_post')):
    ar = by_arm[arm]
    o = HEAD.copy()
    for a, b in pairs:
        if a in ar[0] and b in ar[0]:
            for k in keys:
                o.append(pair(ar, a, b, k))
    return o + ['']


# ---- cycles and duplication
for arm in ('cycles_g', 'cycles_dup'):
    if arm in by_arm:
        out += table(arm, ['serve_old_last10'])
        out += comps(arm, [('gov_borda', 'router'), ('gov_nash', 'router'), ('gov_arank', 'router'),
                           ('gov_nash', 'gov_borda'), ('gov_arank', 'gov_borda'), ('gov_nash', 'fixed'),
                           ('gov_borda', 'fixed'), ('gov_nash', 'router_region'),
                           (best_of(by_arm[arm], ['gov_borda', 'gov_nash', 'gov_arank']),
                            best_of(by_arm[arm], ['router', 'router_region']))])
if 'cycles_g' in by_arm and 'cycles_dup' in by_arm:
    out += ['### Effect of duplication (cycles_dup − cycles_g, same seeds and τ, mean over τ and seeds)', '',
            '| method | Δ post | Δ weight on specialist 0 and clones (last 10, region mean of operator share) |', '|---|---|---|']
    for m in methods_of(by_arm['cycles_g']):
        g = {(r['seed'], r['tau']): r[m] for r in by_arm['cycles_g']}
        dd = {(r['seed'], r['tau']): r[m] for r in by_arm['cycles_dup']}
        ks = sorted(set(g) & set(dd))
        out.append(f'| {m} | {np.mean([dd[k]["post"] - g[k]["post"] for k in ks]):+.4f} | '
                   f'{np.mean([dd[k]["conc_last10"] - g[k]["conc_last10"] for k in ks]):+.3f} (Δ max share) |')
    out.append('')

# ---- propensities
if 'mnar' in by_arm:
    out += table('mnar')
    out += comps('mnar', [('gov', 'router'), ('gov', 'router_region'), ('gov_ipw', 'router_ipw'),
                          ('gov_ipw', 'router_region_ipw'), ('gov_ipw', 'gov'), ('router_ipw', 'router')])
if 'zero' in by_arm:
    out += table('zero')
    out += comps('zero', [('gov', 'router'), ('gov', 'router_region'), ('gov', 'fixed'), ('router', 'fixed'),
                          ('router_region', 'fixed')])

# ---- grant reset
if 'full_reset' in by_arm:
    out += table('full_reset', ['post_after_mid'])
    out += comps('full_reset', [('gov_reset_rev', 'gov'), ('gov_reset_rev', 'router_region'), ('gov', 'router_region'),
                                ('gov', 'router')], keys=('post',))
    out += comps('full_reset', [('gov_reset_mid', 'gov')], keys=('post_after_mid',))

# ---- training
tr = [a for a in by_arm if a.startswith('train')]
if tr:
    RT = ['router', 'router_region', 'router_slow', 'router_region_slow']
    out += ['## Continued training, rate ρ and capacity swept', '',
            'Each method at its best pre-reversal τ. serve_old: operator weight still on each region\'s '
            'pre-reversal specialist, last 10 episodes. Reset: gov_reset_mid − gov after episode 63, and the '
            'share of regions whose top member returns after the reset.', '',
            '| arm | fixed | gov | router | router_region | router_slow | router_region_slow | best router | '
            'gov wins vs best router | gov serve_old | best router serve_old | reset cost | returns |',
            '|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    for arm in sorted(tr):
        ar = by_arm[arm]
        mp = lambda m, k='post': np.mean(list(vals(ar, m, k).values()))
        br = best_of(ar, RT)
        G, Rv = vals(ar, 'gov', 'post'), vals(ar, br, 'post')
        d = np.array([G[i] - Rv[i] for i in sorted(set(G) & set(Rv))])
        w = int(np.sum(d < 0))
        t = best_tau(ar, 'gov')
        rr = [r for r in ar if r['tau'] == t]
        dr = np.mean([r['gov_reset_mid']['post_after_mid'] - r['gov']['post_after_mid'] for r in rr])
        ret = np.mean([r['gov_reset_mid']['top_return'] for r in rr])
        out.append(f'| {arm} | {mp("fixed"):.4f} | {mp("gov"):.4f} (τ {t}) | ' + ' | '.join(f'{mp(m):.4f}' for m in RT) +
                   f' | {br} (τ {best_tau(ar, br)}) | {w}/{len(d)} (p {sign_p(w, len(d)):.2g}, {d.mean():+.4f}) | '
                   f'{mp("gov", "serve_old_last10"):.2f} | {mp(br, "serve_old_last10"):.2f} | {dr:+.4f} | {ret:.2f} |')
    out += [''] + HEAD
    for arm in sorted(tr):
        out += [f'| {arm}: ' + line[2:] for line in
                comps(arm, [('gov', 'router_region'), ('gov', 'router_region_slow'), ('gov', 'router_slow')],
                      keys=('post',))[2:-1]]
    out.append('')

# ---- LEAD-350
GOV = ['gov_naive', 'gov_gold', 'gov_org', 'gov_meta', 'gov_chal', 'gov_rev']
ROUT = ['router_naive', 'router_gold', 'router_region_naive', 'router_region_gold']
ROUT_ORG = ROUT + ['router_org', 'router_region_org']
summary350 = ['## LEAD-350 at a glance (each at its best pre-reversal τ)', '',
              '| regime | best governance | best plain router | best router with the procedures | '
              'gov_org vs gov_naive | gov_org vs best plain router | best gov vs best plain router | '
              'best gov vs best router with procedures |', '|---|---|---|---|---|---|---|---|']
for arm in [a + sfx for sfx in ('', '_scarce') for a in ('eval_full', 'eval_incomplete', 'eval_endogenous', 'eval_contested')]:
    if arm not in by_arm:
        continue
    ar = by_arm[arm]
    out += table(arm, ['trust_post'])
    bg, br, bro = best_of(ar, GOV), best_of(ar, ROUT), best_of(ar, ROUT_ORG)
    out += comps(arm, [('gov_org', 'gov_naive'), ('gov_meta', 'gov_naive'), ('gov_chal', 'gov_naive'),
                       ('gov_rev', 'gov_naive'), ('gov_gold', 'gov_naive'), ('gov_org', br), ('gov_org', 'router_org'),
                       ('gov_org', 'router_region_org'), ('router_org', 'router_naive'),
                       ('router_region_org', 'router_region_naive'), ('gov_org', 'gov_gold'),
                       ('router_region_org', 'router_region_gold'), (bg, br), (bg, bro)])
    rev = [r[m]['revised_at'] for r in ar for m in GOV + ROUT_ORG if m.endswith(('_org', '_rev'))]
    out += [f'Revisions: {sum(x is not None for x in rev)} of {len(rev)} runs of the methods that may revise; '
            f'median episode {np.median([x for x in rev if x is not None]) if any(x is not None for x in rev) else "—"}.', '']

    def short(a, b):
        A, Bv = vals(ar, a, 'post'), vals(ar, b, 'post')
        s = sorted(set(A) & set(Bv)); d = np.array([A[i] - Bv[i] for i in s]); w = int(np.sum(d < 0))
        return f'{w}/{len(d)}, {d.mean():+.4f}'
    mp = lambda m: np.mean(list(vals(ar, m, 'post').values()))
    summary350.append(f'| {arm[5:]} | {bg} {mp(bg):.4f} | {br} {mp(br):.4f} | {bro} {mp(bro):.4f} | '
                      f'{short("gov_org", "gov_naive")} | {short("gov_org", br)} | {short(bg, br)} | {short(bg, bro)} |')
out += summary350 + ['']

# ---- LEAD-350: each procedure alone, given to governance and to both routers
each = [a for a in by_arm if a.endswith('_each')]
if each:
    out += ['## Each procedure alone, scarce independent audits (8 seeds)', '']
    for arm in sorted(each):
        out += table(arm, ['trust_post'])
        out += comps(arm, [(f'gov_{p}', f'{r}_{p}') for p in ('meta', 'chal', 'rev') for r in ('router', 'router_region')])

open(os.path.join(HERE, 'results', 'summary2.md'), 'w').write('\n'.join(out) + '\n')
print('\n'.join(out))
