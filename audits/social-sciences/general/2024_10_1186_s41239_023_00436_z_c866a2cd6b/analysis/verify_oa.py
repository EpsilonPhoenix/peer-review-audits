# Open-access share reported for the corpus of 66 reviews.
# Findings (General publication characteristics) reports 67.6% and the
# Discussion reports 67.7% for the same corpus (n=66 throughout).
n = 66
reported = [67.6, 67.7]
matches = {r: [k for k in range(n + 1) if round(100 * k / n, 1) == r] for r in reported}
print("reported percentages:", reported)
print("matching counts out of 66:", matches)
for k in (44, 45):
    print(f"{k}/66 = {100 * k / 66:.4f}% rounds to {round(100 * k / 66, 1)}%")
print("No whole-number count out of 66 rounds to 67.6% or 67.7%:", all(not v for v in matches.values()))
