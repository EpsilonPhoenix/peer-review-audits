"""Table 6 Panel B (p. 41): N=2072 exceeds 180 firms x 9 years."""
# Table 1 Panel B: 90 High + 90 Low firms.
# Table 6 Panel B note (p. 41): ASSET4 data for years 2002-2010.
firms = 90 + 90
years = 2010 - 2002 + 1
ceiling = firms * years
n_companion = 1314  # Table 6 Panel B, ESG Disclosure - Thomson Reuters
n_global = 2072  # Table 6 Panel B, Sustainability report covers global activities
excess = n_global - ceiling
print(f"Firms: 90 + 90 = {firms}")
print(f"Years 2002-2010 inclusive: {years}")
print(f"Maximum firm-years: {firms} x {years} = {ceiling}")
print(f"Companion ASSET4 model N: {n_companion} (within ceiling)")
print(f"Global-report model N: {n_global}")
print(f"Excess: {excess} ({100 * excess / ceiling:.1f}% above ceiling)")
print(f"Implied years per firm: {n_global / firms:.2f} > {years}")
assert firms == 180 and years == 9 and ceiling == 1620
assert n_companion <= ceiling < n_global
