import math

# Paper: Lapitan et al. (2021), Education for Chemical Engineers, PMC7847201
# 1. Table 7 overall means (Entries 7.1-7.7)
che211_t7 = [4.47, 4.63, 4.11, 4.32, 4.27, 4.42, 3.91]
che216_t7 = [4.70, 4.65, 4.65, 4.48, 4.29, 4.35, 4.48]
m211 = sum(che211_t7) / len(che211_t7)
m216 = sum(che216_t7) / len(che216_t7)
print(f"CHE 211 7.1-7.7 computed mean: {m211:.4f} (rounds to {m211:.2f}) | reported: 4.23 | diff: {4.23 - m211:+.4f}")
print(f"CHE 216 7.1-7.7 computed mean: {m216:.4f} (rounds to {m216:.2f}) | reported: 4.53 | diff: {4.53 - m216:+.4f}")

# Control: Table 6 overall means (exact match)
che211_t6 = [4.07, 3.49, 3.75, 3.89, 3.59, 4.52]
che216_t6 = [4.55, 4.31, 4.51, 4.57, 4.47]
print(f"CHE 211 6.1-6.6 computed mean: {sum(che211_t6)/6:.4f} | reported: 3.88 (MATCH)")
print(f"CHE 216 6.1-6.5 computed mean: {sum(che216_t6)/5:.4f} | reported: 4.48 (MATCH)")

# 2. Percentage granularity checks (even allowing +/- 0.1 pp from summing two rounded 1-dp %s)
for label, pct, N in [("CHE 211 entry 3.4", 86.0, 91), ("CHE 216 entry 3.8", 83.81, 77)]:
    k_lo = math.floor(pct / 100 * N)
    k_hi = math.ceil(pct / 100 * N)
    print(f"{label}: reported={pct}% (N={N}) | nearest integers: k={k_lo} ({k_lo/N*100:.2f}%), k={k_hi} ({k_hi/N*100:.2f}%)")
    print(f"  min gap to any k/{N}: {min(abs(pct - k_lo/N*100), abs(pct - k_hi/N*100)):.2f} pp (cannot be explained by summing two 1-dp rounded %s)")
