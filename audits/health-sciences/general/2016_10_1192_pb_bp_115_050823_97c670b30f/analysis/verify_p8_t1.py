# Self-contained verification of Table 2 health promotion sum vs Results prose
# Source: Bhui et al. (2016), BJPsych Bulletin 40(6):318-325, Table 2 & Results
pub, priv, ngo = 5, 1, 0
t2_sum = pub + priv + ngo
prose_n = 9
n_total = 51
print(f"Table 2 'Organisational: health promotion': {pub} + {priv} + {ngo} = {t2_sum} ({100*t2_sum/n_total:.1f}%)")
print(f"Results prose reports: n = {prose_n}/{n_total} ({100*prose_n/n_total:.1f}%), diff = {prose_n - t2_sum}")
assert t2_sum == 6 and prose_n == 9
print("CONFIRMED: Results reports n=9/51 for health promotion, but Table 2 sums to 6.")
