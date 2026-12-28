# Independent verification of Table 2 x Table 3 weighted mean and country percentages
# Paper: Churruca et al. (2021), Health Expectations, 10.1111/hex.13254

t2_t3 = [
    ("Musculoskeletal", 42, 28.4),
    ("Generic", 39, 54.7),
    ("Cancer", 32, 39.0),
    ("Gastrointestinal", 30, 14.2),
    ("Neurological", 25, 24.8),
    ("Mental health", 23, 254.1),
    ("Cardiovascular", 22, 16.7),
    ("Reproductive and maternal", 20, 24.5),
    ("Hearing and vision", 15, 15.0),
    ("Respiratory", 14, 34.7),
    ("Endocrine", 13, 11.5),
    ("Injuries and trauma", 10, 7.7),
    ("Infectious", 10, 8.7),
    ("Kidney and urinary", 7, 29.4),
    ("Skin", 7, 30.6),
    ("Oral", 4, 36.2),
    ("Blood and metabolic", 2, 47.0),
]

total_n = sum(n for _, n, _ in t2_t3)
weighted_sum = sum(n * mu for _, n, mu in t2_t3)
weighted_mean = weighted_sum / total_n
print(f"Table 2 sum: {total_n}")
print(f"Table 2 x Table 3 weighted mean: {weighted_mean:.2f} (rounding bound +/- 0.05 -> [{weighted_mean-0.05:.2f}, {weighted_mean+0.05:.2f}])")
print(f"Reported overall mean: 43.70 (diff = {weighted_mean - 43.70:+.2f} cites/yr, excess total = {weighted_sum - 43.70*total_n:.1f})")

# Country percentages: compare N=315 vs N=314
countries = [("USA", 147, 46.8), ("UK", 81, 25.8), ("Canada", 29, 9.2), ("Australia", 12, 3.8), ("Multi-country", 33, 10.5)]
for name, n, rep in countries:
    p315 = n / 315 * 100
    p314 = n / 314 * 100
    print(f"  {name:13s}: n={n:3d} | n/315={p315:5.2f}% ({round(p315,1):4.1f}%) | n/314={p314:5.2f}% ({round(p314,1):4.1f}%) | reported={rep:4.1f}%")
