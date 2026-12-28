from scipy import stats

# Table 7 Panel B, col (1): Internationalization = 2.81*** (t = 2.37), Obs = 12,218
t_stat = 2.37
n = 12218
df = n - 15
p_two = 2 * stats.t.sf(abs(t_stat), df)
print(f"Table 7 Panel B col (1) Internationalization: t={t_stat}, df={df}, p={p_two:.5f}")
print(f"Reported stars: '***' (p<0.01); expected two-tailed: '**' (0.01<=p<0.05)")
# Table 1 yearly totals check
yearly_totals = [1327, 1370, 1441, 1462, 1564, 1642, 1690, 1722]
print(f"Table 1 sum of yearly totals: {sum(yearly_totals)} (reported Total: 12218)")
