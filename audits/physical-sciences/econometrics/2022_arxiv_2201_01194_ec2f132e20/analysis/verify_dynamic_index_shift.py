import numpy as np

# Definitions taken from the dynamic TWFE discussion:
# - Relative time R = t - G + 1, so R = 1 in the first treated period.
# - The omitted relative-time dummy is R = 0 (the period just before treatment).
# - Dynamic effects are written tau_s with s = t - g, s >= 0,
#   so the first treated period has s = 0.
# Constructed homogeneous-effect example satisfying that case:
# tau_0 = 2, tau_1 = 5, tau_2 = 9, tau_3 = 14 for every cohort.
tau_by_s = {0: 2.0, 1: 5.0, 2: 9.0, 3: 14.0}
periods = [1, 2, 3, 4, 5, 6]
cohorts = [3, 4, 5, None]  # None = never treated

rows = []
y = []
for cohort_index, g in enumerate(cohorts):
    for t in periods:
        if g is None:
            effect = 0.0
            rel = None
        else:
            s = t - g
            effect = tau_by_s.get(s, 0.0) if s >= 0 else 0.0
            rel = t - g + 1
        rows.append((cohort_index, t, rel))
        y.append(effect)

r_values = [-3, -2, -1, 1, 2, 3, 4]  # all R values except omitted R = 0
X = []
for cohort_index, t, rel in rows:
    unit_fe = [1.0 if cohort_index == k else 0.0 for k in range(len(cohorts))]
    time_fe = [1.0 if t == tt else 0.0 for tt in periods[1:]]
    rel_dummies = [1.0 if rel == r else 0.0 for r in r_values]
    X.append(unit_fe + time_fe + rel_dummies)

coef, _, _, _ = np.linalg.lstsq(np.array(X), np.array(y), rcond=None)
beta = {r: coef[-len(r_values) + i] for i, r in enumerate(r_values)}

for r in [1, 2, 3, 4]:
    s = r - 1
    print(f"beta_{r} = {beta[r]:.6f} (s = t-g = {s}, tau_{s} = {tau_by_s[s]:.6f})")
print(f"Claim beta_s = tau_s would predict beta_1 = tau_1 = {tau_by_s[1]:.6f}")
print(f"Estimated beta_1 = {beta[1]:.6f}, which equals tau_0 = {tau_by_s[0]:.6f}")
print("Correct mapping under R = t-G+1 is beta_{s+1} = tau_s")
