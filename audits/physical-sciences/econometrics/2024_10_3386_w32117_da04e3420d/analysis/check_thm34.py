import numpy as np
from scipy import integrate

# Distribution: P0=0.5, D|D>0 ~ Uniform[1,2]  (dL=1,dU=2)
p0=0.5
f = lambda l: 0.5 if 1<=l<=2 else 0.0  # unconditional density on >0
mu = 0.5*1.5
ED2 = integrate.quad(lambda l: l*l*f(l),1,2)[0]
var = ED2-mu**2
print(f"mu={mu} ED2={ED2} var={var} p0={p0}")

def P_ge(l):
    return integrate.quad(lambda x: f(x), l, 2)[0] if l<2 else 0.0
def E_D_ge(l):
    pg=P_ge(l)
    if pg==0: return np.nan
    return integrate.quad(lambda x: x*f(x), l, 2)[0]/pg

# integrals of weights
wlev_int_pos = integrate.quad(lambda l: (l-mu)*f(l)/var,1,2)[0]
wlev0 = -mu*p0/var
print(f"wlev integral>0={wlev_int_pos:.6f} wlev0={wlev0:.6f} sum={wlev_int_pos+wlev0:.6f}  mu*p0/var={mu*p0/var:.6f}")

ws_int = integrate.quad(lambda l: l*(l-mu)*f(l)/var,1,2)[0]
print(f"ws integral>0={ws_int:.6f} (claimed 1)")

# wacrt1
def wacrt1(l):
    return (E_D_ge(l)-mu)*P_ge(l)/var
wacrt_int = integrate.quad(lambda l: wacrt1(l),1,2)[0]
wacrt0 = 1.0 * (1.5-mu)*0.5/var  # dL*(E[D|D>0]-mu)P(D>0)/var
print(f"wacrt1 integral={wacrt_int:.6f} wacrt0={wacrt0:.6f} sum={wacrt_int+wacrt0:.6f}")

# w2x2
# integral_{h>l>0} (h-l)^2 f(h)f(l)/var dh dl
def inner(l):
    return integrate.quad(lambda h: (h-l)**2*f(h)*f(l)/var, l, 2)[0]
w22_int = integrate.quad(inner,1,2)[0]
w220_int = integrate.quad(lambda h: h*h*f(h)*p0/var,1,2)[0]
print(f"w2x2_1 double integral={w22_int:.6f} w2x2_0 integral={w220_int:.6f} sum={w22_int+w220_int:.6f}")

# Test decompositions for arbitrary m(l)=E[dY|D=l], m0=m(0)
for name,m,mp in [
    ("m=l^2", lambda l: l*l, lambda l: 2*l),
    ("m=exp(l)", lambda l: np.exp(l), lambda l: np.exp(l)),
    ("m=1+2l+0.3l^2", lambda l: 1+2*l+0.3*l*l, lambda l: 2+0.6*l),
]:
    m0=m(0.0)
    # beta = Cov(D,m(D))/var = E[(D-mu)m(D)]/var ; D=0 atom contributes (0-mu)*m0*p0
    beta = ((0-mu)*m0*p0 + integrate.quad(lambda l:(l-mu)*m(l)*f(l),1,2)[0])/var
    # (b) levels
    beta_b = integrate.quad(lambda l: (l-mu)*f(l)/var*(m(l)-m0),1,2)[0]  # + w0*0
    # (c) scaled
    beta_c = integrate.quad(lambda l: l*(l-mu)*f(l)/var*(m(l)-m0)/l,1,2)[0]
    # (a) under SPT: selection bias 0, integrand mp(l); plus w0*ATT(dL)/dL
    beta_a = integrate.quad(lambda l: wacrt1(l)*mp(l),1,2)[0] + wacrt0*(m(1.0)-m0)/1.0
    # (d) under SPT: integrand (m(h)-m(l))/(h-l)
    def inner_d(l):
        return integrate.quad(lambda h: (h-l)**2*f(h)*f(l)/var * (m(h)-m(l))/(h-l) if h>l else 0, l,2)[0]
    beta_d = integrate.quad(inner_d,1,2)[0] + integrate.quad(lambda h: h*h*f(h)*p0/var*(m(h)-m0)/h,1,2)[0]
    print(f"\n{name}: beta={beta:.8f} b={beta_b:.8f} c={beta_c:.8f} a={beta_a:.8f} d={beta_d:.8f}")

# Edge case: dL > mu . e.g. P0=0.9, D| >0 ~ Uniform[10,11]; mu=0.1*10.5=1.05 <10
print("\n--- edge dL>mu ---")
p0b=0.9
fb=lambda l: 0.1 if 10<=l<=11 else 0.0
mu_b=0.1*10.5
var_b=integrate.quad(lambda l:l*l*fb(l),10,11)[0]-mu_b**2
print("mu=",mu_b,"var=",var_b)
print("wlev sign on treated support: l-mu >0 for all l>=10, so no negative treated weights")
wlev_int_b=integrate.quad(lambda l:(l-mu_b)*fb(l)/var_b,10,11)[0]
print(f"integral>0 wlev={wlev_int_b:.6f} wlev0={-mu_b*p0b/var_b:.6f} sum={wlev_int_b-mu_b*p0b/var_b:.6f}")

# Treated-only beta sensitivity illustration: construct D,m above example1, compute beta full vs treated-only
print("\n--- untreated-drop sensitivity (illustrative m) ---")
for name,m in [("m=l^2",lambda l:l*l),("m=exp",lambda l:np.exp(l))]:
    m0=m(0)
    beta_full=((0-mu)*m0*p0+integrate.quad(lambda l:(l-mu)*m(l)*f(l),1,2)[0])/var
    # treated only: mu_t=1.5 var_t=Var U[1,2]=1/12 ; beta_t=Cov_t(D,m)/var_t
    mu_t=1.5; var_t=1/12
    beta_t=integrate.quad(lambda l:(l-mu_t)*m(l)*0.5/var_t,1,2)[0]  # density cond =1 on [1,2], weight? careful: E_t[(D-mu_t)m]/var_t = int (l-mu_t)m(l)*1 dl/var_t
    beta_t2=integrate.quad(lambda l:(l-mu_t)*m(l)*1.0/var_t,1,2)[0]
    print(name, f"full={beta_full:.4f} treatedonly={beta_t2:.4f} ratio={beta_t2/beta_full:.3f}")
