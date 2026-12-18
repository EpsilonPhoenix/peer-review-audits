# Standalone check using only numbers reported in the paper.
# Total sample (Results): 370 effect sizes from 106 experiments.
# Division of labor (Supplementary Section S3.3): 4 effect sizes from
# 3 experiments, subgroup g = 0.22 labelled N.S., and the difference
# with vs without division of labor was not statistically significant.
total_effects = 370
total_experiments = 106
division_effects = 4
division_experiments = 3

print(f"Division-of-labor share of effect sizes: {division_effects}/{total_effects} = {division_effects/total_effects:.4f}")
print(f"Division-of-labor share of experiments: {division_experiments}/{total_experiments} = {division_experiments/total_experiments:.4f}")
print("Paper's own labels for this subgroup: g = 0.22, N.S.; with-vs-without difference not statistically significant.")
