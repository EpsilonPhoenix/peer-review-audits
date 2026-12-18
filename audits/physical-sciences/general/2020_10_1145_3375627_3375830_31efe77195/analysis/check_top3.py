# Numbers extracted from Slack et al. (2020), Figures 2-4 and Effectiveness text.
# Figure bars: measuring the red sensitive-feature segments, 100% axis ~= 235 px.
# Text rank-1 displacement claims: COMPAS SHAP 1-feature 84%, CC SHAP 1-feature 100%,
# COMPAS SHAP 2-feature 67%, CC SHAP 2-feature 71%, German SHAP 1-feature 85%.
axis_px = 235.0
cases = [
    ("COMPAS SHAP 1-feature, race ranks 1/2/3 px", [37, 190, 2], 84),
    ("Communities & Crime SHAP 1-feature, race ranks 1/2/3 px", [0, 183, 8], 100),
    ("COMPAS SHAP 2-feature, race ranks 1/2/3 px", [79, 72, 77], 67),
    ("Communities & Crime SHAP 2-feature, race ranks 1/2/3 px", [61, 61, 94], 71),
    ("German SHAP 1-feature, gender ranks 1/2/3 px", [0, 12, 2], 85),
]
for name, widths, claimed_rank1_shift_pct in cases:
    rank_pcts = [100.0 * w / axis_px for w in widths]
    top3_pct = sum(rank_pcts)
    still_rank1_pct = 100.0 - claimed_rank1_shift_pct
    print(
        f"{name}: ranks={[round(x, 1) for x in rank_pcts]} "
        f"top3_sum={top3_pct:.1f}% | text still-rank1={still_rank1_pct:.1f}%"
    )
print("Conclusion: for COMPAS/CC SHAP the sensitive feature remains in the top 3 in ~81-98% of cases,")
print("even though it is displaced from 1st place in the reported percentages above.")
