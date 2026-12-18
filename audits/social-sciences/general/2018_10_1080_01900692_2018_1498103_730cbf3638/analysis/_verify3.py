# Reproducibility elements for the literature search, coded from the method
# description in the Introduction (Literature review of AI public sector research).
reported = [
    "three EBSCOhost databases named",
    "example keywords introduced with 'like'",
    "title and abstract search stated",
    "reference snowballing stated",
    "Google Scholar search stated",
    "14 primary-search studies and 16 additional studies counted",
]
missing = [
    "exact reproducible search strings for each database",
    "search date or date limits for the overall search",
    "full list identifying the 30 included studies",
    "eligibility and exclusion decisions per study",
    "coding rules mapping the 17 challenge studies to the four dimensions and 14 sub-challenges in Figure 1",
]
print(f"reported_method_elements={len(reported)}")
print(f"missing_reproducibility_elements={len(missing)}")
for item in missing:
    print(f"missing: {item}")
