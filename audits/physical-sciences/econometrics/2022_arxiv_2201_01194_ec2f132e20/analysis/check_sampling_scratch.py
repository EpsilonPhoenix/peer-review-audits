import numpy as np, itertools
rng=np.random.default_rng(0)

# 1 Canonical TWFE = sample DiD balanced panel (hardcoded simulated data as check)
N=30; D=(rng.random(N)<0.4).astype(int)
Y1=rng.normal(size=N); Y2=Y1+0.5+2*D+rng.normal(scale=.3,size=N)
tau_hat=(Y2[D==1].mean()-Y1[D==1].mean())-(Y2[D==0].mean()-Y1[D==0].mean())
# TWFE via within transformation: regress demeaned Y on demeaned X (1[t=2]*D)
Y=np.column_stack([Y1,Y2]); X=np.outer(D,[0,1]).astype(float)
Ydm=Y-Y.mean(axis=1,keepdims=True)-Y.mean(axis=0,keepdims=True)+Y.mean()
Xdm=X-X.mean(axis=1,keepdims=True)-X.mean(axis=0,keepdims=True)+X.mean()
beta=(Xdm*Ydm).sum()/(Xdm*Xdm).sum()
print("check1 canonical TWFE vs DiD", tau_hat, beta, abs(tau_hat-beta))

# 2 Cluster-level decomposition Eq: aggregated equal-weight OLS = beta + avg treated Deta - avg control Deta
J=12; J1=4; Dj=np.array([1]*J1+[0]*(J-J1)); beta_true=1.7
alpha=rng.normal(size=J); phi=np.array([0.,0.4]); nu=rng.normal(scale=.5,size=(J,2)); eps=rng.normal(scale=.2,size=(J,2))
Yjt=alpha[:,None]+phi[None,:]+np.outer(Dj,[0,1])*beta_true+nu+eps
beta_hat=Yjt[Dj==1,1].mean()-Yjt[Dj==1,0].mean()-(Yjt[Dj==0,1].mean()-Yjt[Dj==0,0].mean())
eta=nu+eps; Deta=eta[:,1]-eta[:,0]
rhs=beta_true+Deta[Dj==1].mean()-Deta[Dj==0].mean()
print("check2 cluster decomposition", beta_hat, rhs, abs(beta_hat-rhs))

# 2b individual-level TWFE with unequal cluster sizes differs from equal-weight cluster estimator (scope wording check)
sizes=np.array([100,1,1,1,50,50,50,50,50,50,50,50])
# construct cluster means above, expand individual Y with within means = same values (eps zero within) for illustration
rows=[]; 
for j in range(J):
    for k in range(sizes[j]): rows.append((j,Dj[j],Yjt[j,0],Yjt[j,1]))
# individual DiD (unit-weighted) from expanded means: each unit outcome = cluster mean trend
dY=np.array([r[3]-r[2] for r in rows]); dd=np.array([r[1] for r in rows])
unit_did=dY[dd==1].mean()-dY[dd==0].mean()
print("check2b unit-weighted vs cluster-equal (unequal n_j)", unit_did, beta_hat)

# 3 Finite-pop design identity under FIXED N1 complete randomization
# N=6, fix N1=2, unequal inclusion probs via weighted sampling without replacement enumeration is hard;
# use equal probs pi=1/3, PT trivially holds in weighted sense? sum(pi-1/3)Deltay0=0.
DY0=np.array([0.,1,2,5,3,4]); tau=np.array([1.,2,0,3,1,4])
vals=[]; taus=[]
for treated in itertools.combinations(range(6),2):
    mask=np.zeros(6,bool); mask[list(treated)]=True
    obs=DY0+mask*tau
    est=obs[mask].mean()-obs[~mask].mean(); vals.append(est); taus.append(tau[mask].mean())
print("check3 fixed-N1 E[tauhat], E[finite ATT], diff", np.mean(vals), np.mean(taus), np.mean(vals)-np.mean(taus))

# 3b Bernoulli (random N1) unequal pi satisfying EXPECTED PT sum(pi-pibar)DY0=0: does identity hold conditional 0<N1<N?
pi=np.array([.2,.4,.3,.5,.2,.4]); pibar=pi.mean()
# adjust DY0? Instead construct DY0 orthogonal to pi-pibar: project random DY0
v=DY0-DY0.mean(); u=pi-pibar; DY0b=v - u*(u@v)/(u@u)
print(" PT expected check", (u*DY0b).sum())
num=0; den=0; numtau=0
for mask_tuple in itertools.product([0,1],repeat=6):
    mask=np.array(mask_tuple,bool)
    if mask.sum()==0 or mask.sum()==6: continue
    p=np.prod(np.where(mask,pi,1-pi)); obs=DY0b+mask*tau
    est=obs[mask].mean()-obs[~mask].mean()
    num+=p*est; numtau+=p*tau[mask].mean(); den+=p
print("check3b Bernoulli conditional E tauhat vs E finiteATT diff", num/den-numtau/den, num/den, numtau/den)

# 4 Donald-Lang df edge
for Jtot,J1v in [(2,1),(3,1),(5,2),(50,3)]:
    print(f"check4 J={Jtot} J1={J1v} df=J-2={Jtot-2}")

# 5 FRT signed vs absolute: permuted t approx N(0,1) quantiles
from math import erf, sqrt
# use scipy if available for norm ppf/cdf
try:
    from scipy.stats import norm
    print("check5 signed 95th pct", norm.ppf(.95), "P(T<=-5)=", norm.cdf(-5), "percentile of -5", 100*norm.cdf(-5))
    print("check5 abs 95th pct", norm.ppf(.975))
except Exception as e:
    print("scipy unavailable", e)

# 6 Appendix identity numeric: random potential outcomes clusters unequal sizes, verify decomposition (cluster-weighted)
rng=np.random.default_rng(1)
J=8; Dj2=np.array([1,1,1,0,0,0,0,0]); sizes2=np.array([3,5,2,4,1,6,2,3])
Y0=rng.normal(size=(J,2)); tau_i=rng.normal(2,0.5,size=(J,2)); tau_i[:,0]=0
# cluster means of Y0(0) trends and effects
cl_trend0=Y0[:,1]-Y0[:,0]
cl_tau=(tau_i[:,1])  # period2 effect individual (t1 effect 0)
# observed cluster trend: treated cl_tau+cl_trend0 (means same), control cl_trend0
obs_trend=np.where(Dj2==1, cl_trend0+cl_tau, cl_trend0)
tauhat_cl=obs_trend[Dj2==1].mean()-obs_trend[Dj2==0].mean()
tau2_cl_pop=cl_tau[Dj2==1].mean()  # empirical cluster-weighted treated effect analogue
# decomposition terms using population (here empirical treated/control means as population analogues)
# Delta nu0_j = trend0_j - mean trend0 given Dj ; Delta nu1_treated only = tau_j - tau2_cl_pop
mu_common=0.7  # common population mean under PT: E[trend0|D=1]=E[trend0|D=0]=mu
dnu0=cl_trend0-mu_common
dnu1=np.where(Dj2==1,cl_tau-tau2_cl_pop,0)
epsilon_terms=0 # cluster means: individual deviations average to cluster expectations by construction here
rhs2=tau2_cl_pop + (dnu0+dnu1)[Dj2==1].mean() - (dnu0+dnu1)[Dj2==0].mean() + epsilon_terms
print("check6 appendix cluster decomposition (no within variation)", tauhat_cl, rhs2, abs(tauhat_cl-rhs2))
