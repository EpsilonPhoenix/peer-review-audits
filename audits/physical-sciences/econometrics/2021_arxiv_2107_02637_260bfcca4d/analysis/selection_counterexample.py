import sympy as sp

# Counterexample construction (hardcoded; no file reads).
# Treated dose H ~ Uniform(1/5, 1) (plus an atom at 0 is irrelevant here).
# For a treated unit in dose group h, set Y_1(0)=0 and
#   Y_2(d) mean = phi(d,h) = d + (h-d)*d*u(h),
#   u(h) = cos(2*pi*(h-1/5)/(4/5)).
# Untreated potential outcome for every group is phi(0,h)=0, so ordinary
# parallel trends holds (every group's untreated trend is 0).
# u is orthogonal to 1 and to h under Uniform(1/5,1), hence
# E[(H-d)*u(H)] = 0 for every d, so E[phi(d,H)|D>0] = d = phi(d,d):
# strong parallel trends holds for every treated dose d (and at d=0 both sides are 0).

h, d, x = sp.symbols('h d x', real=True)
a, b = sp.Rational(1, 5), sp.Integer(1)
u = sp.cos(2 * sp.pi * (h - a) / (b - a))
phi = lambda dose, grp: dose + (grp - dose) * dose * u.subs(h, grp)

int_u = sp.integrate(u, (h, a, b))
int_hu = sp.integrate(h * u, (h, a, b))
avg_extra = sp.simplify(sp.integrate((h - d) * d * u, (h, a, b)) / (b - a))
avg_phi = sp.simplify(d + avg_extra)
diag_phi = sp.simplify(phi(d, d))
print(f"int u = {int_u}")
print(f"int h*u = {int_hu}")
print(f"E[Y2(d)|D>0] avg = {avg_phi}")
print(f"E[Y2(d)|D=d] diag = {diag_phi}")

l = sp.Rational(3, 10)  # dose/group 0.3 in part (a)
selection_a = sp.simplify(sp.diff(phi(l, h), h).subs(h, l))
lacrt = sp.simplify(sp.diff(phi(x, l), x).subs(x, l))
acrt = sp.simplify(sp.diff(avg_phi.subs(d, x), x).subs(x, l))
mslope = sp.simplify(sp.diff(phi(x, x), x).subs(x, l))
print(f"l = {float(l)}")
print(f"selection bias part (a) at l=0.3 = {selection_a} = {float(selection_a):.10f}")
print(f"LACRT(l|l) at l=0.3 = {float(lacrt):.10f}")
print(f"LACRT + selection = {float(lacrt + selection_a):.10f}")
print(f"ACRT(l) at l=0.3 = {float(acrt):.10f}")
print(f"observed slope m'(l) at l=0.3 = {float(mslope):.10f}")

hh = sp.Rational(1, 2)  # h=0.5, l=0.3 in part (d)
selection_d = sp.simplify((phi(l, hh) - phi(l, l)) / (hh - l))
print(f"selection bias part (d) at l=0.3,h=0.5 = {selection_d} = {float(selection_d):.10f}")
print("Selection terms are nonzero although PT and SPT hold in this construction.")
