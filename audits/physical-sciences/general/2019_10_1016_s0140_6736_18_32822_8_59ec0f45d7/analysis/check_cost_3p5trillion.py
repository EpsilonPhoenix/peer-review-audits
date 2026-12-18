# Standalone check of the two different scopes given for the same $3.5 trillion figure.
# Numbers hardcoded from the paper itself:
# - Executive summary ("The economic burden of The Global Syndemic"):
#   undernutrition losses in Africa and Asia alone =
#   11% of Africa+Asia GDP, "approximately $3.5 trillion annually".
# - Body text: costs to the GLOBAL economy from undernutrition +
#   micronutrient deficiencies + overweight are "up to $3.5 trillion annually".
# - The paper separately estimates obesity costs alone at about $2 trillion
#   annually (a component of the overweight category).
subset_cost_trillion = 3.5        # Africa+Asia undernutrition only
subset_share_of_regional_gdp = 0.11
stated_global_total_up_to_trillion = 3.5  # global undernutrition+micronutrient+overweight
paper_obesity_cost_trillion = 2.0

implied_africa_asia_gdp_trillion = subset_cost_trillion / subset_share_of_regional_gdp
# Lower bound on the global combined categories, ignoring (i.e. setting to zero)
# undernutrition outside Africa+Asia and all micronutrient-deficiency costs:
combined_lower_bound_trillion = subset_cost_trillion + paper_obesity_cost_trillion

print(f"Implied Africa+Asia GDP from $3.5T = 11% of GDP (trillion dollars): {implied_africa_asia_gdp_trillion:.2f}")
print(f"Subset cost alone, Africa+Asia undernutrition (trillion dollars): {subset_cost_trillion:.2f}")
print(f"Paper's separate obesity-cost estimate (trillion dollars): {paper_obesity_cost_trillion:.2f}")
print(f"Lower bound for combined global categories (trillion dollars): {combined_lower_bound_trillion:.2f}")
print(f"Stated global total, 'up to' (trillion dollars): {stated_global_total_up_to_trillion:.2f}")
print(f"Lower bound minus stated global total (trillion dollars): {combined_lower_bound_trillion - stated_global_total_up_to_trillion:.2f}")
