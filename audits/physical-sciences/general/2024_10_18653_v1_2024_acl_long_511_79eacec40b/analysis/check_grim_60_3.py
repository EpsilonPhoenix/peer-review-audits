# Number hardcoded from the paper: Table 5 (Section 5.3), COMPARING MEC+BPC
# accuracy is reported as 60.3%. The benchmark has 80 items (Section 4.1).
reported = 60.3
n = 80
possible = [(k, k * 100 / n) for k in range(n + 1)]
nearest = sorted(possible, key=lambda kv: abs(kv[1] - reported))[:4]
for k, pct in nearest:
    print(f"{k}/80 = {pct:.2f}% (distance to 60.3% = {abs(pct - reported):.2f} percentage points)")
print("Values rounding to 60.3% at 1 decimal lie in [60.25, 60.35); no multiple of 1.25 lies in that interval.")
