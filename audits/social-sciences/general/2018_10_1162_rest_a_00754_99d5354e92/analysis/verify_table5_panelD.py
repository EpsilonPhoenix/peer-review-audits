import math

# Table 5 (Graetz & Michaels): Share of hours replaceable coefficients and SEs
# Panel A benchmark 1993-2007: VA/H 1.153 (0.206), VA 0.802 (0.210), H -0.351 (0.204)
# Panel D non-adopters (2007), 27 obs:  VA/H -0.286 (1.030), VA -0.154 (1.469), H 0.132 (1.229)
# Reported p-values A vs D: 0.021, 0.262, 0.498
# Panel B (for method check): 0.912 (0.605), 0.872 (0.792), -0.041 (0.811); reported A vs B p: 0.679, 0.927, 0.687

def p_two_sided(z):
    return math.erfc(abs(z) / math.sqrt(2.0))

A = [(1.153, 0.206), (0.802, 0.210), (-0.351, 0.204)]
B = [(0.912, 0.605), (0.872, 0.792), (-0.041, 0.811)]
D = [( -0.286, 1.030), (-0.154, 1.469), (0.132, 1.229)]
p_rep_D = [0.021, 0.262, 0.498]
p_rep_B = [0.679, 0.927, 0.687]
labels = ["dln(VA/H)", "dln(VA)", "dln(H)"]

print("Panel B nested-subsample check: Var(diff)=Var(B)-Var(A) [B is a subset of A, same period]")
for j in range(3):
    diff = A[j][0] - B[j][0]
    se = math.sqrt(B[j][1] ** 2 - A[j][1] ** 2)
    print(f"{labels[j]}: diff={diff:.3f} se_diff={se:.4f} p={p_two_sided(diff/se):.4f} reported={p_rep_B[j]:.3f}")

print("\nPanel D: minimum possible se_diff = |SE_D - SE_A| (attained only at correlation = 1)")
for j in range(3):
    diff = A[j][0] - D[j][0]
    se_min = abs(D[j][1] - A[j][1])
    z_max = abs(diff) / se_min
    p_min = p_two_sided(z_max)
    se_ind = math.sqrt(A[j][1] ** 2 + D[j][1] ** 2)
    se_nested = math.sqrt(D[j][1] ** 2 - A[j][1] ** 2)
    print(f"{labels[j]}: diff={diff:.3f} se_min={se_min:.3f} max_|z|={z_max:.3f} min_possible_p={p_min:.4f} reported_p={p_rep_D[j]:.3f} feasible={p_rep_D[j] >= p_min}")
    print(f"  independent-SE p={p_two_sided(diff/se_ind):.4f} nested-SE p={p_two_sided(diff/se_nested):.4f}")

print("\nConclusion: all three reported A-vs-D p-values are below the smallest p-value any correlation can produce.")
