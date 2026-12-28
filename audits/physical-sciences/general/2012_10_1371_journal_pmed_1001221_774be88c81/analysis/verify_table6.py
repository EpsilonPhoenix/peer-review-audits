# Audit of Table 6 & Results prose (sec:s3h)
# Total N=65 (Primary aim n=48, Secondary aim n=17); selection subset=46 (35, 11)

# 1. Method not described: Table 6 reports 29 (19), prose says 19%
n_not_desc, N_t6 = 19, 65
print(f"Method not described: {n_not_desc}/{N_t6} = {n_not_desc/N_t6*100:.2f}% (Table 6: 29%, prose: 19%)")

# 2. Bayesian Information Criterion, Primary aim (n=48, selection subset=35)
bic_prim = 1
print(f"BIC primary: {bic_prim}/48 = {bic_prim/48*100:.2f}%, {bic_prim}/35 = {bic_prim/35*100:.2f}% (Table 6: 2; 6)")

# 3. Change in C-statistic row sum vs Total column
cstat_prim, cstat_sec, cstat_tot_rep = 5, 0, 6
print(f"Change in C-stat: {cstat_prim}+{cstat_sec} = {cstat_prim+cstat_sec} (Table 6 Total: {cstat_tot_rep})")
print(f"  5/65={5/65*100:.2f}%, 5/46={5/46*100:.2f}% vs 6/65={6/65*100:.2f}%, 6/46={6/46*100:.2f}% (Table 6: 9; 13)")
