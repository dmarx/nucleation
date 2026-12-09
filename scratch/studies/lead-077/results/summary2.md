# LEAD-077 second run and LEAD-350: results

Held-out MSE after the reversal (episodes 42–83) unless named; `worst` is the worst region's. Per-τ tables give mean over seeds; comparisons are paired by seed, each method at its best pre-reversal τ.

## cycles_g

| τ | n | method | pre | post | worst_post | serve_old_last10 |
|---|---|---|---|---|---|---|
| 0.1 | 12 | fixed | 0.2085 | 0.2090 | 0.2517 | 0.3333 |
| 0.1 | 12 | oracle | 0.2318 | 0.2322 | 0.2795 | 0.0000 |
| 0.1 | 12 | gov_borda | 0.2150 | 0.2152 | 0.2593 | 0.2742 |
| 0.1 | 12 | gov_nash | 0.2135 | 0.2137 | 0.2576 | 0.2311 |
| 0.1 | 12 | gov_arank | 0.2136 | 0.2137 | 0.2575 | 0.2374 |
| 0.1 | 12 | router | 0.2038 | 0.2049 | 0.2463 | 0.2984 |
| 0.1 | 12 | router_region | 0.2208 | 0.2222 | 0.2679 | 0.2456 |
| 0.3 | 12 | fixed | 0.2085 | 0.2090 | 0.2517 | 0.3333 |
| 0.3 | 12 | oracle | 0.2318 | 0.2322 | 0.2795 | 0.0000 |
| 0.3 | 12 | gov_borda | 0.2099 | 0.2104 | 0.2529 | 0.2962 |
| 0.3 | 12 | gov_nash | 0.2135 | 0.2137 | 0.2576 | 0.2311 |
| 0.3 | 12 | gov_arank | 0.2136 | 0.2137 | 0.2575 | 0.2374 |
| 0.3 | 12 | router | 0.1948 | 0.1953 | 0.2341 | 0.3052 |
| 0.3 | 12 | router_region | 0.2113 | 0.2125 | 0.2557 | 0.2820 |

| A | B | criterion | A mean | B mean | A wins | mean A−B | p |
|---|---|---|---|---|---|---|---|
| gov_borda (τ 0.3) | router (τ 0.3) | post | 0.2104 | 0.1953 | 0/12 | +0.0151 | 0.000488 |
| gov_borda (τ 0.3) | router (τ 0.3) | worst_post | 0.2529 | 0.2341 | 0/12 | +0.0188 | 0.000488 |
| gov_nash (τ 0.1) | router (τ 0.3) | post | 0.2137 | 0.1953 | 0/12 | +0.0185 | 0.000488 |
| gov_nash (τ 0.1) | router (τ 0.3) | worst_post | 0.2576 | 0.2341 | 0/12 | +0.0235 | 0.000488 |
| gov_arank (τ 0.1) | router (τ 0.3) | post | 0.2137 | 0.1953 | 0/12 | +0.0184 | 0.000488 |
| gov_arank (τ 0.1) | router (τ 0.3) | worst_post | 0.2575 | 0.2341 | 0/12 | +0.0235 | 0.000488 |
| gov_nash (τ 0.1) | gov_borda (τ 0.3) | post | 0.2137 | 0.2104 | 0/12 | +0.0033 | 0.000488 |
| gov_nash (τ 0.1) | gov_borda (τ 0.3) | worst_post | 0.2576 | 0.2529 | 0/12 | +0.0047 | 0.000488 |
| gov_arank (τ 0.1) | gov_borda (τ 0.3) | post | 0.2137 | 0.2104 | 0/12 | +0.0033 | 0.000488 |
| gov_arank (τ 0.1) | gov_borda (τ 0.3) | worst_post | 0.2575 | 0.2529 | 0/12 | +0.0046 | 0.000488 |
| gov_nash (τ 0.1) | fixed (τ 0.1) | post | 0.2137 | 0.2090 | 0/12 | +0.0047 | 0.000488 |
| gov_nash (τ 0.1) | fixed (τ 0.1) | worst_post | 0.2576 | 0.2517 | 0/12 | +0.0059 | 0.000488 |
| gov_borda (τ 0.3) | fixed (τ 0.1) | post | 0.2104 | 0.2090 | 2/12 | +0.0014 | 0.0386 |
| gov_borda (τ 0.3) | fixed (τ 0.1) | worst_post | 0.2529 | 0.2517 | 4/12 | +0.0012 | 0.388 |
| gov_nash (τ 0.1) | router_region (τ 0.3) | post | 0.2137 | 0.2125 | 2/12 | +0.0013 | 0.0386 |
| gov_nash (τ 0.1) | router_region (τ 0.3) | worst_post | 0.2576 | 0.2557 | 4/12 | +0.0019 | 0.388 |
| gov_borda (τ 0.3) | router (τ 0.3) | post | 0.2104 | 0.1953 | 0/12 | +0.0151 | 0.000488 |
| gov_borda (τ 0.3) | router (τ 0.3) | worst_post | 0.2529 | 0.2341 | 0/12 | +0.0188 | 0.000488 |

## cycles_dup

| τ | n | method | pre | post | worst_post | serve_old_last10 |
|---|---|---|---|---|---|---|
| 0.1 | 3 | fixed | 0.2062 | 0.2123 | 0.2587 | 0.3333 |
| 0.1 | 3 | oracle | 0.2266 | 0.2264 | 0.2731 | 0.0000 |
| 0.1 | 3 | gov_borda | 0.2103 | 0.2150 | 0.2605 | 0.2527 |
| 0.1 | 3 | gov_nash | 0.2216 | 0.2238 | 0.2711 | 0.2738 |
| 0.1 | 3 | gov_arank | 0.2138 | 0.2179 | 0.2642 | 0.2752 |
| 0.1 | 3 | router | 0.2011 | 0.2084 | 0.2526 | 0.2979 |
| 0.1 | 3 | router_region | 0.2174 | 0.2207 | 0.2693 | 0.2474 |

| A | B | criterion | A mean | B mean | A wins | mean A−B | p |
|---|---|---|---|---|---|---|---|
| gov_borda (τ 0.1) | router (τ 0.1) | post | 0.2150 | 0.2084 | 0/3 | +0.0066 | 0.25 |
| gov_borda (τ 0.1) | router (τ 0.1) | worst_post | 0.2605 | 0.2526 | 0/3 | +0.0078 | 0.25 |
| gov_nash (τ 0.1) | router (τ 0.1) | post | 0.2238 | 0.2084 | 0/3 | +0.0154 | 0.25 |
| gov_nash (τ 0.1) | router (τ 0.1) | worst_post | 0.2711 | 0.2526 | 0/3 | +0.0185 | 0.25 |
| gov_arank (τ 0.1) | router (τ 0.1) | post | 0.2179 | 0.2084 | 0/3 | +0.0095 | 0.25 |
| gov_arank (τ 0.1) | router (τ 0.1) | worst_post | 0.2642 | 0.2526 | 0/3 | +0.0115 | 0.25 |
| gov_nash (τ 0.1) | gov_borda (τ 0.1) | post | 0.2238 | 0.2150 | 0/3 | +0.0088 | 0.25 |
| gov_nash (τ 0.1) | gov_borda (τ 0.1) | worst_post | 0.2711 | 0.2605 | 0/3 | +0.0107 | 0.25 |
| gov_arank (τ 0.1) | gov_borda (τ 0.1) | post | 0.2179 | 0.2150 | 0/3 | +0.0029 | 0.25 |
| gov_arank (τ 0.1) | gov_borda (τ 0.1) | worst_post | 0.2642 | 0.2605 | 0/3 | +0.0037 | 0.25 |
| gov_nash (τ 0.1) | fixed (τ 0.1) | post | 0.2238 | 0.2123 | 0/3 | +0.0115 | 0.25 |
| gov_nash (τ 0.1) | fixed (τ 0.1) | worst_post | 0.2711 | 0.2587 | 0/3 | +0.0124 | 0.25 |
| gov_borda (τ 0.1) | fixed (τ 0.1) | post | 0.2150 | 0.2123 | 1/3 | +0.0027 | 1 |
| gov_borda (τ 0.1) | fixed (τ 0.1) | worst_post | 0.2605 | 0.2587 | 1/3 | +0.0017 | 1 |
| gov_nash (τ 0.1) | router_region (τ 0.1) | post | 0.2238 | 0.2207 | 1/3 | +0.0031 | 1 |
| gov_nash (τ 0.1) | router_region (τ 0.1) | worst_post | 0.2711 | 0.2693 | 1/3 | +0.0018 | 1 |
| gov_borda (τ 0.1) | router (τ 0.1) | post | 0.2150 | 0.2084 | 0/3 | +0.0066 | 0.25 |
| gov_borda (τ 0.1) | router (τ 0.1) | worst_post | 0.2605 | 0.2526 | 0/3 | +0.0078 | 0.25 |

### Effect of duplication (cycles_dup − cycles_g, same seeds and τ, mean over τ and seeds)

| method | Δ post | Δ weight on specialist 0 and clones (last 10, region mean of operator share) |
|---|---|---|
| fixed | +0.0059 | +0.333 (Δ max share) |
| oracle | +0.0000 | +0.000 (Δ max share) |
| gov_borda | +0.0038 | -0.023 (Δ max share) |
| gov_nash | +0.0143 | +0.136 (Δ max share) |
| gov_arank | +0.0088 | +0.053 (Δ max share) |
| router | +0.0058 | +0.038 (Δ max share) |
| router_region | +0.0016 | -0.044 (Δ max share) |

## LEAD-350 at a glance (each at its best pre-reversal τ)

| regime | best governance | best plain router | best router with the procedures | gov_org vs gov_naive | gov_org vs best plain router | best gov vs best plain router | best gov vs best router with procedures |
|---|---|---|---|---|---|---|---|

