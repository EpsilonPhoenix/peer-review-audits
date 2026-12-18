# Table 5 (Section 5.2.1): Single Strategy recall=0.840, MABO=0.690, #windows=289.
# Section 5.2.1 text comparing with Arbelaez et al. [3]: recall=0.875, MABO=0.698, boxes=286.
table_recall, table_mabo, table_n = 0.840, 0.690, 289
text_recall, text_mabo, text_n = 0.875, 0.698, 286
print(f"Table 5 Single: recall={table_recall:.3f} MABO={table_mabo:.3f} n={table_n}")
print(f"Text Single: recall={text_recall:.3f} MABO={text_mabo:.3f} n={text_n}")
print(f"recall difference (text - table) = {text_recall - table_recall:.3f}")
print(f"MABO difference (text - table) = {text_mabo - table_mabo:.3f}")
print(f"n difference (text - table) = {text_n - table_n}")
