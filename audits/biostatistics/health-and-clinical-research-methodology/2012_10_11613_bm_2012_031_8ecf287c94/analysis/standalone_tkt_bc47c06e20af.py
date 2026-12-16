"""pp. 279-280, Table 3, Figure 2: kappa^2 is not % reliable data."""
import math

# Figure 3 (p. 280): a=147, b=3, c=10, d=62.
a, b, c, d = 147, 3, 10, 62
n = a + b + c + d
po = (a + d) / n
pe = ((a + b) * (a + c) + (c + d) * (b + d)) / n**2
kappa = (po - pe) / (1 - pe)
phi = (a * d - b * c) / math.sqrt((a + b) * (c + d) * (a + c) * (b + d))
print(f"Figure 3: kappa={kappa:.6f}, Pearson phi={phi:.6f}, not equal")
# Classical test theory: X1=T+E1, X2=T+E2, Var(T)=3, Var(E)=1.
vt, ve = 3.0, 1.0
corr = vt / (vt + ve)
print(f"CTT: Corr(X1,X2)=Var(T)/Var(X)={corr:.2f}; squared={corr**2:.4f}")
# Two independent raters, 95% sens/spec, prevalence 0.95 (each 95% accurate).
prev, sens, spec = 0.95, 0.95, 0.95
p11 = prev * sens**2 + (1 - prev) * (1 - spec) ** 2
p00 = prev * (1 - sens) ** 2 + (1 - prev) * spec**2
po_gs = p11 + p00
marg = prev * sens + (1 - prev) * (1 - spec)
pe_gs = marg**2 + (1 - marg) ** 2
k_gs = (po_gs - pe_gs) / (1 - pe_gs)
print(f"95%-accurate raters: agreement={100 * po_gs:.2f}%, "
      f"kappa={k_gs:.4f}, kappa^2={100 * k_gs**2:.2f}%")
print(f"Simundic p.281: kappa=0.555 -> kappa^2={100 * 0.555**2:.2f}%")
for k in (0.50, 0.60):
    print(f"k={k:.2f}: text error 1-k={100 * (1 - k):.0f}%, "
          f"Table 3 error 1-k^2={100 * (1 - k**2):.0f}%")
print(f"Table 3: .40^2={100 * .40**2:.2f}% (printed 15), "
      f".60^2={100 * .60**2:.2f}% (35), .79^2={100 * .79**2:.2f}% (63)")
assert abs(kappa - phi) > 1e-3 and abs(corr - vt / (vt + ve)) < 1e-12
assert abs(k_gs - 0.4475) < 1e-3
