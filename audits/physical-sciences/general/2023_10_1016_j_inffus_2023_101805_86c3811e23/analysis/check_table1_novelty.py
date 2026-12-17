# Table 1 (39 prior surveys, excluding the "Ours" row) tick columns:
# "XAI tools" is column 11 and "Assessment methods" is column 16 in Table 1 order.
# Prior surveys ticked for Assessment methods in Table 1:
assessment_prior = ["[69]", "[70]", "[72]", "[14]", "[61]", "[26]", "[75]", "[76]", "[77]", "[32]", "[15]"]
# Prior surveys ticked for XAI tools in Table 1:
tools_prior = ["[72]", "[73]", "[26]"]
both = sorted(set(assessment_prior) & set(tools_prior))
print(f"Prior surveys in Table 1 = 39")
print(f"Prior surveys ticked for Assessment methods = {len(assessment_prior)}: {assessment_prior}")
print(f"Prior surveys ticked for XAI tools = {len(tools_prior)}: {tools_prior}")
print(f"Prior surveys ticked for BOTH Assessment methods and XAI tools = {len(both)}: {both}")
print(f"Abstract claim of zero prior reviews looking at assessment methods/tools contradicted = {len(assessment_prior) > 0 and len(tools_prior) > 0}")
