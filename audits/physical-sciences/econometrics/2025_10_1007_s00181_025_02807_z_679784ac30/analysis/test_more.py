import numpy as np
rng=np.random.default_rng(7)
def ols(X,y):
    b, *_ = np.linalg.lstsq(X,y,rcond=None); return b
def md(a,b): return float(np.max(np.abs(np.array(a,float)-np.array(b,float))))

# ---- All eventually treated: cohorts 3,4,5,6 (=T), no never. Drop dT(=6) cells/controls, tau^(g:T)
T=6; cohorts=[3,4,5,6]; units=sum(([g]*35 for g in cohorts),[]); N=len(units); garr=np.array(units)
x=rng.normal(size=(N,1)); y=np.zeros((N,T)); ci=rng.normal(size=N)
for i,g in enumerate(garr):
    for t in range(1,T+1):
        v=ci[i]+0.4*t+x[i,0]*(0.3+ (0.2*t if t>=2 else 0))
        if g<=t: v+= 1.0+0.3*(t-g)+0.5*(x[i,0]-x[garr==g,0].mean())
        y[i,t-1]=v+rng.normal(scale=.6)
def dg(i,g): return 1.0 if garr[i]==g else 0.0
def fst(t,s): return 1.0 if t==s else 0.0
def wt(i,t): return 1.0 if garr[i]<=t else 0.0
xbar={g:x[garr==g].mean(axis=0) for g in cohorts}
cells=[(g,s) for g in [3,4,5] for s in range(g,T+1)]  # drop cohort T cells
def controls_alltreated(i,t):
    r=[1.0]+[dg(i,g) for g in [3,4,5]]+[x[i,0]]
    for g in [3,4,5]: r.append(dg(i,g)*x[i,0])
    r+=[fst(t,s) for s in range(2,T+1)]
    for s in range(2,T+1): r.append(fst(t,s)*x[i,0])
    return r
def treat_mat(leads=False):
    X=[]
    for i in range(N):
        for t in range(1,T+1):
            r=[dg(i,g)*fst(t,s) for g,s in cells]
            for g,s in cells: r.append(dg(i,g)*fst(t,s)*(x[i,0]-xbar[g][0]))
            X.append(r)
    return np.array(X)
Xc=np.array([controls_alltreated(i,t) for i in range(N) for t in range(1,T+1)])
Xt=treat_mat(); yv=y.reshape(-1)
b_pols=ols(np.hstack([Xt,Xc]),yv); tau_pols=b_pols[:len(cells)]
mask=np.array([[wt(i,t)==0 for t in range(1,T+1)] for i in range(N)]).reshape(-1)
bf=ols(Xc[mask],yv[mask]); resid=yv-Xc@bf
tau_imp=[]
for g,s in cells:
    vals=[resid[i*T+s-1] for i in range(N) if garr[i]==g]
    tau_imp.append(np.mean(vals))
print("All-treated POLS vs cohort-imp (dropped dT) tau diffs", md(tau_pols,tau_imp))
# ETWFE dropping dT cells: treat + unit FE + time + fx
Xet=[]
for i in range(N):
    for t in range(1,T+1):
        r=list(np.eye(N)[i])+[fst(t,s) for s in range(2,T+1)]+[fst(t,s)*x[i,0] for s in range(2,T+1)]
        Xet.append(r)
b_et=ols(np.hstack([Xt,np.array(Xet)]),yv)
print("All-treated POLS vs ETWFE tau diffs", md(tau_pols,b_et[:len(cells)]))
# BJS: first step unit FE+time+fx on wit=0 (f_T and f_T x dropped automatically as zero cols in that subsample -> lstsq min-norm may differ; use pinv with dropped zero cols)
Xb=np.array(Xet)
keep=[j for j in range(Xb.shape[1]) if np.any(Xb[mask,j]!=0)]
bb=np.zeros(Xb.shape[1]); bb[keep]=ols(Xb[mask][:,keep],yv[mask])
resb=yv-Xb@bb; tau_bjs=[]
for g,s in cells: tau_bjs.append(np.mean([resb[i*T+s-1] for i in range(N) if garr[i]==g]))
print("All-treated POLS vs BJS(dropped zero cols) tau diffs", md(tau_pols,tau_bjs))

# ---- Time-varying covariates §10.1: cohorts 3,4,inf ; T=5 scalar xt
rng=np.random.default_rng(3); T=5; cohorts=[3,4,10**9]; units=sum(([g]*40 for g in cohorts),[]); N=len(units); garr=np.array(units)
xt=rng.normal(size=(N,T)); y=np.zeros((N,T)); ci=rng.normal(size=N)
def dg2(i,g): return 1.0 if garr[i]==g else 0.0
def wt2(i,t): return 1.0 if garr[i]<=t else 0.0
for i,g in enumerate(garr):
    for t in range(1,T+1):
        v=ci[i]+0.3*t+xt[i,t-1]*(0.5+0.1*t)
        if g<=t: v+=2+0.2*t
        y[i,t-1]=v+rng.normal(scale=.5)
cells2=[(g,s) for g in [3,4] for s in range(g,T+1)]
xbar_gs={(g,s): xt[(garr==g),s-1].mean() for g,s in cells2}
def ctrl_tv(i,t):
    r=[1.0]+[dg2(i,g) for g in [3,4]]+[xt[i,t-1]]+[dg2(i,g)*xt[i,t-1] for g in [3,4]]
    r+=[fst(t,s) for s in range(2,T+1)]+[fst(t,s)*xt[i,t-1] for s in range(2,T+1)]
    return r
def treat_tv():
    X=[]
    for i in range(N):
        for t in range(1,T+1):
            r=[dg2(i,g)*fst(t,s) for g,s in cells2]
            for g,s in cells2: r.append(dg2(i,g)*fst(t,s)*(xt[i,t-1]-xbar_gs[(g,s)]))
            X.append(r)
    return np.array(X)
Xc2=np.array([ctrl_tv(i,t) for i in range(N) for t in range(1,T+1)]); Xt2=treat_tv(); yv=y.reshape(-1)
b_p2=ols(np.hstack([Xt2,Xc2]),yv)
mask2=np.array([[wt2(i,t)==0 for t in range(1,T+1)] for i in range(N)]).reshape(-1)
bf2=ols(Xc2[mask2],yv[mask2]); res2=yv-Xc2@bf2
tau_imp2=[np.mean([res2[i*T+s-1] for i in range(N) if garr[i]==g]) for g,s in cells2]
print("TV-cov POLS vs imputation tau diffs", md(b_p2[:len(cells2)],tau_imp2))
# TWFE version: treat + unit FE + time + fx + xt + dg*xt (drop time-const)
Xtw=[]
for i in range(N):
    for t in range(1,T+1):
        r=list(np.eye(N)[i])+[fst(t,s) for s in range(2,T+1)]+[fst(t,s)*xt[i,t-1] for s in range(2,T+1)]+[xt[i,t-1]]+[dg2(i,g)*xt[i,t-1] for g in [3,4]]
        Xtw.append(r)
b_tw=ols(np.hstack([Xt2,np.array(Xtw)]),yv)
print("TV-cov POLS vs TWFE tau diffs (paper says no longer same)", md(b_p2[:len(cells2)],b_tw[:len(cells2)]))
# Expanded POLS: add xbar_i as extra time-constant covariate fully interacted (z=(xt,xbar_i))
xbar_i=xt.mean(axis=1)
def ctrl_exp(i,t):
    z=np.array([xt[i,t-1], xbar_i[i]])
    r=[1.0]+[dg2(i,g) for g in [3,4]]+list(z)
    for g in [3,4]: r+=list(dg2(i,g)*z)
    r+=[fst(t,s) for s in range(2,T+1)]
    for s in range(2,T+1): r+=list(fst(t,s)*z)
    return r
def treat_exp():
    X=[]
    for i in range(N):
        for t in range(1,T+1):
            r=[dg2(i,g)*fst(t,s) for g,s in cells2]
            for g,s in cells2:
                zx=np.array([xt[i,t-1]-xbar_gs[(g,s)], xbar_i[i]-xt[garr==g].mean()])
                r+=list(dg2(i,g)*fst(t,s)*zx)
            X.append(r)
    return np.array(X)
Xce=np.array([ctrl_exp(i,t) for i in range(N) for t in range(1,T+1)]); Xte=treat_exp()
b_pe=ols(np.hstack([Xte,Xce]),yv)
print("TV-cov EXPANDED POLS (with xbar_i interacted) vs TWFE tau diffs", md(b_pe[:len(cells2)], b_tw[:len(cells2)]))
print("TV-cov EXPANDED POLS vs TWFE moderating(xt) diffs", md(b_pe[len(cells2):len(cells2)+2*len(cells2):2] if False else [b_pe[len(cells2)+2*j] for j in range(len(cells2))], [b_tw[len(cells2)+j] for j in range(len(cells2))]))

# ---- Cluster-robust t invariance Sec8/Sec6.1 simple T=3, single cohort at 3
rng=np.random.default_rng(11); N=120; d=rng.integers(0,2,N); y3=rng.normal(size=(N,3))+d[:,None]*np.array([0,1,2])
def cluster_t(X,yv,clusters,idx):
    b=ols(X,yv); resid=yv-X@b
    XtXi=np.linalg.pinv(X.T@X)
    meat=np.zeros((X.shape[1],X.shape[1]))
    for c in np.unique(clusters):
        m=clusters==c; score=X[m].T@resid[m]; meat+=np.outer(score,score)
    V=XtXi@meat@XtXi
    return b[idx]/np.sqrt(V[idx,idx]), b[idx]
clusters=np.repeat(np.arange(N),3); yv3=y3.reshape(-1)
def build(kind):
    X=[]
    for i in range(N):
        for t in range(1,4):
            base=[1,d[i],1 if t==2 else 0,1 if t==3 else 0]
            if kind=='trend': base.append(d[i]*t)
            elif kind=='f1': base.append(d[i]*(1 if t==1 else 0))
            elif kind=='f2': base.append(d[i]*(1 if t==2 else 0))
            base.append(d[i]*(1 if t==3 else 0)); X.append(base)
    return np.array(X,float)
for kind in ['trend','f1','f2']:
    X=build(kind); tt,bb=cluster_t(X,yv3,clusters,4); print(f"Sec8 t-stat {kind}: t={tt:.6f} coef={bb:.6f}")
