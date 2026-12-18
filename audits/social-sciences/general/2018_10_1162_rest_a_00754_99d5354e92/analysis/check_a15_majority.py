import math

# Appendix Table A15, wage-bill shares (panels B1 OLS and B2 IV in the table;
# called panels C and D in Section 4.4 text). Coefficients (SEs), transcribed:
# columns are without country trends, then with country trends.
data = {
    "high OLS": [(1.99, 1.52), (4.62, 1.29)],
    "high IV": [(6.34, 2.43), (6.72, 1.94)],
    "low OLS": [(1.00, 3.00), (-2.70, 1.48)],
    "low IV": [(-5.89, 4.32), (-7.88, 2.72)],
}

def p_norm(t):
    return math.erfc(abs(t) / math.sqrt(2))

total = 0
sig5 = 0
for group, vals in data.items():
    for coef, se in vals:
        t = coef / se
        p = p_norm(t)
        total += 1
        is_sig = p < 0.05
        sig5 += is_sig
        print(f"{group}: coef={coef:.2f} se={se:.2f} t={t:.2f} p={p:.3f} significant_at_5pct={is_sig}")

print(f"significant at 5pct: {sig5} of {total}")
print(f"majority at 5pct would require at least 5 of 8: {sig5 >= 5}")
high_sig = sum(p_norm(c / s) < 0.05 for c, s in data["high OLS"] + data["high IV"])
low_sig = sum(p_norm(c / s) < 0.05 for c, s in data["low OLS"] + data["low IV"])
print(f"high-skilled significant: {high_sig} of 4; low-skilled significant: {low_sig} of 4")
print("low OLS without country trends is positive (+1.00), opposite to the claimed shift away from low-skilled")
