# Standalone verification of Section 3 (Trend and Time-Series Studies), para 2
# Severe periodontitis prevalence from Borrell et al. [29]: NHANES III -> 1999-2000
groups = {
    "Non-Hispanic blacks": (11.4, 6.8),
    "Mexican-Americans": (6.9, 4.6),
    "Non-Hispanic whites": (6.7, 3.8),
}
abs_reds = {g: round(a - b, 4) for g, (a, b) in groups.items()}
rel_reds = {g: round((a - b) / a * 100, 2) for g, (a, b) in groups.items()}
print("Absolute reductions (pp):", abs_reds)
print("Relative reductions (%):", rel_reds)
print("Ranked by absolute reduction:", sorted(abs_reds.items(), key=lambda x: -x[1]))
print("Ranked by relative reduction:", sorted(rel_reds.items(), key=lambda x: -x[1]))
assert abs_reds["Non-Hispanic whites"] > abs_reds["Mexican-Americans"]
print("CONFIRMED: NH whites (-2.9 pp) > Mexican-Americans (-2.3 pp), contradicting text order.")
