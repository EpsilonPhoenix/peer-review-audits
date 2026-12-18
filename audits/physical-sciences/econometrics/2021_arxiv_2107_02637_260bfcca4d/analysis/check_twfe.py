import numpy as np

# Example distribution: p0=0.3 at 0, Uniform[dL,dU]=[0.2,1.0] treated (density 0.7/0.8)
p0=0.3; dL=0.2; dU=1.0
# treated density constant
ft = (1-p0)/(dU-dL)  # unconditional density on treated support
# moments
mu = ft * (dU**2-dL**2)/2
EX2 = ft * (dU**3-dL**3)/3
Var = EX2 - mu**2
print(f"mu={mu:.10f} Var={Var:.10f} EX2={EX2:.10f}")
# m(d)=d^2 for treated, m(0)=0 (trend 0). LATT(d|d)=d^2
# beta = Cov(D,m(D))/Var ; m(0)=0
Cov = ft * (dU**4-dL**4)/4 - mu * ft*(dU**3-dL**3)/3  # E[D*m]-mu*E[m]; E[m]=ft*int d^2
Em = ft*(dU**3-dL**3)/3
beta = Cov/Var
print(f"E[m]={Em} Cov={Cov} beta={beta}")

# (a) weights: H(s)=int_s^{dU} (t-mu) ft dt for s in [dL,dU]; w1=H/Var
ss=np.linspace(dL,dU,10001)
H = ft * (((dU**2-mu*dU)-(ss**2-mu*ss))/2)
w1 = H/Var
int_w1 = np.trapezoid(w1, ss)
A = ft * (((dU**2-mu*dU)-(dL**2-mu*dL))/2)  # = p0*mu check
w0_acrt = A*dL/Var
print(f"A={A} p0*mu={p0*mu} int_w1={int_w1:.10f} w0_acrt={w0_acrt:.10f} sum={int_w1+w0_acrt:.10f}")
print(f"min w1={w1.min()} max w1={w1.max()} H(dL)={H[0]} H(dU)={H[-1]}")
# decomposition (a): m'(l)=2l (if selection bias zero in this constructed m? integrand is deriv of m)
decomp_a = np.trapezoid(w1*2*ss, ss) + w0_acrt * (dL**2/dL)
print(f"decomp_a (deriv+jump)={decomp_a} diff vs beta={decomp_a-beta}")
# convex avg of derivs alone would be int_w1 weighted... if deriv constant=1 example:
# set m(d)=d (deriv 1) + jump? Let's do m(d)=d + K for treated d>=dL, m(0)=0. Then LATT(dL)=dL+K, deriv=1
for K in [0.0, 2.0]:
    CovK = Cov if False else None
    # E[D*m]: treated int t*(t+K) ft dt ; E[m]=ft int (t+K)
    EDm = ft*((dU**3-dL**3)/3 + K*(dU**2-dL**2)/2)
    EmK = ft*((dU**2-dL**2)/2 + K*(dU-dL))
    betaK = (EDm-mu*EmK)/Var
    # (a) with deriv=1, jump term LATT(dL)/dL = (dL+K)/dL
    decK = int_w1*1 + w0_acrt*((dL+K)/dL)
    print(f"K={K} betaK={betaK} decompK={decK} int_w1*1={int_w1} jump_contrib={w0_acrt*((dL+K)/dL)}")

# (b) lev weights
lev_int_treated = ft/Var * (((dU**2-mu*dU)-(dL**2-mu*dL))/2)  # int f(l)(l-mu)/Var
w0_lev = p0*(-mu)/Var
pos = ft/Var * (((dU**2-mu*dU)-(mu**2-mu*mu))/2) if mu>dL else None
# integral mu..dU f(l)(l-mu)/Var dl
pos = ft/Var * ((dU**2/2-mu*dU)-(mu**2/2-mu*mu))
neg_treated = ft/Var * ((mu**2/2-mu*mu)-(dL**2/2-mu*dL))  # negative quantity
print(f"lev int_treated={lev_int_treated} w0_lev={w0_lev} sum={lev_int_treated+w0_lev}")
print(f"lev pos_above_mu={pos} neg_treated_below_mu={neg_treated} neg_incl_untreated={neg_treated+w0_lev}")
# (c) scaled
int_ws = ft/Var * (((dU**3/3-mu*dU**2/2)-(dL**3/3-mu*dL**2/2)))
print(f"int w^s = {int_ws} (should 1)")

# (d) pairwise weights: total weight from treated-treated pairs and untreated-treated pairs
# beta = E_{pairs}[(h-l)^2 slope]/E[(h-l)^2] ??? Use formula Var = 1/2 E[(D-D')^2], Cov=1/2 E[(D-D')(m-m')]
# weight for ordered pair distinct values... compute total mass treated-treated vs 0-treated in symmetrized expectation
# E[(D-D')^2] components: treat-treat (both iid treated cont) + treat-zero cross (2*p0*(1-p0)*E[D^2|treated])
ED2_treated = (ft*(dU**3-dL**3)/3)/(1-p0)
cross = 2*p0*(1-p0)*ED2_treated  # contribution to E[(D-D')^2]
# treat-treat: 2*( (1-p0)^2 * Var_treated?) E[(D-D')^2 | both treated]=2*Var(D|treated)
Var_treated = ED2_treated - (mu/(1-p0))**2
tt = (1-p0)**2 * 2*Var_treated
total_pair = cross+tt
print(f"E[(D-D')^2]={total_pair} check 2Var={2*Var} treat-treat mass frac={tt/total_pair} zero-treat frac={cross/total_pair}")

# Binarized Wald numeric test: random discrete-ish continuous approximated by grid + atom at 0
# grid treated uniform, m(d)=d^2 ; compute conditional expectations by integration (include atom at 0 in low group)
# low group D<mu includes atom at 0 and treated [dL,mu)
mu_val=mu
# high: E[w1 m | D>mu], w1=(d-mu)/a, a=E[d-mu|d>mu]
# unconditional integrals over treated density ft
def integ(f, lo, hi): return f(hi)-f(lo)
# high integrals
Ph = ft*(dU-mu)
a_exp = (ft*((dU**2/2-mu*dU)-(mu**2/2-mu*mu)))/Ph
Eh_wm = (ft/Ph/a_exp) * (((dU**4/4 - mu*dU**3/3) - (mu**4/4 - mu*mu**3/3)))  # int (d-mu)d^2
Eh_wd = (ft/Ph/a_exp) * (((dU**3/3 - mu*dU**2/2) - (mu**3/3 - mu*mu**2/2)))
# low: D<mu : atom p0 at 0 (w0(0)=mu/b) plus treated [dL,mu)
Pl = p0 + ft*(mu-dL)
# b = E[mu-D | D<mu]  (equation version) vs b_le version same (no atom at mu, prob zero)
b_exp = (p0*mu + ft*((mu*dL - dL**2/2) - (mu*mu - mu**2/2))*-1) # messy compute directly below
# direct: E[mu-D | low] numerator = p0*mu + int_{dL}^{mu} (mu-t)ft dt
num_b = p0*mu + ft*(mu*(mu-dL) - (mu**2-dL**2)/2)
b_exp = num_b/Pl
# footnote version D<=mu same since no atom at mu
# E[w0 m | low], w0=(mu-d)/b ; atom contributes w0(0)*m(0)=0
El_wm = (ft/Pl/b_exp) * (mu*(mu**3-dL**3)/3 - (mu**4-dL**4)/4)
El_wd = (p0/Pl)*(mu/b_exp)*0 + (ft/Pl/b_exp) * (mu*(mu**2-dL**2)/2 - (mu**3-dL**3)/3)
# atom term for wd: w0(0)*0 in expectation over low: (p0/Pl)*(mu/b)*0 =0 already
wald = (Eh_wm-El_wm)/(Eh_wd-El_wd)
print(f"a={a_exp} b={b_exp} Ph={Ph} Pl={Pl} Eh_wm={Eh_wm} El_wm={El_wm} Eh_wd={Eh_wd} El_wd={El_wd}")
print(f"binarized wald={wald} beta={beta} diff={wald-beta}")
print(f"application ratio 0.60/0.53={0.60/0.53}")
