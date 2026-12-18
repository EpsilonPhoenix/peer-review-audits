# Section 3.5 ranges. Hardcoded values are the paper's own Section 3.5 / Table A1 / Table A2 numbers.
# Desouky et al. [28] anxiety categories: little 17.6 + mild 23.2 + severe 7.0 + very severe 19.7.
cat_sum = 17.6 + 23.2 + 7.0 + 19.7
print(f"Desouky [28] anxiety categories sum = {cat_sum:.1f} (overall anxiety rate in Table A2: 67.5%)")
print("=> the 7.0% used as the pre-2020 minimum is the severe-only category within a 67.5% overall rate")
# Overall minimum must equal the smaller period minimum if periods partition the same studies:
overall_min, post_min, pre_min = 4.9, 10.5, 7.0
print(f"overall minimum {overall_min}% vs period minima {post_min}% (2020-2022) and {pre_min}% (to 2019)")
print(f"overall minimum is below both period minima: {overall_min < min(post_min, pre_min)}")
print("Section 3.5 wording for 4.9%: teachers who reported an increase in anxiety from baseline (a change share, not prevalence)")
print("Genoud [41] 66.0% post-2020 maximum: Table A1 value is 66% below average for stress, depression and anxiety")
print("Gosnell [57] 10.5% post-2020 minimum: Table A2 value is non-refugees at severe/extremely-severe level (refugees: 41.2% at the same level)")
