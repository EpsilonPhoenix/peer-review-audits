# Hardcoded numbers from Section IX.D of the paper:
# word tests were performed on a database of 881 words, and a word
# error rate of 4.6% is reported (twice).
# A rate reported to one decimal place as 4.6% must lie in [4.55, 4.65).
n_words = 881
reported_pct = 4.6
counts_rounding_to_reported = [
    k for k in range(n_words + 1) if 4.55 <= 100 * k / n_words < 4.65
]
print(f"n_words={n_words}")
print(f"reported word error rate (%): {reported_pct}")
print(f"integer wrong-word counts rounding to {reported_pct}%: {counts_rounding_to_reported}")
for k in (40, 41):
    print(f"count={k} rate={100 * k / n_words:.4f}%")
