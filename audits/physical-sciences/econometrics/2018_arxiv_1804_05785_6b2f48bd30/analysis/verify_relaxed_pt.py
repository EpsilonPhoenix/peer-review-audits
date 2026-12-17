# Standalone counterexample to the relaxed parallel-trends display
# E[Y_{e+l}^inf - Y_0^inf | E=e] = E[Y_{e+l}^inf - Y_0^inf | E>e+l]
# when the DID pre-period is an arbitrary s<e (the text says any s<e).
# Take e=2, l=0 (outcome period t=2), chosen pre-period s=1, control c=3.
# Baseline (never-treated) conditional means hardcoded:
baseline_e = {0: 0, 1: 100, 2: 0}   # cohort e=2
baseline_c = {0: 0, 1: 0, 2: 0}     # control cohort c=3 (> e+l = 2)

# Displayed condition in the paper (baseline period 0):
displayed_e = baseline_e[2] - baseline_e[0]
displayed_c = baseline_c[2] - baseline_c[0]
print(f"displayed_condition_e={displayed_e} displayed_condition_c={displayed_c} "
      f"holds={displayed_e == displayed_c}")

# DID trend from the chosen pre-period s=1 to t=2 (true CATT_{2,0}=0 here):
did = (baseline_e[2] - baseline_e[1]) - (baseline_c[2] - baseline_c[1])
print(f"did_with_s1={did} true_catt=0 bias={did - 0}")
