"""Tables and pre-registered verdicts for arms.py's results (CASE-tmpxzjhu).

python3 -I arms_summary.py   prints per-model, per-level counts and each arm's
verdict under its rule. The rules are coded as PROGRESS.md states them.
"""
import json
import os
from collections import defaultdict

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
NEED = 10   # at least 10 of 12 seeds


def load():
    rows = {}
    with open(os.path.join(HERE, "arms_results.jsonl")) as fh:
        for line in fh:
            d = json.loads(line)
            rows[d["key"]] = d["result"]
    return rows


def instances(rows):
    """(instance name, level) -> list of per-seed dicts with verdict,
    separated, kappa, rho, tau, var ratio."""
    out = defaultdict(list)
    for key, r in rows.items():
        if "error" in r:
            out[("ERROR", key)].append(r)
            continue
        m, li = r["model"], r["level"]
        if m.startswith("kink"):
            for L, f in r["forms"].items():
                out[(f"{m}@{L}", li)].append(dict(
                    seed=r["seed"], verdict=f["form"]["verdict"], separated=f["separated"],
                    kappa=r["compensation"]["kappa"], rho=f["form"]["rho"],
                    tau_lo=f["form"]["tau_lo"], tau_hi=f["form"]["tau_hi"],
                    sd=np.sqrt(f["form"]["var_delta"]),
                    boot_ratio=(f["form"]["var_boot"] / f["form"]["var_delta"]) if f["form"]["var_delta"] > 0 else float("nan"),
                    s2=f["form"]["s2_prior"], q99=f["null"]["q99"], nnull=f["null"]["n"],
                    maxcont=f["max_containing_exploratory"],
                    vboot=f["form"]["verdict_with_boot_var_exploratory"],
                    D=r["D"], wander=r["X_range"]))
        else:
            fm = r["form"]
            out[(m, li)].append(dict(
                seed=r["seed"], verdict=fm["verdict"], separated=r.get("separated"),
                kappa=r.get("compensation", {}).get("kappa"), rho=fm["rho"],
                tau_lo=fm["tau_lo"], tau_hi=fm["tau_hi"], sd=np.sqrt(fm["var_delta"]),
                boot_ratio=(fm["var_boot"] / fm["var_delta"]) if fm["var_delta"] > 0 else float("nan"), s2=fm["s2_prior"],
                q99=r.get("null", {}).get("q99"), size=r["form_size"],
                n_locked=r.get("n_locked"), vboot=fm["verdict_with_boot_var_exploratory"],
                D=r["D"], true_rho=r.get("true_rho")))
    return out


def count(rows_, pred):
    return sum(1 for r in rows_ if pred(r))


def every_level(inst, name, pred):
    return all(count(inst[(name, li)], pred) >= NEED for li in range(3)), \
        [count(inst[(name, li)], pred) for li in range(3)]


def main():
    rows = load()
    inst = instances(rows)
    errs = [k for k in inst if k[0] == "ERROR"]
    print("items:", len(rows), "errors:", errs)
    names = sorted({k[0] for k in inst if k[0] != "ERROR"})
    print("\n## Per instance and level (medians over seeds; counts of 12)")
    for n in names:
        for li in range(3):
            rs = inst[(n, li)]
            if not rs:
                continue
            med = lambda f: float(np.nanmedian([r[f] for r in rs if r[f] is not None])) if any(r[f] is not None for r in rs) else None
            vc = {v: count(rs, lambda r, v=v: r["verdict"] == v) for v in ("clears", "depends", "fails")}
            sep = count(rs, lambda r: r["separated"]) if rs[0]["separated"] is not None else None
            k5 = count(rs, lambda r: r["kappa"] is not None and r["kappa"] >= 0.5) if rs[0]["kappa"] is not None else None
            print(f"{n:14s} L{li} D={rs[0]['D']:.5g} n={len(rs)} verdicts={vc} separated={sep} "
                  f"kappa>=0.5={k5} | med rho={med('rho'):.3g} sd={med('sd'):.3g} "
                  f"tau_lo={med('tau_lo'):.3g} tau_hi={med('tau_hi'):.3g} s2={med('s2'):.3g} "
                  f"q99={med('q99')} kappa={med('kappa')} boot/delta={med('boot_ratio'):.3g} "
                  + (f"size={med('size')} locked={med('n_locked')}" if 'size' in rs[0] else f"maxcont={med('maxcont'):.3g}")
                  + (f" true_rho={med('true_rho'):.3g}" if rs[0].get('true_rho') is not None else ""))

    k5 = lambda r: r["kappa"] is not None and r["kappa"] >= 0.5
    print("\n## Arm 1")
    pc_block, c1 = every_level(inst, "block", lambda r: r["verdict"] == "clears")
    pc_block_k, c2 = every_level(inst, "block", k5)
    pc_one, c3 = every_level(inst, "oneway", lambda r: r["verdict"] == "clears")
    ctrl1 = pc_block and pc_block_k and pc_one
    print("controls: block clears", c1, "block compensates", c2, "oneway clears", c3, "->", ctrl1)
    forms1 = ["cluster", "kink025@6.0", "kink025@12.0"]
    for f in forms1:
        dfeat, cd = every_level(inst, f, lambda r: k5(r) and r["verdict"] == "fails")
        sup, cs = every_level(inst, f, lambda r: k5(r) and r["verdict"] == "clears")
        print(f, "kappa>=0.5 & fails:", cd, "->", dfeat, "| kappa>=0.5 & clears:", cs, "->", sup)

    print("\n## Arm 2")
    ctrl2, c = every_level(inst, "block", lambda r: r["separated"])
    print("positive control block separated:", c, "->", ctrl2)
    neg_k, nk = every_level(inst, "negctl", lambda r: r["kappa"] < 0.5)
    neg_s, ns = every_level(inst, "negctl", lambda r: not r["separated"])
    print("negative control kappa<0.5:", nk, "->", neg_k, "| not separated:", ns, "->", neg_s)
    forms2 = ["cluster", "kink025@6.0", "kink025@12.0"]
    for f in forms2:
        dfeat, cd = every_level(inst, f, lambda r: k5(r) and not r["separated"])
        sup, cs = every_level(inst, f, lambda r: r["separated"])
        print(f, "kappa>=0.5 & not separated:", cd, "->", dfeat, "| separated:", cs, "->", sup)

    print("\n## Arm 3")
    ctrl3 = pc_block and pc_block_k
    print("positive control block clears & compensates:", ctrl3)
    ce, cc = every_level(inst, "diffusive", lambda r: r["verdict"] == "clears" and r["kappa"] < 0.5)
    print("diffusive counterexample (clears & kappa<0.5):", cc, "->", ce)

    print("\n## Exploratory: verdicts with the bootstrap variance")
    for n in ["cluster", "block", "oneway", "diffusive", "kink025@6.0", "kink025@12.0"]:
        print(n, [count(inst[(n, li)], lambda r: r["vboot"] == "clears") for li in range(3)], "clears")


if __name__ == "__main__":
    main()
