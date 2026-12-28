# Abstract: "Sixteen percent of articles failed to report the number of outcome events"
# Results & Table 2: 16 of 78 articles (33-26=7 dev+val, 45-36=9 val-only)
n_total = 78
n_missing = (33 - 26) + (45 - 36)
pct_missing = n_missing / n_total * 100
print(f"Missing events count: {n_missing} / {n_total} = {pct_missing:.2f}% (rounds to {round(pct_missing)}%)")
assert n_missing == 16 and round(pct_missing) == 21
print("CONFIRMED: 16 articles (21%) was misreported as 16% in the Abstract.")
