# Verification of decision-curve threshold-to-tradeoff conversion
# Source: BMJ 2024;386:e078276, "Example: relapsing-remitting multiple sclerosis > Step-by-step model development"
# Paper states:
#   "deciding to intensify or not intensify the treatment ... is preferable ...
#    for thresholds between 15% and 30%."
#   "Therefore, the model is useful ... only if we value the avoidance of relapse
#    3.3–6.6 times more than the risks and inconveniences of more intensive treatments (step 11)."
#
# Standard decision-curve formula (Vickers & Elkin, Med Decis Making 2006):
#   Treat when p >= p_t, where p_t/(1-p_t) = H/B (harm/benefit odds at threshold).
#   Therefore benefit-to-harm ratio B/H = (1-p_t) / p_t.

thresholds = [0.15, 0.30]  # 15% and 30% as stated in the paper
for p_t in thresholds:
    benefit_to_harm = (1 - p_t) / p_t
    harm_to_benefit = p_t / (1 - p_t)
    inverse_p = 1 / p_t
    print(f"Threshold {p_t*100:.0f}%:")
    print(f"  B/H = (1-p_t)/p_t = {benefit_to_harm:.4f}  (correct benefit-to-harm ratio)")
    print(f"  H/B = p_t/(1-p_t) = {harm_to_benefit:.4f}")
    print(f"  1/p_t             = {inverse_p:.4f}  (incorrect formula matching paper's numbers)")
    print()

print("Paper reports 3.3-6.6 times. Correct range for 15%-30% is 2.33-5.67 times.")
print("The paper's 3.3-6.6 matches 1/p_t (6.67 for 15%, 3.33 for 30%), which is wrong.")
