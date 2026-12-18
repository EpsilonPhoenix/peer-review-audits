# Ticket 3 check: power-asymmetry mechanism (Claim C4) has no denominator or comparison in the paper.
# Hardcoded from the paper text (p.6) and Methods (p.11):
# - Case types named for power/disruption: protected areas, PES programs, mining, dams (4 types).
# - Supplementary reviews cited there: nos. 16, 17, 18 for infrastructure/power; no. 15 for
#   certification; nos. 16, 17 for conservation mistrust/conflict.
# - Methods strategies: no. 15 = semi-structured expert-based; nos. 16, 17 = combinations;
#   no. 18 = invited contributions (external experts/stakeholders: reports, news, art).
# - Ref 60 title (paper bibliography): "Untangling worldwide conflicts in marine protected areas"
#   -- a conflict-selected sample. Ref 58 is a single palm-oil certification study (Malaysia sector).
# No counts of cases with/without power asymmetry crossed with success/failure are reported.

case_types_named = ["protected areas", "PES programs", "mining", "dams"]
protocols = {15: "semi-structured expert-based", 16: "combination", 17: "combination", 18: "invited contributions"}
structured_comprehensive = sum(1 for v in protocols.values() if v == "comprehensive structured")
invited = sum(1 for v in protocols.values() if v == "invited contributions")

comparison_cases_reported = 0  # cases without power asymmetry, or inclusive cases that failed/succeeded, counted in paragraph
denominator_reported = None    # total cases examined for the power mechanism
conflict_selected_marine_paper = 1  # ref 60, selected on marine protected-area conflicts by title/design

print(f"Case types named: {len(case_types_named)} ({', '.join(case_types_named)})")
print(f"Protocols 15-18 strategies: {protocols}")
print(f"Comprehensive structured among nos.15-18: {structured_comprehensive}/4; invited contributions: {invited}/4")
print(f"Denominator (total cases examined for power mechanism) reported in paper: {denominator_reported}")
print(f"Comparison cases (no asymmetry / inclusive-but-failed / asymmetric-but-successful) counted: {comparison_cases_reported}")
print(f"Conflict-selected marine protected-area papers among refs cited for mistrust/conflict: {conflict_selected_marine_paper}/1 (ref 60)")
print("Result: with no denominator and no comparison cases, selected failure/conflict cases cannot establish power asymmetry as the blocking mechanism.")
