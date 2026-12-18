# Standalone check of the clustering counts in the paper-level sensitivity analysis (Methods section 4.4).
# Reported sample: 106 experiments in 74 papers. Intercept-only Knapp-Hartung df = clusters - 1.
# The text states robust standard errors still used experiment-level clusters in the paper-level analysis.
experiments = 106
papers = 74

print(f"experiments={experiments} papers={papers}")
print(f"df_if_experiment_clusters={experiments-1}")
print(f"df_if_paper_clusters={papers-1}")
print(f"strong_paper_model_g=-0.25 p=0.0008 (robust SE clusters stated as experiment)")
print(f"weak_paper_model_g=0.60 p<0.0001 (robust SE clusters stated as experiment)")
