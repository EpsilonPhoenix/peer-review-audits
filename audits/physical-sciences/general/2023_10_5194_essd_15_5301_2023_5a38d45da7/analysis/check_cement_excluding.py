efos_including_sink_2022 = 9.9
cement_sink_2022 = 0.2
excluding_sink = efos_including_sink_2022 + cement_sink_2022
print(f"9.9 + 0.2 = {excluding_sink:.1f} Gt C yr-1 excluding the cement carbonation sink")
print("Table 7 footnote for 2022: 10.1 Gt C yr-1")
print("abstract for 2022: 10.2 Gt C yr-1")
print(f"difference: {10.2 - excluding_sink:.1f} Gt C yr-1")
