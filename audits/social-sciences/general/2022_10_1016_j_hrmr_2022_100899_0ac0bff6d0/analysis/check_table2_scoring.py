# Table 2 (Section 4, "Resources to develop AI Capability") as printed:
# columns are Resource Type | Resources | Description | Reference.
# No column provides a score, weight, threshold, scale or item wording
# that a manager could use to turn the list into a readiness judgement.
columns = ["Resource Type", "Resources", "Description", "Reference"]
resources = [
    "Data resources", "Technology infrastructure", "AI transparency",
    "Financial Resources", "Time requirements", "Technical skills",
    "Business skills", "Leadership", "Culture",
    "Co-ordination between teams", "Organisation change",
    "Knowledge management", "AI-employee integration",
    "Governance and regulation",
]
scoring_keywords = ("score", "weight", "threshold", "scale", "item", "measure", "rating")
scoring_columns = [c for c in columns if any(k in c.lower() for k in scoring_keywords)]
print(f"Table 2 columns: {columns}")
print(f"Number of columns: {len(columns)}")
print(f"Scoring/weighting/threshold columns: {len(scoring_columns)} {scoring_columns}")
print(f"Resources listed: {len(resources)}")
