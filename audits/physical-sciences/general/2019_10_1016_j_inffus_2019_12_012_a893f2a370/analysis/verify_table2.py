# Standalone check of Table 2 (p.14) against Sections 3.1 and 3.5 of the paper.
# Numbers below are transcribed directly from the paper:
# - Table 2 lists six transparent model families with post-hoc analysis "Not needed".
# - Section 3.1 states linear/logistic regression may demand post-hoc techniques
#   (mainly visualization) for non-expert audiences.
# - Section 3.5 states most reviewed GAM contributions use visualization methods;
#   Section 2.5.2 lists visual explanations among post-hoc techniques.
table2_posthoc = {
    "Linear/Logistic Regression": "Not needed",
    "Decision Trees": "Not needed",
    "K-Nearest Neighbors": "Not needed",
    "Rule Based Learners": "Not needed",
    "General Additive Models": "Not needed",
    "Bayesian Models": "Not needed",
}
text_describes_posthoc_use = {
    "Linear/Logistic Regression": True,   # Section 3.1, may demand post-hoc mainly visualization
    "General Additive Models": True,      # Section 3.5, most contributions use visualization
}
unconditional_not_needed = sum(1 for v in table2_posthoc.values() if v == "Not needed")
contradictory = [m for m in text_describes_posthoc_use if table2_posthoc[m] == "Not needed"]
print(f"transparent_models_in_Table2={len(table2_posthoc)}")
print(f"unconditional_Not_needed={unconditional_not_needed}")
print(f"text_described_posthoc_use={len(text_describes_posthoc_use)}")
print(f"contradictory_models={len(contradictory)}")
print("contradictory=" + ",".join(sorted(contradictory)))
