# Design of the replaceability IV and Appendix Table A3 industry-trend attenuation.
# All numbers hardcoded from the paper (Sections 4.1-4.2, Appendix Tables A3 and A5).

n_countries = 17
n_industries = 14
n_obs = 238
print(f"countries x industries = {n_countries} x {n_industries} = {n_countries * n_industries} (reported n={n_obs}: {n_countries * n_industries == n_obs})")
print(f"distinct replaceability instrument values = {n_industries} (one per industry; repeated across {n_countries} countries)")

# First stage in Appendix Table A5 Panel B: replaceable hours alone, with country fixed effects
b_fs, se_fs = 1.321, 0.107
t_fs = b_fs / se_fs
print(f"first stage (A5): b={b_fs} se={se_fs} t={t_fs:.3f} t^2={t_fs**2:.1f} (reported F=152.6)")

# Appendix Table A3 Panel B (percentile, OLS): without vs with industry trends
pairs = [
    ("Percentile OLS Delta ln(VA/H)", 0.572, 0.118, 0.352, 0.144),
    ("Percentile OLS Delta ln(VA)",   0.602, 0.121, 0.358, 0.144),
]
for label, b0, se0, b1, se1 in pairs:
    print(f"{label}: {b0} (se {se0}, t={b0/se0:.2f}) -> {b1} (se {se1}, t={b1/se1:.2f}); drop={100*(b0-b1)/b0:.1f}%")

# Appendix Table A3 Panel A (non-parametric): top quartile, without vs with industry trends
pairs_np = [
    ("Top-quartile Delta ln(VA/H)", 0.446, 0.109, 0.184, 0.132),
    ("Top-quartile Delta ln(VA)",   0.491, 0.114, 0.225, 0.141),
]
for label, b0, se0, b1, se1 in pairs_np:
    print(f"{label}: {b0} (se {se0}, t={b0/se0:.2f}) -> {b1} (se {se1}, t={b1/se1:.2f}); drop={100*(b0-b1)/b0:.1f}%")
