# scratch/manuscripts/character-that-changed-parties/analysis/survey.py
"""Survey figures of section 5 from the General Social Survey cumulative file (Stata, release 3a).

python -I survey.py --data DIR --out DIR     (DIR holds gss7224_r3a.dta)
Percentages are weighted by WTSSPS. se_design is a linearized standard error from the file's strata and
sampling units (VSTRAT, VPSU); the file has none before 1975, where each respondent is treated as a unit within the year.
"""
from itertools import product
from pathlib import Path

import fire
import numpy as np
import pandas as pd
import pyreadstat
from loguru import logger

HERE = Path(__file__).resolve().parent
PERIODS = {"1972-80": (1972, 1980), "1990-96": (1990, 1996)}
# item -> (variable, test for the answer counted)
ITEMS = {
    "would not vote for a Black president": ("racpres", lambda x: x == 2),
    "whites may keep Black people out (agree strongly or slightly)": ("racseg", lambda x: x <= 2),
    "oppose special help (4-5 of 5)": ("helpblk", lambda x: x >= 4),
    "government should not reduce income differences (5-7 of 7)": ("eqwlth", lambda x: x >= 5),
}
PRES, SEG = list(ITEMS)[:2]
COLUMNS = ["year", "race", "region", "region_7222", "partyid", "wtssps", "vstrat", "vpsu", "racpres", "racseg", "helpblk", "eqwlth"]


def load(data):
    path = next(Path(data).glob("*.dta"))
    _, meta = pyreadstat.read_dta(str(path), metadataonly=True, encoding="LATIN1")
    names = {c.lower(): c for c in meta.column_names}
    frames, _ = pyreadstat.read_dta(str(path), usecols=[names[c] for c in COLUMNS], encoding="LATIN1")
    frames.columns = [c.lower() for c in frames.columns]
    d = frames.apply(pd.to_numeric, errors="coerce").reset_index(drop=True)
    for item, (var, test) in ITEMS.items():
        d[item] = np.where(d[var].isna(), np.nan, test(d[var]).astype(float))
    d["stratum"] = d.vstrat.fillna(-d.year)
    d["psu"] = d.vpsu.where(d.vstrat.notna(), pd.Series(d.index, index=d.index))
    return d


def party(d, leaners):
    p = d.partyid
    if leaners:
        return np.select([p <= 2, p == 3, p.between(4, 6)], ["D", "I", "R"], default="")
    return np.select([p <= 1, p.between(2, 4), p.between(5, 6)], ["D", "I", "R"], default="")


def linear(frame, z):
    """Standard error of a sum of z over strata and sampling units, whole sample kept (domain estimate)."""
    units = z.groupby([frame.stratum, frame.psu]).sum()
    g = units.groupby(level=0)
    n, mean = g.transform("size"), g.transform("mean")
    keep = n > 1
    return float(np.sqrt((n / (n - 1).where(keep) * (units - mean) ** 2)[keep].sum()))


def share(frame, mask, y):
    """Weighted share of y among mask, its influence values, base."""
    m = mask & y.notna()
    w = frame.wtssps.where(m, 0.0)
    p = (w * y.fillna(0)).sum() / w.sum()
    return p, w * (y.fillna(0) - p) / w.sum(), int(m.sum()), float(w[m].sum() ** 2 / (w[m] ** 2).sum())


def row(frame, label, mask, y):
    p, z, n, eff = share(frame, mask, y)
    return {**label, "percent": 100 * p, "n": n, "se_design": 100 * linear(frame, z), "se_simple": 100 * (p * (1 - p) / eff) ** .5}, z


def gap(frame, label, a, b):
    d, se = b[0]["percent"] - a[0]["percent"], 100 * linear(frame, b[1] - a[1])
    return {**label, "difference": d, "se_design": se, "low95": d - 1.96 * se, "high95": d + 1.96 * se,
            "within_error": abs(d) < 1.96 * se}


def tabulate(d, region, leaners, variant):
    est, dif = [], []
    whites = (d.race == 1) & region
    pt = pd.Series(party(d, leaners), index=d.index)
    gaps = {}
    for per, (a, b) in PERIODS.items():
        f = d[d.year.between(a, b)]
        base, p = whites[f.index], pt[f.index]
        keep = {}
        for item, k in product(ITEMS, "DR"):
            r = keep[item, k] = row(f, {"variant": variant, "period": per, "question": item, "group": k}, base & (p == k), f[item])
            est.append(r[0])
        for item in ITEMS:
            g = gap(f, {"variant": variant, "period": per, "contrast": f"{item}: R minus D"}, keep[item, "D"], keep[item, "R"])
            gaps[item, per] = g
            dif.append(g)
        for k in "DR":
            given = [row(f, {"variant": variant, "period": per, "question": f"{SEG} | {name}", "group": k},
                         base & (p == k) & (f[PRES] == v), f[SEG]) for v, name in ((0, "yes to a Black president"), (1, "no to a Black president"))]
            est += [g[0] for g in given]
            dif.append(gap(f, {"variant": variant, "period": per, "contrast": f"{SEG}, {k}: no minus yes to a Black president"}, *given))
        for v, name in ((1, "holders"), (0, "others")):
            pair = {k: row(f, {"variant": variant, "period": per, "question": f"party of {name} of: {SEG}", "group": k},
                           base & (f[SEG] == v) & (p != ""), (p == k).astype(float)) for k in "DIR"}
            est += [x[0] for x in pair.values()]
            dif.append(gap(f, {"variant": variant, "period": per, "contrast": f"party of {name}: R minus D"}, pair["D"], pair["R"]))
    first, last = PERIODS
    for item in ITEMS:
        x, y = gaps[item, first], gaps[item, last]
        c, se = y["difference"] - x["difference"], (x["se_design"] ** 2 + y["se_design"] ** 2) ** .5
        dif.append({"variant": variant, "period": "change", "contrast": f"{item}: change in R minus D", "difference": c, "se_design": se,
                    "low95": c - 1.96 * se, "high95": c + 1.96 * se, "within_error": abs(c) < 1.96 * se})
    return est, dif


def main(data, out=HERE / "output"):
    d, out = load(data), Path(out)
    out.mkdir(parents=True, exist_ok=True)
    south, deep = d.region == 3, d.region_7222.isin([6, 7])
    est, dif = [], []
    for variant, region, lean in (("as in the text", south, True), ("without leaners", south, False),
                                  ("East and West South Central only", deep, True)):
        e, x = tabulate(d, region, lean, variant)
        est, dif = est + e, dif + x
        logger.info("done: {}", variant)
    years = [{"question": q, "period": per, "years": " ".join(str(int(y)) for y in sorted(d[d[q].notna() & d.year.between(a, b) & south & (d.race == 1)].year.unique()))}
             for q in ITEMS for per, (a, b) in PERIODS.items()]
    for name, t in (("survey_percentages", est), ("survey_differences", dif), ("survey_years", years)):
        pd.DataFrame(t).round(1).to_csv(out / f"{name}.csv", index=False)
        logger.info("wrote {}", out / f"{name}.csv")


if __name__ == "__main__":
    fire.Fire(main)
