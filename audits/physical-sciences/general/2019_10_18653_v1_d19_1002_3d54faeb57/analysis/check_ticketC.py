# Numbers hardcoded from the paper: Appendix Table 5 lambda sweep (lambda, F1, TVD, JSD),
# and Table 4 winners. Selection rule stated in Section 4: highest F1 among models with
# instance-average JSD at least 0.4, with all analysis performed on the test set. No file reads.
sweeps = {
    "Diabetes": [(0,0.779,0.012,0.098),(1e-5,0.769,0.011,0.098),(2e-5,0.770,0.011,0.098),(4e-5,0.780,0.012,0.162),(5e-5,0.781,0.012,0.209),(1e-4,0.781,0.016,0.385),(2e-4,0.775,0.015,0.409),(5e-4,0.759,0.029,0.494),(0.001,0.690,0.051,0.646),(0.005,0.645,0.067,0.693),(0.01,0.643,0.069,0.693)],
    "Anemia": [(0,0.936,0.008,0.056),(1e-4,0.937,0.009,0.090),(2e-4,0.938,0.010,0.194),(3.5e-4,0.936,0.014,0.387),(5e-4,0.942,0.017,0.481),(0.001,0.938,0.030,0.576),(0.002,0.895,0.068,0.666),(0.004,0.888,0.074,0.690),(0.005,0.875,0.079,0.692),(0.01,0.872,0.086,0.693)],
    "SST": [(0,0.816,0.032,0.075),(1e-5,0.822,0.030,0.042),(5e-5,0.824,0.031,0.080),(1e-4,0.823,0.032,0.064),(5e-4,0.828,0.031,0.100),(5.2e-4,0.827,0.036,0.150),(5.25e-4,0.823,0.036,0.514),(5.35e-4,0.814,0.039,0.420),(5.5e-4,0.809,0.040,0.505),(6e-4,0.813,0.039,0.513),(7.5e-4,0.811,0.037,0.518),(0.001,0.815,0.038,0.623),(0.01,0.821,0.036,0.624),(0.1,0.811,0.047,0.653),(0.5,0.799,0.061,0.652),(1,0.819,0.039,0.624)],
    "IMDb": [(0,0.906,0.011,0.043),(1e-4,0.907,0.011,0.027),(2e-4,0.906,0.012,0.059),(4e-4,0.906,0.015,0.202),(5e-4,0.905,0.016,0.141),(7e-4,0.902,0.015,0.309),(8e-4,0.906,0.014,0.405),(0.001,0.905,0.022,0.615),(0.005,0.888,0.038,0.691),(0.01,0.885,0.039,0.691)],
}

parts = []
for ds in ["Diabetes", "Anemia", "SST", "IMDb"]:
    elig = [r for r in sweeps[ds] if r[3] >= 0.4]
    f1s = sorted((r[1] for r in elig), reverse=True)
    parts.append(f"{ds} n={len(elig)} winner F1 {f1s[0]:.3f} margin over runner-up {round(f1s[0]-f1s[1],3):.3f}")
print("Eligible models (JSD>=0.4) and winner margin over runner-up: " + "; ".join(parts))

sst = {r[0]: r for r in sweeps["SST"]}
a, b, c = sst[5.2e-4], sst[5.25e-4], sst[5.35e-4]
print(f"SST sweep around Table 4 winner: lambda {a[0]:.2e} JSD {a[3]:.3f} TVD {a[2]:.3f}; lambda {b[0]:.2e} JSD {b[3]:.3f} TVD {b[2]:.3f}; lambda {c[0]:.2e} JSD {c[3]:.3f} TVD {c[2]:.3f}")
pct = (5.25e-4 - 5.2e-4) / 5.2e-4 * 100
print(f"SST JSD jump for {pct:.2f}% lambda increase (5.2e-04 to 5.25e-04): {round(b[3]-a[3],3):.3f}, with TVD unchanged at {b[2]:.3f}")

rows = sweeps["SST"]
jsd_down = sum(1 for x, y in zip(rows, rows[1:]) if y[3] < x[3])
tvd_down = sum(1 for x, y in zip(rows, rows[1:]) if y[2] < x[2])
print(f"SST sweep non-monotonic steps: JSD decreases on {jsd_down} of {len(rows)-1} steps, TVD decreases on {tvd_down} of {len(rows)-1} steps as lambda increases")
