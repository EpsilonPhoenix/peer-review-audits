# Standalone recount of Table 2 in FUTURE-AI (BMJ 2024-081554).
# Hardcoded Res./Dep. ratings transcribed in order from Table 2:
# Fairness 1-3, Universality 1-4, Traceability 1-6, Usability 1-5,
# Robustness 1-3, Explainability 1-2, General 1-7.
# "++" = highly recommended, "+" = recommended (Table 2 caption).
res = ["++", "+", "+", "++", "+", "++", "+", "+", "++", "+",
       "+", "+", "+", "++", "+", "+", "+", "+", "++", "++",
       "++", "++", "+", "++", "++", "++", "++", "+", "+", "+"]
dep = ["++", "+", "++", "++", "+", "++", "++", "++", "++", "++",
       "++", "++", "++", "++", "++", "++", "++", "++", "++", "++",
       "++", "++", "+", "++", "++", "++", "++", "++", "++", "+"]
print(f"total_recommendations={len(res)}")
print(f"research_highly_recommended={res.count('++')}")
print(f"deployable_highly_recommended={dep.count('++')}")
print(f"research_recommended_only={res.count('+')}")
print(f"deployable_recommended_only={dep.count('+')}")
print("claimed_research_highly_recommended=12")
print(f"discrepancy_research={res.count('++') - 12}")
print(f"research_count_matches_claim={res.count('++') == 12}")
print(f"deployable_count_matches_claim={dep.count('++') == 26}")
