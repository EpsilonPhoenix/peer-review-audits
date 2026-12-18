import numpy as np
rng=np.random.default_rng(42)
T=6; cohorts=[3,4,5,6,10**9]
def one_rep(Nper=120):
    units=sum(([g]*Nper for g in cohorts),[]); N=len(units); garr=np.array(units)
    x=rng.normal(size=N)  # scalar, E[x|g]=0 all g for simplicity; sample means differ
    y=np.zeros((N,T))
    # NT: alpha=0, beta_g = g*0.2 (for treated cohorts, 0 for never), kappa=0.5, xi_g=0.3, gamma_t=0.4*t, pi_t=0.1*t
    beta={g:(g*0.2 if g<10**8 else 0.0) for g in cohorts}
    for i,g in enumerate(garr):
        for t in range(1,T+1):
            v=beta[g]+0.5*x[i]+(0.3*x[i] if g<10**8 else 0)+0.4*t+0.1*t*x[i]
            if g<=t:
                # TE: tau_gt = 1+0.1*t, delta=0.8*(x-0)
                v+= (1+0.1*t)+0.8*x[i]
            y[i,t-1]=v+rng.normal(scale=1.0)
    # build POLS 5.3 with sample cohort means
    treated=[3,4,5,6]; cells=[(g,s) for g in treated for s in range(g,T+1)]
    xbar={g:x[garr==g].mean() for g in treated}
    rows=[]; 
    for i,g in enumerate(garr):
        for t in range(1,T+1):
            r=[]
            for (gg,s) in cells: r.append(1.0 if (g==gg and t==s) else 0.0)
            for (gg,s) in cells: r.append((1.0 if (g==gg and t==s) else 0.0)*(x[i]-xbar[gg]))
            r.append(1.0)
            for gg in treated: r.append(1.0 if g==gg else 0.0)
            r.append(x[i])
            for gg in treated: r.append((1.0 if g==gg else 0.0)*x[i])
            for s in range(2,T+1): r.append(1.0 if t==s else 0.0)
            for s in range(2,T+1): r.append((1.0 if t==s else 0.0)*x[i])
            rows.append(r)
    X=np.array(rows); yv=y.reshape(-1)
    XtXi=np.linalg.inv(X.T@X); b=XtXi@(X.T@yv); resid=yv-X@b
    # cluster by i
    meat=np.zeros((X.shape[1],X.shape[1])); R=resid.reshape(N,T); Xr=X.reshape(N,T,-1)
    for i in range(N):
        sc=Xr[i].T@R[i]; meat+=np.outer(sc,sc)
    V=XtXi@meat@XtXi
    return b, V, cells

target=(4,5); true_tau=1+0.1*5
ests=[]; ses=[]
R=400
for r in range(R):
    b,V,cells=one_rep()
    j=cells.index(target); ests.append(b[j]); ses.append(np.sqrt(V[j,j]))
ests=np.array(ests); ses=np.array(ses)
print(f"target tau_{target} true={true_tau}")
print(f"empirical SD={ests.std(ddof=1):.4f} mean={ests.mean():.4f} bias={ests.mean()-true_tau:.4f}")
print(f"mean cluster SE={ses.mean():.4f} median={np.median(ses):.4f} ratio SE/SD={ses.mean()/ests.std(ddof=1):.3f}")
cov=np.mean(np.abs(ests-true_tau)<=1.96*ses); print(f"95% coverage={cov:.3f}")
