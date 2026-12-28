# Standalone verification of CHART statement (BMJ Medicine 2025, doi:10.1136/bmjmed-2025-001632)
initial_items = 120   # Sec. Methods: 'we identified 120 candidate checklist items for CHART'
added_items = 28      # Sec. Modified Delphi: 'generating a total of 28 additional candidate checklist items'
reported_total = 140  # Sec. Modified Delphi: 'rating a total of 140 candidate checklist items'
expected_total = initial_items + added_items
print(f"Initial ({initial_items}) + Added ({added_items}) = {expected_total} vs Reported total ({reported_total})")
print(f"Discrepancy: {expected_total - reported_total} items unaccounted for")
print(f"Delphi participation: 531/1043 = {531/1043*100:.2f}% (reported 50.9%)")
