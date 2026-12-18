from fractions import Fraction

# Counterexample distribution satisfying the paper's continuous-dose support
# assumption: 90% untreated (D=0), and treated doses uniform on (10, 11).
# Paper definitions used: E[D] is the overall mean dose, f_D is the
# unconditional density of a positive dose, and
#   scaled-level weight ws(l) = l*(l-E[D])*f_D(l)/Var(D)
#   levels weight      wlev(l) = (l-E[D])*f_D(l)/Var(D)
#   levels zero-dose weight wlev0 = -E[D]*P(D=0)/Var(D)
p_treated = Fraction(1, 10)          # P(D>0)
p_zero = Fraction(9, 10)             # P(D=0)
dL = Fraction(10)                    # smallest treated dose (support begins at 10)
# E[D|D>0] for Uniform(10,11) is 21/2; E[D^2|D>0] = (10^2+10*11+11^2)/3 = 331/3
mean_treated = Fraction(21, 2)
second_treated = Fraction(331, 3)
mu = p_treated * mean_treated                  # E[D] = 1.05
second = p_treated * second_treated            # E[D^2] (zero dose contributes 0)
var = second - mu * mu                         # Var(D)
f_density = p_treated                          # f_D(l)=0.1 on (10,11)

def ws(l):
    return l * (l - mu) * f_density / var

def wlev(l):
    return (l - mu) * f_density / var

# Integrals over the treated support (10,11), evaluated analytically:
# int l dl = 21/2, int l^2 dl = 331/3 over an interval of length 1.
int_l = Fraction(21, 2)
int_l2 = Fraction(331, 3)
int_ws = f_density * (int_l2 - mu * int_l) / var
int_wlev_treated = f_density * (int_l - mu) / var
wlev0 = -mu * p_zero / var

print(f"P(D=0)={float(p_zero):.4f}, treated doses in (10, 11), so dL=10")
print(f"E[D]={float(mu):.4f} < dL=10")
print(f"Var(D)={float(var):.6f}")
print(f"ws(10)={float(ws(Fraction(10))):.6f} > 0; ws is increasing here, so ws(l)>0 for every treated dose l")
print(f"ws(0)=0 (the l factor), so the scaled-levels weights have no negative value")
print(f"integral of ws over treated doses = {float(int_ws):.6f}")
print(f"integral of wlev over treated doses = {float(int_wlev_treated):.6f}")
print(f"wlev0={float(wlev0):.6f}; wlev treated integral + wlev0 = {float(int_wlev_treated + wlev0):.6f}")
print("Conclusion: all treated-dose weights are positive in this allowed case; the only negative levels weight sits at dose 0, where the level effect is zero.")
