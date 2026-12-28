# Standalone check: Abstract/Results vs Table 3 time totals
ra_dm_rows = [11, 4, 24, 4, 5]     # Table 3 RA data management
ra_ir_rows = [32, 20]              # Table 3 RA interpretation & write-up
ta_dm_rows = [20.5, 4, 82, 4, 8]   # Table 3 TA data management
ta_ir_rows = [4, 4]                # Table 3 TA interpretation & write-up

ra_dm_sum, ra_ir_sum = sum(ra_dm_rows), sum(ra_ir_rows)
ta_dm_sum, ta_ir_sum = sum(ta_dm_rows), sum(ta_ir_rows)

print(f"Table 3 RA DM={ra_dm_sum}h, IR={ra_ir_sum}h, Total={ra_dm_sum+ra_ir_sum}h")
print(f"Text    RA DM=43h, IR=52h, Sum={43+52}h (diff={ra_dm_sum-43}h vs Table 3)")
print(f"Table 3 TA DM={ta_dm_sum}h, IR={ta_ir_sum}h, Total={ta_dm_sum+ta_ir_sum}h")
print(f"Text    TA DM=116.5h, IR=8h, Sum={116.5+8}h (diff={ta_dm_sum-116.5}h vs Table 3)")
