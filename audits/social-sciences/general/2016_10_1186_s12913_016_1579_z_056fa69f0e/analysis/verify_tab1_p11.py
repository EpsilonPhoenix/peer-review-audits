# Paper: 10.1186/s12913-016-1579-z, Table 1 "Amount of Time Allocated" (n=54)
rows = [
    ("0-3 months", 7, 14),
    ("6 months or less", 9, 18),
    ("6-12 months", 28, 49),
    ("> 1 year", 6, 12),
    ("Not applicable", 4, 8),
]
total_n = sum(k for _, k, _ in rows)
print(f"Sum of counts: {total_n} (Table 1 header n=54)")
print(f"Sum of reported %: {sum(p for _, _, p in rows)}%")
for label, k, p in rows:
    print(f"{label:18s}: k={k:2d}, rep={p:2d}%, k/54={k/54*100:5.2f}%, k/50={k/50*100:5.2f}%")
print(f"Text check '31 % (16/54)': 16/54 = {16/54*100:.2f}% (rounds to 30%, diff={16/54*100-31:+.2f} pp)")
