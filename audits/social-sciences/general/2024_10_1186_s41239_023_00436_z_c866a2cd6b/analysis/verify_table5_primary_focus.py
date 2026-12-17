# Table 5 in the paper: AI applications as the primary focus across reviews (n = 66).
# Counts and reported percentages below are copied directly from that table.
counts = {
    "General AIEd": 31,
    "Profiling and Prediction": 19,
    "Adaptive Systems and Personalisation": 18,
    "Assessment and Evaluation": 3,
    "Intelligent Tutoring Systems": 1,
}
reported_pct = {
    "General AIEd": 47.0,
    "Profiling and Prediction": 28.8,
    "Adaptive Systems and Personalisation": 27.3,
    "Assessment and Evaluation": 4.5,
    "Intelligent Tutoring Systems": 1.5,
}
N = 66
total_n = sum(counts.values())
total_pct = round(sum(reported_pct.values()), 1)
print(f"Reviews stated in Table 5 caption: {N}")
print(f"Sum of the five focus counts: {total_n}")
print(f"Excess assignments over 66 reviews: {total_n - N}")
print(f"Sum of reported percentages: {total_pct:.1f}%")
for label, n in counts.items():
    computed = round(100 * n / N, 1)
    print(f"{label}: n={n}, computed {computed:.1f}%, reported {reported_pct[label]:.1f}%")
print("A mutually exclusive primary-focus partition of 66 reviews must sum to 66 and 100.0%.")
