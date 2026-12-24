# Verification of reported productivity effect-size inconsistency
# Numbers copied from the paper (no files read):
# Abstract: "enhances human creative productivity by 25%"
# Results (Creative productivity, Fig. 1a): "50% increase in productivity on average, which then doubles in the subsequent month"
# Discussion: "produce nearly double the volume of creative artifacts"

abstract_pct_increase = 25
results_adoption_month_pct_increase = 50
results_next_month_multiplier = 2.0  # "doubles"
results_next_month_pct_increase = (results_next_month_multiplier - 1) * 100
discussion_multiplier = 2.0  # "nearly double"
discussion_pct_increase = (discussion_multiplier - 1) * 100

reported = {
    "Abstract: productivity increase": abstract_pct_increase,
    "Results (adoption month): productivity increase": results_adoption_month_pct_increase,
    "Results (subsequent month, doubles): productivity increase": results_next_month_pct_increase,
    "Discussion (nearly double): productivity increase": discussion_pct_increase,
}

print("Reported productivity effect sizes (percent increase):")
for k, v in reported.items():
    print(f"  - {k}: {v}%")

values = list(reported.values())
all_same = len(set(values)) == 1
print()
print("All reported magnitudes identical:", all_same)
print("Inconsistency detected:", not all_same)
print("Max - Min difference (percentage points):", max(values) - min(values))

# Simple check: abstract value differs from both results claims
assert abstract_pct_increase != results_adoption_month_pct_increase
assert abstract_pct_increase != results_next_month_pct_increase
print("\nCONFIRMED: Abstract reports 25% but Results/Discussion report 50% to 100% (double).")
