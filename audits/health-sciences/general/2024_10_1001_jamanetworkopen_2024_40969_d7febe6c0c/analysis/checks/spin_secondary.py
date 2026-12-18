# Secondary outcomes highlighted in the Discussion/Conclusion as possible
# benefits: time per case and final-diagnosis correctness.
# For time differences the no-effect value is 0; for odds ratios it is 1.
time_rows = [
    ("Time overall (seconds)", -81.9, -195.1, 31.3, 0.15, 0),
    ("Time, more-than-monthly subgroup (seconds)", -140.0, -294.0, 13.0, 0.07, 0),
]
or_rows = [
    ("Final diagnosis ordinal (OR)", 1.4, 0.67, 2.8, 0.39, 1),
    ("Final diagnosis binary (OR)", 1.9, 0.9, 4.0, 0.10, 1),
]
for label, est, lo, hi, p, null in time_rows + or_rows:
    includes_null = lo <= null <= hi
    print(f"{label}: estimate={est}, 95% CI ({lo}, {hi}), reported p={p}, CI includes no-effect value {null}: {includes_null}")
print("All four highlighted secondary results are non-significant (p>0.05) and their CIs include no effect or the harm direction.")
