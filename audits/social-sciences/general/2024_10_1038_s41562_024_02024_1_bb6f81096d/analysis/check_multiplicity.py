# Standalone check using only numbers reported in the paper.
# Table S2 lists 11 moderators. The paper ran a separate meta-regression
# for each moderator, for both strong and weak synergy: 11 x 2 = 22 tests.
moderators_table_s2 = [
    "Publication Date",
    "Experimental Design",
    "Data Type",
    "Task Type",
    "AI Type",
    "AI Explanation",
    "Participant Type",
    "Division of Labor",
    "Task Output",
    "AI Confidence",
    "Who Performed Better?",
]
n_tests = len(moderators_table_s2) * 2
alpha_bonferroni = 0.05 / n_tests

# Omnibus moderation p-values reported in Results section 2.2.
reported = [
    ("Task type, strong synergy", 0.0061),
    ("AI type, strong synergy", 0.0264),
    ("Experimental design, weak synergy", 0.0290),
    ("Relative performance / data type bound (p < 0.0001)", 0.0001),
]

print(f"Moderator-by-outcome tests counted: {n_tests}")
print(f"Bonferroni per-test alpha: {alpha_bonferroni:.6f}")
for label, p in reported:
    adjusted = min(1.0, p * n_tests)
    print(f"{label}: reported p = {p}, Bonferroni-adjusted p = {adjusted:.4g}, survives = {p <= alpha_bonferroni}")
