import math

# Paper Section 5.2 (VTE worked example), Step 2 inputs:
# Ensor et al. development data: n = 1200, E = 161 events, T = 2483 person-years.
# Paper computes lnLnull = 161*ln(161/2483) + 161 = -279.47 and max(R2_CS_app) = 0.37.
# For an exponential model the log-likelihood is E*ln(lambda) - lambda*T.
# Its maximum at lambda = E/T therefore subtracts lambda*T = E, it does not add it.
E = 161
T = 2483
n = 1200

lam = E / T
lnL_paper = E * math.log(lam) + E            # paper's +E
lnL_correct = E * math.log(lam) - lam * T    # E*ln(lambda) - lambda*T, and lam*T = E

max_paper = 1 - math.exp(2 * lnL_paper / n)      # paper Equation (23), dividing by n
max_correct = 1 - math.exp(2 * lnL_correct / n)  # same Equation (23) with corrected lnLnull

# Downstream quantities in the paper use the rounded inputs 0.051 and 0.37.
threshold_paper_inputs = 0.051 / (0.051 + 0.05 * 0.37)       # Equation (26), paper inputs
threshold_correct = 0.051 / (0.051 + 0.05 * max_correct)     # Equation (26), corrected max

print(f"lambda = {lam:.6f}")
print(f"lnLnull paper (+E) = {lnL_paper:.2f}")
print(f"lnLnull correct (E*ln(lambda)-lambda*T) = {lnL_correct:.2f}")
print(f"max R2 paper = {max_paper:.4f} (paper reports 0.37)")
print(f"max R2 correct = {max_correct:.4f}")
print(f"Nagelkerke adjusted 0.051/max paper = {0.051 / max_paper:.4f} (paper reports 0.14)")
print(f"Nagelkerke adjusted 0.051/max correct = {0.051 / max_correct:.4f}")
print(f"criterion (ii) threshold paper inputs = {threshold_paper_inputs:.4f} (paper reports 0.73)")
print(f"criterion (ii) threshold correct = {threshold_correct:.4f}")
print(f"both thresholds < 0.90, so criterion (i) still binds and n = 4286 is unchanged")
