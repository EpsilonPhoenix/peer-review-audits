# Verify Table 3 vs Findings text for Study 3 (Denmark, Juel et al. 2008)
# and check implied labor force consistency across studies
low_text, high_text = 379e6, 2270e6
low_tbl, high_tbl = 245e6, 1460e6
cpw_low, cpw_high = 130.08, 777.26
dkk_low, dkk_high = 2.45e9, 14.64e9

print("Text/CPW implied labor force (low, high):", round(low_text/cpw_low), round(high_text/cpw_high))
print("Table/CPW implied labor force (low, high):", round(low_tbl/cpw_low), round(high_tbl/cpw_high))
print("Text/Table ratio (low, high):", round(low_text/low_tbl, 4), round(high_text/high_tbl, 4))
print("DKK / 10 (billions):", dkk_low/1e10, dkk_high/1e10)
print("Table USD / DKK ratio:", round(low_tbl/dkk_low, 4), round(high_tbl/dkk_high, 4))
print("Percent understatement in Table 3 vs text (high):", round((high_text - high_tbl)/high_text * 100, 1), "%")
print("Percent understatement in Table 3 vs text (low):", round((low_text - low_tbl)/low_text * 100, 1), "%")
# Approach count check in sec:results
td, bu, dd = 8, 4, 4
total_claimed = 15
print(f"Approach counts sum: {td}+{bu}+{dd}={td+bu+dd} vs claimed total={total_claimed}")
