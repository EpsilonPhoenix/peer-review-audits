# Verify Table 7 (BIE12-BIE14) Total(4 + 5) vs reported values
# Source: Khan et al. (2021), Sustainability 13(1), 57, Section 4.4, Table 7 (p. 12)
rows = [
    ("BIE12", 7.1, 13.0, 20.1, 28.8, 35.3, 15.8, 79.9),
    ("BIE13", 6.5,  8.2, 14.7, 25.0, 36.4, 23.9, 85.3),
    ("BIE14", 7.1,  6.0, 13.1, 21.7, 39.7, 25.5, 86.9),
]
print("Item  | SD+D | rep(1+2) | N(3) | A(4)+SA(5) | N+A+SA | rep(4+5) | Inflation")
for code, sd, d, rep12, n, a, sa, rep45 in rows:
    t12 = round(sd + d, 1)
    t45 = round(a + sa, 1)
    t345 = round(n + a + sa, 1)
    diff = round(rep45 - t45, 1)
    assert t12 == rep12, f"{code}: 1+2 mismatch"
    assert round(sd + d + n + a + sa, 1) == 100.0, f"{code}: row sum != 100"
    assert t345 == rep45 and diff > 20.0, f"{code}: unexpected inflation pattern"
    print(f"{code} | {t12:4.1f} | {rep12:8.1f} | {n:4.1f} | {t45:10.1f} | {t345:6.1f} | {rep45:8.1f} | +{diff:.1f} pp")
print("CONFIRMED: Table 7 BIE12-BIE14 Total(4+5) erroneously includes Neutral N(3).")
