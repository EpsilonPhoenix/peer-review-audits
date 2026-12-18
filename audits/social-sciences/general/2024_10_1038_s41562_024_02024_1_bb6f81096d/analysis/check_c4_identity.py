# Standalone check using only numbers reported in Results section 2.2.
# Strong synergy compares the combined system with max(human alone, AI alone).
# Weak synergy (better than human alone) compares it with human alone.
# Reported pooled values:
weak_ai_better = 0.74       # g, 95% CI 0.63 to 0.85, when AI alone beat human alone
strong_ai_better = -0.54    # g, 95% CI -0.71 to -0.37, when AI alone beat human alone
strong_human_better = 0.46  # g, 95% CI 0.28 to 0.66, when human alone beat AI alone

# Per effect size, in raw mean-difference units this identity is exact:
#   human is max: strong = combined - human = weak
#   AI is max:    strong = combined - AI = weak - (AI - human)
# In pooled g units the implied gap below is therefore approximate
# (pooled standard deviations can differ slightly across comparisons),
# but it shows the definitional term built into the AI-better subgroup.
implied_ai_minus_human_gap = weak_ai_better - strong_ai_better
strong_subgroup_difference = strong_human_better - strong_ai_better

print(f"Implied AI-minus-human gap where AI is better: {implied_ai_minus_human_gap:.2f}")
print(f"Strong-synergy difference (human-better minus AI-better): {strong_subgroup_difference:.2f}")
print(f"Gap term ({implied_ai_minus_human_gap:.2f}) exceeds the whole strong-synergy subgroup difference ({strong_subgroup_difference:.2f}).")
print("Per-effect identity: strong = weak when the human is max; strong = weak - (AI - human) when AI is max.")
