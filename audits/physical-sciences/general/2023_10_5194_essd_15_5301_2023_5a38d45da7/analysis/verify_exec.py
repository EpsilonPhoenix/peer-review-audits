import math

# Ocean sink 2013-2022 and total emissions, hardcoded from Table 7 / executive summary:
exec_value = 2.9   # executive summary: 2.9 +/- 0.4 Gt C yr-1 during 2013-2022 (26% of total)
table_value = 2.8  # Table 7 (and Table 6 GCB2023 row, Section 3.6.2): 2.8 +/- 0.4
total_emissions = 10.9
efos, eluc, gatm, sland = 9.6, 1.3, 5.2, 3.3
bim_table = -0.4

print(f"executive-summary share: {exec_value} / {total_emissions} = {exec_value / total_emissions * 100:.1f}% (rounds to {round(exec_value / total_emissions * 100):.0f}%)")
print(f"Table 7 share:           {table_value} / {total_emissions} = {table_value / total_emissions * 100:.1f}% (rounds to {round(table_value / total_emissions * 100):.0f}%)")
print(f"BIM with Table 7 ocean sink: {efos} + {eluc} - ({gatm} + {table_value} + {sland}) = {efos + eluc - (gatm + table_value + sland):.1f} (Table 7 BIM = {bim_table})")
print(f"BIM with executive-summary ocean sink: {efos} + {eluc} - ({gatm} + {exec_value} + {sland}) = {efos + eluc - (gatm + exec_value + sland):.1f}")
print(f"difference between the two quoted ocean sinks = {exec_value - table_value:.1f} Gt C yr-1")
