# Table 2 citation numbers (44 rows) and Table 3 publication numbers (23 rows),
# transcribed from the paper.
table2 = [153,139,154,155,8,127,60,156,157,158,159,111,160,161,2,123,162,163,164,165,166,122,167,168,169,170,171,56,172,31,65,126,63,105,68,136,39,138,173,140,14,174,175,176]
table3 = [125,129,74,127,131,133,135,136,126,130,128,139,138,140,174,156,158,170,15,142,38,13,141]
overlap = [x for x in table3 if x in table2]
missing = [x for x in table3 if x not in table2]
print("Table 2 rows:", len(table2), "| Table 3 rows:", len(table3))
print("Table 3 publications also in Table 2:", len(overlap), overlap)
print("Table 3 publications NOT in Table 2:", len(missing), missing)
print(f"missing share of Table 3: {len(missing)}/{len(table3)} = {len(missing)/len(table3):.1%}")
