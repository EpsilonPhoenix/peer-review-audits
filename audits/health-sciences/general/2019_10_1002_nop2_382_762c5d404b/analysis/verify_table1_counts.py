# Standalone verification of study counts, design breakdown, countries, and years in Farley (2020)
# Numbers embedded directly from Abstract, Method, Results, and Table 1
table1_years = {"2014": 1, "2015": 5, "2016": 5, "2017": 5, "2018": 5, "2019": 2}
total_table1_rows = sum(table1_years.values())
print(f"Table 1 row count: {total_table1_rows} (text claims: 24, diff={total_table1_rows - 24})")
print(f"Included studies dated 2019 (after Jan 2018 cutoff): {table1_years['2019']}")
print(f"Included studies dated 2018-2019: {table1_years['2018'] + table1_years['2019']}")
design_claimed = 3 + 13 + 1 + 7  # qual + quant + mixed + reviews
print(f"Results design sum: {design_claimed} (1 mixed-methods claimed, 0 in Table 1)")
countries_primary = 6 + 3 + 2 + 2 + 1 + 1 + 1  # USA, CA, UK, NL, AU, SE, TW
print(f"Primary studies with countries listed: {countries_primary}; + 7 reviews = {countries_primary + 7} (matches Table 1 = {total_table1_rows}, not 24)")
