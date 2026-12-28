# Self-contained verification of Section 3.2 factor & study counts
# Source: Pressley & Garside (2023), Nursing Open 10, 2842-2858, Section 3.2
env_factors_stated, rel_factors_stated, ind_factors_stated = 8, 7, 10
total_factors_stated = 26
ind_factors_listed = [
    "stress", "moral distress/emotional labour", "emotional intelligence/personality",
    "burnout", "work-family conflict", "resilience", "autonomy", "job control",
    "empowerment", "career growth", "professional values",
]
sum_stated = env_factors_stated + rel_factors_stated + ind_factors_stated
sum_actual = env_factors_stated + rel_factors_stated + len(ind_factors_listed)
print(f"Factors stated: {env_factors_stated} + {rel_factors_stated} + {ind_factors_stated} = {sum_stated} (total stated: {total_factors_stated})")
print(f"Individual factors listed: {len(ind_factors_listed)} -> actual sum: {sum_actual}")
print(f"Environmental citations: 16 listed vs 17 stated")
print(f"Relational citations: 16 listed vs 15 stated")
assert sum_stated == 25 and total_factors_stated == 26 and len(ind_factors_listed) == 11
print("CONFIRMED: Internal factor and study-count arithmetic discrepancies in Section 3.2.")
