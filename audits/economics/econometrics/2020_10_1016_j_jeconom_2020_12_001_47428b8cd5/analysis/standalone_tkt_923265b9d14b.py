# Table 3 Panel (b), p.30; Eq. (3.8), p.17; Table 1, p.15.
import itertools
eps = 0.0005  # half-width from 3-decimal rounding, Table 3 p.30
def ends(x):
    return (x - eps, x + eps)
# Panel (b) p.30 entries; ATT(2006,2006)=-0.009 from text p.30.
a44, a45, a46, a47 = -0.030, -0.025, -0.050, -0.071
a66 = -0.009
a67 = 2 * (-0.029) - a66  # group-2006 overall is -0.029, p.30
a77 = -0.029  # group-2007 overall, p.30
# Cohort weights reproducing Panel (a) Table 3, p.30.
p4, p6, p7 = 0.110, 0.245, 0.645
w4 = p4 / (p4 + p6)
t06 = w4 * a46 + (1 - w4) * a66
t07 = p4 * a47 + p6 * a67 + p7 * a77
cal = (a44 + a45 + t06 + t07) / 4
u06 = (a46 + a66) / 2
u07 = (a47 + a67 + a77) / 3
ucal = (a44 + a45 + u06 + u07) / 4
print(f"t06 weighted={t06:.5f} reported=-0.030 unweighted={u06:.5f}")
print(f"t07 weighted={t07:.5f} reported=-0.049 unweighted={u07:.5f}")
print(f"cal weighted={cal:.5f} reported=-0.033 unweighted={ucal:.5f}")
print(f"errors: t06={t06 + 0.030:+.5f} t07={t07 + 0.049:+.5f}")
print(f"cal error={cal + 0.033:+.5f} (all exceed the 0.0005 rounding bound)")
# Pure Panel (b) check: p4 intervals from two different rows.
pg = [(o - v) / (g - v) for g, v, o in itertools.product(
    ends(-0.044), ends(-0.029), ends(-0.031))]
num = [e0 + t7 - 2 * go for e0, t7, go in itertools.product(
    ends(-0.024), ends(-0.049), ends(-0.031))]
den = [(x44 - x45 - x46 + x47) / 2 for x44, x45, x46, x47 in
       itertools.product(ends(a44), ends(a45), ends(a46), ends(a47))]
pi_lo = min(n / d for n in num for d in den)
pi_hi = max(n / d for n in num for d in den)
print(f"p4 group-row=[{min(pg):.4f},{max(pg):.4f}]")
print(f"p4 identity=[{pi_lo:.4f},{pi_hi:.4f}] (disjoint)")
assert max(pg) < pi_lo, "p4 intervals must be disjoint"
assert t06 + 0.030 > 0.008 and t07 + 0.049 > 0.010
assert cal + 0.033 > 0.004
assert abs(u07 + 0.049) < 0.001 and abs(u06 + 0.030) < 0.001
print("CONFIRMED: reported Panel (b) calendar effects match unweighted")
print("cohort means, not the Eq. (3.8) group-size weights.")
