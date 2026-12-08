"""LEAD-361 readings: three small computations from published tables.

1. Recht et al. 2019 (LIT-3447), Table 1 and the published linear fits:
   does the original-to-new accuracy gap grow with original accuracy?
   Prototypical adaptive overfitting predicts it grows (diminishing
   returns on the fresh set); a slope of the fit above 1 means it shrinks.
2. Roelofs et al. 2019 (LIT-3494), Table 1: under the paper's null of an
   i.i.d. public/private split, how large is the sampling standard
   deviation of public minus private accuracy, and how many such
   deviations is the "about 1%" effect the paper reports?
3. Akhtar et al. 2026 (LIT-3453), equations (1)-(4): how the saturation
   index depends on test-set size n for a fixed top-k score spread, with
   the paper's default alpha = 0.5 and with alpha = 1 (nominal n).

Run:  python3 -I tables.py      (writes results.json beside this file)
Test: python3 -I -m pytest test_tables.py
"""
import json
import math
import os

import numpy as np

# Recht et al. 2019, Table 1 (original, new) top-1 accuracy, percent.
RECHT_IMAGENET = {
    "pnasnet_large_tf": (82.9, 72.2),
    "nasnetalarge": (82.5, 72.2),
    "resnet152": (78.3, 67.0),
    "inception_v3_tf": (78.0, 66.1),
    "densenet161": (77.1, 65.3),
    "vgg19_bn": (74.2, 61.9),
    "alexnet": (56.5, 44.0),
    "fv_64k": (35.1, 24.1),
}
RECHT_CIFAR10 = {
    "autoaug_pyramid_net_tf": (98.4, 95.5),
    "shake_shake_64d_cutout": (97.1, 93.0),
    "wide_resnet_28_10": (95.9, 89.7),
    "resnet_basic_110": (93.5, 85.2),
    "vgg_15_BN_64": (93.0, 84.9),
    "cudaconvnet": (88.5, 77.5),
    "random_features_256k_aug": (85.6, 73.1),
}
# Published fits over the full testbeds (Section 3.3): new = a * orig + b.
RECHT_FITS = {"imagenet": (1.11, -20.2), "cifar10": (1.69, -72.7)}

# Roelofs et al. 2019, Table 1: (submissions, n_public, n_private).
# Competition 7115's n_public is printed "53,0455"; read here as 530,455.
ROELOFS_T1 = {
    "5275": (35247, 249344, 249343),
    "3788": (24532, 59657, 139199),
    "7634": (24263, 3171, 155365),
    "7115": (5859, 530455, 1237727),
}


def gap_slope(pairs):
    """OLS slope of (orig - new) on orig, both in percent."""
    orig = np.array([p[0] for p in pairs], dtype=float)
    gap = orig - np.array([p[1] for p in pairs], dtype=float)
    slope, intercept = np.polyfit(orig, gap, 1)
    return float(slope), float(intercept)


def fit_gap(a, b, acc):
    """Gap orig - new implied by the published fit new = a*orig + b."""
    return acc - (a * acc + b)


def null_sd_diff(p, n1, n2):
    """Sampling SD of acc_public - acc_private for a fixed submission whose
    errors are split at random (binomial approximation), as a fraction."""
    return math.sqrt(p * (1.0 - p) * (1.0 / n1 + 1.0 / n2))


def saturation_index(s1, sk, n, alpha=0.5):
    """Akhtar et al. eqs. (1)-(4): S = exp(-R^2), R = (s1-sk)/SE_delta,
    SE_delta = sqrt(s1(1-s1)/n_eff + sk(1-sk)/n_eff), n_eff = n**alpha.
    Scores are fractions."""
    neff = float(n) ** alpha
    se = math.sqrt(s1 * (1 - s1) / neff + sk * (1 - sk) / neff)
    r = (s1 - sk) / se
    return math.exp(-r * r)


def main():
    out = {}
    out["recht_gap_slope_table1"] = {
        "imagenet": gap_slope(list(RECHT_IMAGENET.values())),
        "cifar10": gap_slope(list(RECHT_CIFAR10.values())),
    }
    out["recht_fit_gap"] = {
        name: {str(acc): round(fit_gap(a, b, acc), 2) for acc in (60, 70, 80, 90)}
        for name, (a, b) in RECHT_FITS.items()
    }
    rows = {}
    for cid, (_, n1, n2) in ROELOFS_T1.items():
        sd_half = null_sd_diff(0.5, n1, n2)
        sd_90 = null_sd_diff(0.9, n1, n2)
        rows[cid] = {
            "sd_pct_at_p0.5": round(100 * sd_half, 3),
            "sd_pct_at_p0.9": round(100 * sd_90, 3),
            "one_point_in_sd_at_p0.5": round(0.01 / sd_half, 1),
        }
    out["roelofs_null_sd"] = rows
    sat = {}
    for spread in (0.02, 0.05):
        for n in (100, 1000, 10000):
            for alpha in (0.5, 1.0):
                key = f"spread={spread},n={n},alpha={alpha}"
                sat[key] = round(saturation_index(0.90, 0.90 - spread, n, alpha), 4)
    out["akhtar_saturation_index"] = sat
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "results.json"), "w") as f:
        json.dump(out, f, indent=2, sort_keys=True)
    print(json.dumps(out, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
