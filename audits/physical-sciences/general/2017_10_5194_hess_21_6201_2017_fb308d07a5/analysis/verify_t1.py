# Self-contained verification of Abstract/Section 3.3 claim vs Table 3 (p. 11)
# Source: Beck et al. (2017), HESS 21, 6201-6223, Table 3 & Section 3.3
table3 = {
    "All":           (8220, 0.27, 0.31),
    "Tropical (A)":  (289,  0.22, 0.26),
    "Dry (B)":       (384,  0.12, 0.12),
    "Temperate (C)": (3491, 0.27, 0.30),
    "Cold (D)":      (4041, 0.28, 0.33),
    "Polar (E)":     (14,   0.23, 0.19),
}
pct_best = {"GPCP-1DD V1.2": 1.6, "PERSIANN-CDR V1R1": 2.1}
for zone, (n, gpcp, pcdr) in table3.items():
    print(f"{zone:13s} n={n:4d}: GPCP-1DD={gpcp:.2f}, PERSIANN-CDR={pcdr:.2f}, diff={gpcp - pcdr:+.2f}")
print(f"Best-catchment share: GPCP-1DD={pct_best['GPCP-1DD V1.2']}%, PERSIANN-CDR={pct_best['PERSIANN-CDR V1R1']}%")
assert table3["All"][1] < table3["All"][2]
assert pct_best["GPCP-1DD V1.2"] < pct_best["PERSIANN-CDR V1R1"]
print("CONFIRMED: GPCP-1DD V1.2 < PERSIANN-CDR V1R1 in overall NSE (0.27 vs 0.31) and % best (1.6% vs 2.1%).")
