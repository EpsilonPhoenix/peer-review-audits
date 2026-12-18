# Hardcoded Kappa values from Table 1 (Compatibility, Trialability, Observability).
kappas = [1.00, 0.79, 0.68, 0.83, 0.82, 1.00, 0.66, 0.64, 0.88, 0.72, 0.80, 0.68, 0.72]
threshold = 0.61  # Section 3.2: themes below 0.61 were discussed, refined and re-coded until Kappa > 0.61
print(f"RQ1 Table 1 Kappa values checked: {len(kappas)}")
print(f"Minimum reported Kappa: {min(kappas):.2f}")
print(f"Values above the stated {threshold:.2f} threshold: {sum(k > threshold for k in kappas)} of {len(kappas)}")
print(f"Values at or below the threshold: {sum(k <= threshold for k in kappas)}")
print("Result: every reported value passes by construction of the re-code-until-passed procedure; no first-pass values are reported.")
