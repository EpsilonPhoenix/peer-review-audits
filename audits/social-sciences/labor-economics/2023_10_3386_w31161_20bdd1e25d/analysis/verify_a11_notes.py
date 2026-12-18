# Standalone text-vs-table check for Appendix Table A.11 notes.
# Hardcoded strings/rows transcribed from the paper (no local files read).
notes_claims = {
    "outcome": "resolutions per hour",
    "columns_2_3_agent_FE": True,
    "preferred_spec": "Equation 1",
}
table_rows = {
    "outcome_header": "Leaves this Month",
    "fixed_effect_rows": ["Year Month FE", "Location FE", "Agent Tenure FE", "Agent Company FE"],
    "has_agent_FE_row": False,
}
appendix_a35_spec = {
    "equation": 7,
    "agent_FE": False,  # "We cannot include ... agent-fixed effects"
    "drops_treated_pre": True,
}

mismatches = []
if notes_claims["outcome"] != table_rows["outcome_header"].lower():
    mismatches.append(f"outcome: notes say '{notes_claims['outcome']}' but table header is '{table_rows['outcome_header']}'")
if notes_claims["columns_2_3_agent_FE"] != table_rows["has_agent_FE_row"]:
    mismatches.append("agent FE: notes say Columns 2-3 include agent-level fixed effects but table has no Agent FE row")
if notes_claims["preferred_spec"] != f"Equation {appendix_a35_spec['equation']}":
    mismatches.append(f"equation: notes say '{notes_claims['preferred_spec']}' but attrition spec in A.3.5 is Equation {appendix_a35_spec['equation']}")

print(f"mismatch count = {len(mismatches)}")
for m in mismatches:
    print("-", m)
