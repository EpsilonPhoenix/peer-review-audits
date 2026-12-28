# Paper: 10.1177/1049732320951526, Table 2 header & row arithmetic checks
n_overall, pct_overall = 50, 100
n_jan, pct_jan = 1, 2
n_feb, pct_feb = 7, 14
n_mar, pct_mar = 43, 86

print(f"Monthly n sum: {n_jan} + {n_feb} + {n_mar} = {n_jan+n_feb+n_mar} (header N={n_overall}, diff={n_jan+n_feb+n_mar-n_overall:+d})")
print(f"Monthly % sum: {pct_jan}% + {pct_feb}% + {pct_mar}% = {pct_jan+pct_feb+pct_mar}% (header={pct_overall}%, diff={pct_jan+pct_feb+pct_mar-pct_overall:+d}%)")

# Row: "Personal fears/family"
pf_overall, pf_pct = 17, 34
pf_jan, pf_feb, pf_mar = 0, 1, 17
pf_sum = pf_jan + pf_feb + pf_mar
print(f"Personal fears/family row sum: {pf_jan} + {pf_feb} + {pf_mar} = {pf_sum} (reported Overall={pf_overall}, diff={pf_sum-pf_overall:+d})")
print(f"Check monthly %: 1/7={1/7*100:.2f}% (rep 14.29%), 17/43={17/43*100:.2f}% (rep 39.53%), 18/50={18/50*100:.2f}% vs 17/50={17/50*100:.2f}% (rep {pf_pct}%)")
