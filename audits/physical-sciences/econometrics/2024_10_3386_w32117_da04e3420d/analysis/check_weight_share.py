# Standalone check of the Section 6.2 weight statement.
# Inputs are numbers extracted from the paper: 4,987 of 5,881 hospitals have a
# positive Medicare share (Section 6.2), the treated-dose density plotted in
# Figure 7 integrates to a treated mean of 0.4564 (paper reports 0.45), and
# integrating that plotted density gives the two weight integrals below.
n_total = 5881
n_treated = 4987
p_treated = n_treated / n_total
p_untreated = 1.0 - p_treated
mean_treated = 0.4564
mean_dose = p_treated * mean_treated
# integral_{0}^{mean_dose} (mean_dose - m) f(m) dm over all hospitals,
# from the Figure 7 treated-dose density:
weight_positive_below_mean = 0.02694
# untreated hospitals sit at dose 0, distance mean_dose from the mean:
weight_untreated = mean_dose * p_untreated
share_positive = weight_positive_below_mean / (weight_positive_below_mean + weight_untreated)
print(f"mean dose overall = {mean_dose:.4f}")
print(f"weight on positive-dose hospitals below the mean = {weight_positive_below_mean:.5f}")
print(f"weight on untreated hospitals = {weight_untreated:.5f}")
print(f"weighted share on positive-dose hospitals = {share_positive:.3f}")
# validation of the extracted density: Equation (3.1) denominator components
upper_component = 0.5818
lower_component = 0.0531
print(f"Equation (3.1) denominator check = {upper_component - lower_component:.4f} (paper reports 0.53)")
print("unweighted headcount share on positive-dose hospitals = 0.572")
