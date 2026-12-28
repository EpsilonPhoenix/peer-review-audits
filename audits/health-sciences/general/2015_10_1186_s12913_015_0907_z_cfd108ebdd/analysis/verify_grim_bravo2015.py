def grim_int(pct, n):
    lo, hi = (pct - 0.5) * n / 100.0, (pct + 0.5) * n / 100.0
    hits = [k for k in range(int(lo) - 1, int(hi) + 2) if 0 <= k <= n and round(100.0 * k / n) == pct]
    return hits, (100.0 * round(pct * n / 100) / n)

checks = [
    ("Female interviewees", 62, 19),
    ("Empirical in Europe", 68, 35),
    ("Empirical in North America", 17, 35),
    ("Empirical in Asia", 15, 35),
    ("Funnell cited %", 11, 67),
    ("Aujoulat/Anderson cited %", 6, 67),
    ("Lau/Gibson cited %", 5, 67),
    ("No cited def %", 38, 67),
]
for label, pct, n in checks:
    hits, nearest = grim_int(pct, n)
    print(f"{label:28s}: {pct:2d}% of N={n:2d} -> valid_k={hits}, nearest_rounded={nearest:.2f}% -> {'FAIL' if not hits else 'PASS'}")
