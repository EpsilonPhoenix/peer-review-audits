import math

def two_sided_normal_p(z):
    return math.erfc(abs(z) / math.sqrt(2.0))

# Fig. 3a (traditional GCP, p. 7) and Fig. 3b (boundless cycle, p. 7)
# Reported 1-sigma Gaussian uncertainties (Pg C yr^-1)
dC_trad, s_trad = 1.5, 1.2
dC_bound, s_bound = 0.9, 1.4
diff = dC_trad - dC_bound

# Marginal (treating as independent)
s_marg = math.sqrt(s_trad**2 + s_bound**2)
z_marg = diff / s_marg
p_marg = two_sided_normal_p(z_marg)

# Paired difference cancelling shared GCP terms (FF, LUC, ATM, Open Ocean)
# dC_bound - dC_trad = FEOBCC - COUBCC - E_LOAC
feobcc, s_feo = 0.55, 0.28
coubcc, s_cou = 0.20, 0.10
e_loac, s_exp = 0.95, 0.50
diff_paired = feobcc - coubcc - e_loac
s_paired = math.sqrt(s_feo**2 + s_cou**2 + s_exp**2)
z_paired = abs(diff_paired) / s_paired
p_paired = two_sided_normal_p(z_paired)

print(f"diff={diff:.2f} Pg C yr^-1 (40.0% lower)")
print(f"marginal: sigma={s_marg:.3f}, z={z_marg:.3f}, p={p_marg:.3f}")
print(f"paired (LOAC only): diff={diff_paired:.2f}, sigma={s_paired:.3f}, z={z_paired:.3f}, p={p_paired:.3f}")
