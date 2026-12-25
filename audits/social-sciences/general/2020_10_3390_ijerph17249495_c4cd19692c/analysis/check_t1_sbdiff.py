# Verify Satorra-Bentler scaled chi-square difference tests for Table 1
# Source: Table 1 in the paper ("Model fit indices for the different BAT models")
# Method note in paper: MLM maximum likelihood parameter estimation in Mplus 8.1;
# Table 1 footnote defines S-Bχ2 as Satorra–Bentler scaling factor for chi-square.
# Satorra-Bentler scaled difference test (Satorra & Bentler, 2001):
#   TRd = (T0*c0 - T1*c1) / cd,  cd = (p0*c0 - p1*c1)/(p0-p1)
# where T = scaled chi-square, c = scaling correction factor, p = df.
# All numbers below are hardcoded from Table 1.

def sbdiff(label, T0, c0, p0, T1, c1, p1, reported):
    cd = (p0 * c0 - p1 * c1) / (p0 - p1)
    trd = (T0 * c0 - T1 * c1) / cd
    raw_diff = T0 - T1
    print(f"{label}")
    print(f"  reported delta_chi2 = {reported}")
    print(f"  raw chi2 difference = {T0} - {T1} = {raw_diff:.2f}")
    print(f"  S-B scaled diff (TRd) = {trd:.2f}  (cd={cd:.4f})")
    print(f"  matches raw? {abs(raw_diff - reported) < 0.02}")
    print(f"  matches S-B? {abs(trd - reported) < 0.02}")
    print()

print("=== Table 1 chi-square difference checks ===\n")
# Model 4: chi2=1963.62, S-B factor=1.29, df=104
# Model 5: chi2=852.11,  S-B factor=1.30, df=103
# Model 5a: chi2=500.48, S-B factor=1.29, df=102
sbdiff("5a vs. 4 (reported 2413.39)", 1963.62, 1.29, 104, 500.48, 1.29, 102, 2413.39)
sbdiff("5a vs. 5 (reported 351.63)",   852.11, 1.30, 103, 500.48, 1.29, 102, 351.63)
# Reference: a row where the S-B scaled difference is reported correctly
sbdiff("5 vs. 4 (reported 5482.03) [reference, correct]", 1963.62, 1.29, 104, 852.11, 1.30, 103, 5482.03)
