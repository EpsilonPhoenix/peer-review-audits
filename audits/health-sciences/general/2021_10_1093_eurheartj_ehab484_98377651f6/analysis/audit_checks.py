"""Standalone audit checks for Sections 4.3-4.5, 5 and 6 (hardcoded paper numbers)."""
# RR/HR/OR -> percent conversions stated in guideline
checks = [
    ("salt RR 0.80 -> 20% reduction", (1-0.80)*100, 20),
    ("fibre CAD RR 0.91 -> 9% lower", (1-0.91)*100, 9),
    ("fibre stroke RR 0.84 -> 16% lower", (1-0.84)*100, 16),
    ("fibre T2DM RR 0.94 -> 6% lower", (1-0.94)*100, 6),
    ("SUPRIM HR 0.59 -> 41% lower", (1-0.59)*100, 41),
    ("varenicline RR 2.6 > two-fold", 2.6 > 2, True),
]
for name, got, exp in checks:
    ok = (round(got, 6) == exp) if isinstance(exp, (int, float)) and not isinstance(exp, bool) else (got == exp)
    print(name, "got", round(got, 6) if isinstance(got, float) else got, "expected", exp, "OK" if ok else "MISMATCH")

# Physical activity equivalence: 150-300 moderate vs 75-150 vigorous
print("PA low endpoint ratio", 150/75, "high endpoint ratio", 300/150)

# Table 7 contiguity (integer ranges)
hr = [(57,63),(64,76),(77,95)]
rpe = [(10,11),(12,13),(14,17)]
print("HRmax ranges contiguous:", all(hr[i][1]+1==hr[i+1][0] for i in range(len(hr)-1)))
print("RPE ranges contiguous:", all(rpe[i][1]+1==rpe[i+1][0] for i in range(len(rpe)-1)))

# Alcohol C5: 100 g/week in 8-14 g drinks, and per day
print("Alcohol 100g/week =", 100/7, "g/day;", 100/14, "to", 100/8, "drinks/week at 14g and 8g per drink")

# Fruit/vegetable servings in Table 8 (200g) vs serving sizes in text (77g fruit, 80g veg)
print("Fruit servings in 200g:", 200/77, "Vegetable servings in 200g:", 200/80)

# Forensics sample-drift triage (hardcoded raw matches)
print("Forensics: '42 Patients' is reference 42 followed by next sentence 'Patients...';")
print("775,385 is title of reference 42 (Peters et al.) in bibliography -> cross-study parser artifact, not attrition")

# Reference 440 mismatch (hardcoded extracted strings)
claim = "eating fish two to four times a week is associated with a 6% lower risk of stroke.440"
bib440 = "Vitamin D and risk of cause-specific death: systematic review and meta-analysis"
print("Ref440 claim mentions fish/week:", ("fish" in claim and "times a week" in claim))
print("Ref440 bibliography title mentions fish/week:", ("fish" in bib440.lower()))
print("Ref440 mismatch confirmed:", ("fish" in claim) and ("fish" not in bib440.lower()))
