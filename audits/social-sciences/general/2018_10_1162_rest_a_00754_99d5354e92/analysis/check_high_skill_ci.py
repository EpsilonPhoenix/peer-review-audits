import math

# Table 7, hours worked by high-skilled workers. Coefficients (SEs), transcribed:
# OLS without country trends, OLS with country trends, IV without, IV with.
high_hours = {
    "OLS no country trends": (-0.025, 0.121),
    "OLS with country trends": (0.179, 0.102),
    "IV no country trends": (-0.030, 0.213),
    "IV with country trends": (0.035, 0.168),
}
# For scale, Table 7 IV low-skilled hours with country trends:
low_iv_trends = (-0.431, 0.146)

for label, (coef, se) in high_hours.items():
    lo = coef - 1.96 * se
    hi = coef + 1.96 * se
    print(f"{label}: coef={coef:.3f} se={se:.3f} 95pctCI=[{lo:.3f}, {hi:.3f}] width={hi-lo:.3f}")

print(f"low-skilled IV with country trends: coef={low_iv_trends[0]:.3f} se={low_iv_trends[1]:.3f}")
print("The high-skilled IV intervals include large negative effects (about -0.29 to -0.45),")
print("so the estimates fail to reject zero; they do not establish that the effect is zero.")
