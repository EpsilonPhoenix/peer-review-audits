# Standalone verification for Section 10.1 admissible-variables threshold.
# Numbers hardcoded from Section 10.1 / Figure 8 text:
# admissible empirical MCR = [1.77, 3.61]; 95% bootstrap CI = [1.62, 3.96]
# inadmissible empirical MCR = [1.00, 1.56]; 95% bootstrap CI = [1.00, 1.73]
adm_emp_low = 1.77
adm_emp_high = 3.61
adm_ci_low = 1.62
adm_ci_high = 3.96
inad_emp_high = 1.56
inad_ci_high = 1.73
claimed_adm_threshold = 1.77

correct_adm_threshold = adm_ci_low
gap = claimed_adm_threshold - correct_adm_threshold
rel_overstatement_pct = 100.0 * gap / correct_adm_threshold
counterexample = 1.70
counterexample_below_claimed = counterexample < claimed_adm_threshold
counterexample_inside_ci = adm_ci_low <= counterexample <= adm_ci_high
inad_correct_uses_ci = inad_ci_high != inad_emp_high

print(f"admissible empirical MCR = [{adm_emp_low}, {adm_emp_high}]")
print(f"admissible 95% bootstrap CI = [{adm_ci_low}, {adm_ci_high}]")
print(f"claimed 5% lower threshold = {claimed_adm_threshold}")
print(f"CI-based lower threshold = {correct_adm_threshold}")
print(f"gap = {claimed_adm_threshold} - {correct_adm_threshold} = {gap:.2f}")
print(f"relative overstatement = {rel_overstatement_pct:.2f}%")
print(f"counterexample value = {counterexample}")
print(f"counterexample below claimed threshold: {counterexample_below_claimed}")
print(f"counterexample inside reported 95% CI: {counterexample_inside_ci}")
print(f"inadmissible parallel claim uses CI upper {inad_ci_high}, not empirical upper {inad_emp_high}: {inad_correct_uses_ci}")
print(f"conclusion: values in [{adm_ci_low}, {claimed_adm_threshold}) are below the claimed threshold but inside the 95% CI, so the <0.05 claim for all values below {claimed_adm_threshold} is not supported")
assert gap > 0
assert counterexample_below_claimed and counterexample_inside_ci
