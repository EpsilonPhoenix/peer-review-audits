# Standalone verification for legal-perspective ticket 2.
# FDA source facts hardcoded: the cited FDA document is titled
# "Proposed Regulatory Framework for Modifications to AI/ML-Based Software as a
# Medical Device (SaMD) - Discussion Paper and Request for Feedback".
# Full-text counts from that discussion paper: explainab* 0 hits, interpretab* 0 hits.
fda_explainability_mentions = 0
fda_interpretability_mentions = 0
paper_admissions = [
    "Explainability is not mentioned (FDA discussion paper, paper wording)",
    "The MDR does not specifically regulate the need for explainability (paper wording)",
]
paper_conclusion = "both FDA and MDR are currently rather vaguely requiring explainability"
print(f"FDA discussion paper explainability mentions: {fda_explainability_mentions}")
print(f"FDA discussion paper interpretability mentions: {fda_interpretability_mentions}")
print(f"Paper no-specific-requirement admissions hardcoded: {len(paper_admissions)}")
for s in paper_admissions:
    print(" - " + s)
print("Paper conclusion: " + paper_conclusion)
print("Result: silence in a discussion-paper proposal plus MDR silence do not amount to a current explainability requirement; the conclusion upgrades the paper's own admissions.")
