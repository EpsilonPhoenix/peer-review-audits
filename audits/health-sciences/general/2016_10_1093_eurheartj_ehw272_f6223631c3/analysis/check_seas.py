# Guideline Section 6.3.2 states that in both SEAS and SHARP a reduction
# in CV events was demonstrated for simvastatin-ezetimibe vs placebo.
# SEAS (Rossebo et al., NEJM 2008, guideline ref 243) primary outcome:
#   333 patients (35.3%) simvastatin-ezetimibe vs 355 (38.2%) placebo
#   HR 0.96, 95% CI 0.83 to 1.12, P = 0.59
# SEAS secondary ischaemic CV events: HR 0.78, P = 0.02.
# SHARP key prespecified outcome (Lancet 2011): RR 0.83, P = 0.0021.
seas_primary_hr = 0.96
seas_primary_ci_low = 0.83
seas_primary_ci_high = 1.12
seas_primary_p = 0.59
seas_primary_treated_pct = 35.3
seas_primary_placebo_pct = 38.2
seas_ischaemic_hr = 0.78
sharp_rr = 0.83
sharp_p = 0.0021

print(f"SEAS primary HR: {seas_primary_hr}")
print(f"SEAS primary 95% CI: {seas_primary_ci_low} to {seas_primary_ci_high}")
print(f"SEAS primary CI includes 1 (no effect): {seas_primary_ci_low < 1 < seas_primary_ci_high}")
print(f"SEAS primary P: {seas_primary_p} (significant at 0.05: {seas_primary_p < 0.05})")
print(f"SEAS primary percentages: {seas_primary_treated_pct}% vs {seas_primary_placebo_pct}%")
print(f"SEAS primary relative reduction: {(1 - seas_primary_hr) * 100:.1f}%")
print(f"SEAS secondary ischaemic HR: {seas_ischaemic_hr}")
print(f"SHARP key outcome RR: {sharp_rr}, P: {sharp_p}")
print(f"SEAS primary neutral while SHARP key outcome positive: {(seas_primary_p >= 0.05) and (sharp_p < 0.05)}")
