# Section 7 exposure weights, eqs. (7.5)-(7.6) and the worked e=1 example.
# Paper definition: omega_{g,1} = N_g / (N_q + ... + N_{T-1})  (denominator excludes N_T).
# Worked example for tau_{omega,1} instead uses omega_{T-1,0} for the last cohort,
# whose definition omega_{g,0} = N_g / (N_q + ... + N_T) includes N_T.
# Illustrative counts: four cohorts q..T, each N_g = 10.
Ng = [10, 10, 10, 10]         # N_q, N_{q+1}, N_{T-1}, N_T
omega_g1 = [n / sum(Ng[:3]) for n in Ng[:3]]   # correct e=1 weights (eq. 7.6)
omega_last_as_printed = Ng[2] / sum(Ng)        # omega_{T-1,0} as printed in the e=1 example

weights_correct = omega_g1
weights_as_printed = omega_g1[:2] + [omega_last_as_printed]

print(f"correct omega_{{g,1}} weights: {[round(w, 4) for w in weights_correct]}, sum = {sum(weights_correct):.4f}")
print(f"last-cohort weight as printed (omega_{{T-1,0}}): {omega_last_as_printed:.4f} vs correct = {omega_g1[2]:.4f}")
print(f"weight sum using printed example: {sum(weights_as_printed):.4f}")
print(f"shortfall from 1: {1 - sum(weights_as_printed):.4f}")
