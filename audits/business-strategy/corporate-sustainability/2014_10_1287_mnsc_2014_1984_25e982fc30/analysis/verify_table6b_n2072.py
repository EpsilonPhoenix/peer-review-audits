"""Reproducible verification of impossible sample size N=2072 in Table 6 Panel B (table_15)."""
import json
from pathlib import Path

WS = Path(__file__).resolve().parent.parent
t15 = json.loads((WS / "parsed" / "tables" / "table_15.json").read_text())
t2 = json.loads((WS / "parsed" / "tables" / "table_2.json").read_text())
paper_md = (WS / "parsed" / "paper.md").read_text()

# Confirm sample size = 90 + 90 = 180 firms from Table 1 Panel B (table_2)
n_low = int(t2["rows"][1][1].strip())
n_high = int(t2["rows"][2][1].strip())
total_firms = n_low + n_high
assert total_firms == 180, f"Expected 180 firms, got {total_firms}"

# Confirm window 2002-2010 (9 annual periods) for ASSET4 variables in Table 6 Panel B note
note_phrase = 'Data for years 2002-2010 are used for the ―ESG Disclosure - Thomson\nReuters‖ and ―Sustainability report covers global activities‖ analyses.'
assert note_phrase in paper_md, "Expected Table 6B note phrase not found in paper.md"

years_2002_2010 = 2010 - 2002 + 1
assert years_2002_2010 == 9
max_firm_years = total_firms * years_2002_2010
assert max_firm_years == 1620

# Extract N row from Table 6 Panel B (table_15)
n_row = [r for r in t15["rows"] if r and r[0].strip() == "N"][0]
n_vals = [int(c.strip()) for c in n_row[1:] if c.strip()]
# Columns: [Bloomberg (2005-2010), Thomson Reuters ESG (2002-2010), Nonfin vs Fin (2002-2008),
#           Sustainability report covers global activities (2002-2010), Social Integrated (2009), Env Integrated (2009)]
assert n_vals == [464, 1314, 980, 2072, 180, 180], f"Unexpected N values: {n_vals}"

n_tr_esg = n_vals[1]
n_global_report = n_vals[3]
excess = n_global_report - max_firm_years
pct_excess = (excess / max_firm_years) * 100.0
min_years_per_firm = n_global_report / total_firms

assert n_tr_esg <= max_firm_years
assert n_global_report > max_firm_years

print(f"VERIFIED: Sample = {n_low} Low + {n_high} High = {total_firms} firms; ASSET4 2002-2010 window = {years_2002_2010} years => strict max N = {max_firm_years}.")
print(f"VERIFIED: Companion ASSET4 model (ESG Disclosure - Thomson Reuters, 2002-2010) reports N = {n_tr_esg} <= {max_firm_years}.")
print(f"VERIFIED: 'Sustainability report covers global activities' (2002-2010) reports N = {n_global_report}, exceeding ceiling by +{excess} obs (+{pct_excess:.1f}%, requiring >={min_years_per_firm:.2f} annual obs/firm).")
