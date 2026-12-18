import math

# Atmospheric O2 ocean sink, 2013-2022, hardcoded from the paper:
table_value, table_sd = 3.3, 0.5    # Table 6, Atmospheric O2 row
text_value, text_sd = 3.5, 0.6     # Section 3.8.1 text
land_o2 = 1.2                       # Table 5 / Section 3.8.1, O2 net land flux
stated_total = 4.5                  # Section 3.8.1, O2 net atmosphere-to-surface flux

print(f"Table 6 value = {table_value} +/- {table_sd}; Section 3.8.1 text value = {text_value} +/- {text_sd}")
print(f"difference in central values = {text_value - table_value:.1f} Gt C yr-1")
print(f"rounding interval for a value rounded to {table_value}: [{table_value - 0.05:.2f}, {table_value + 0.05:.2f})")
print(f"rounding interval for a value rounded to {text_value}: [{text_value - 0.05:.2f}, {text_value + 0.05:.2f})")
print(f"intervals overlap: {not (table_value + 0.05 <= text_value - 0.05)}")
print(f"land O2 ({land_o2}) + Table 6 ocean O2 ({table_value}) = {land_o2 + table_value:.1f}, which matches the stated total {stated_total}")
print(f"land O2 ({land_o2}) + text ocean O2 ({text_value}) = {land_o2 + text_value:.1f}, which does not match {stated_total}")
