# Table 7 (printed), Internal Validation Cohort, OCSP subtypes.
# Cohort size from the column header is 5882. Subtype counts and reported percentages:
counts = [3327, 519, 1074, 962]
reported_pct = [56.6, 8.8, 18.3, 18.4]
labels = ["partial anterior", "total anterior", "lacunar", "posterior"]
n = 5882
for label, count, pct in zip(labels, counts, reported_pct):
    calc = 100 * count / n
    print(f"{label}: count={count} reported={pct}% calculated={calc:.2f}%")
print(f"sum of subtype counts = {sum(counts)} (cohort n = {n})")
print(f"sum of reported percentages = {sum(reported_pct):.1f}%")
print(f"posterior count 962 as percentage of 5882 = {100*962/5882:.2f}% (reported 18.4%)")
