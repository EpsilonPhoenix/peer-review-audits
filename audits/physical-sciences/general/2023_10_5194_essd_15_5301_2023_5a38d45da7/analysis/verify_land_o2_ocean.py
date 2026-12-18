# Atmospheric-oxygen ocean sink for 2013-2022, hardcoded from the paper.
# Table 6 Atmospheric O2 row: 3.3 +/- 0.5 Gt C yr-1.
# Section 3.8.1 text: 3.5 +/- 0.6 Gt C yr-1.
# Section 3.8.1 oxygen total for land plus ocean: 4.5 +/- 1.0 Gt C yr-1;
# oxygen net land flux in Table 5 and Section 3.8.1: 1.2 +/- 0.8 Gt C yr-1.
table_value, table_sd = 3.3, 0.5
text_value, text_sd = 3.5, 0.6
land_o2 = 1.2
stated_total = 4.5
print(f"Table 6: {table_value} +/- {table_sd}; Section 3.8.1 text: {text_value} +/- {text_sd}")
print(f"difference in central values: {text_value - table_value:.1f} Gt C yr-1")
print(f"one-decimal rounding interval for {table_value}: [{table_value - 0.05:.2f}, {table_value + 0.05:.2f})")
print(f"one-decimal rounding interval for {text_value}: [{text_value - 0.05:.2f}, {text_value + 0.05:.2f})")
print(f"rounding intervals overlap: {not (table_value + 0.05 <= text_value - 0.05)}")
print(f"oxygen land {land_o2} + Table 6 ocean {table_value} = {land_o2 + table_value:.1f} (stated total {stated_total})")
print(f"oxygen land {land_o2} + text ocean {text_value} = {land_o2 + text_value:.1f} (stated total {stated_total})")
