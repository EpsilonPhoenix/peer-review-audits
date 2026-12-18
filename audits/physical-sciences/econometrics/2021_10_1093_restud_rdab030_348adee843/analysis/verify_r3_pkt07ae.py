import math

# Hardcoded from the paper: Table 4 / Table C2 (cols 1-7), Table C4 col.4, Table 4 F-stats.
# ses col.4 is 0.107 in Table 4/Table C2 (body text 6.2.4 prints 0.134 for col.4; table value used here).
coefs = [-0.596, -0.489, -0.267, -0.314, -0.310, -0.290, -0.432]
ses = [0.114, 0.100, 0.099, 0.107, 0.134, 0.129, 0.205]
null_ci = [(-1.059, -0.396), (-0.832, -0.309), (-0.568, -0.028),
           (-0.637, -0.018), (-0.705, -0.002), (-0.699, 0.002),
           (-1.207, 0.122)]
fstats = [185.6, 166.7, 123.6, 272.4, 64.6, 63.3, 27.6]
crit_n = 1.96
crit_t = 1.978  # approx t(0.975, 135) for 136 SIC3 groups; sensitivity check only

for i in (3, 6, 7):
    lo, hi = null_ci[i - 1]
    w_null = hi - lo
    for name, crit in (("normal", crit_n), ("t135", crit_t)):
        w_norm = 2 * crit * ses[i - 1]
        pct = (w_null / w_norm - 1) * 100
        print(f"col{i} {name}: null width {w_null:.3f}, normal width {w_norm:.3f}, {pct:.1f}% wider, includes zero: {lo <= 0 <= hi}")
    print(f"col{i} t-stat (Table 4 SE): {coefs[i-1]/ses[i-1]:.3f}, F-stat: {fstats[i-1]}")

t_c4 = -0.232 / 0.122
p_c4 = math.erfc(abs(t_c4) / math.sqrt(2))
print(f"Table C4 col4: t={t_c4:.3f}, two-sided normal p={p_c4:.4f}, |t| below 1.96 and below t135 crit 1.978: {abs(t_c4) < crit_t}")

assert null_ci[5][1] == 0.002 and null_ci[5][0] <= 0 <= null_ci[5][1], "col6 null CI must include zero"
assert null_ci[6][1] == 0.122 and null_ci[6][0] <= 0 <= null_ci[6][1], "col7 null CI must include zero"
assert null_ci[2][1] == -0.028 < 0, "col3 null CI must exclude zero (preferred spec survives)"
w7 = null_ci[6][1] - null_ci[6][0]
assert (w7 / (2 * crit_n * ses[6]) - 1) * 100 > 60, "col7 widening >60% under normal crit"
assert (w7 / (2 * crit_t * ses[6]) - 1) * 100 > 60, "col7 widening >60% under t135 crit"
assert abs(t_c4) < crit_n and p_c4 > 0.05, "C4 col4 not significant at 5%"
assert fstats[6] < fstats[2], "col7 F below col3 F"
print("ALL CHECKS PASS: cols6-7 include zero under null-imposed CIs; col3 excludes zero; col7 widening exceeds 50% under both critical values; Table C4 col4 t=-1.902 p=0.057 not significant at 5%.")
