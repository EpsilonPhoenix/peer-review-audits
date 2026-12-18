import numpy as np
rng=np.random.default_rng(0)
def ols(X,y):
    beta,res,rank,sv=np.linalg.lstsq(X,y,rcond=None)
    return beta
def maxdiff(a,b): return float(np.max(np.abs(np.array(a)-np.array(b)))) if len(a) else 0.0

# ---------- Theorem 3.1 / Corollary 3.2 generic ----------
N,T,K=60,5,2
x=rng.normal(size=(N,T,K)); z=rng.normal(size=(N,2)); m=rng.normal(size=(T,2))
y=rng.normal(size=(N,T))+ x@rng.normal(size=K)
def vec(A): return A.reshape(-1) if A.ndim==2 else A.reshape(N*T,-1)
yv=y.reshape(-1)
# TWFE: y on x, unit dummies, time dummies t=2..T (no intercept separate)
unit=np.eye(N)[:, :, None].repeat(T,axis=1)  # N,T,N?
# build design observation order i major, t minor: index i*T+t
rows=[]
X_twm=[]; X_twfe=[]
xbar_i=x.mean(axis=1); xbar_t=x.mean(axis=0); xbar=x.mean(axis=(0,1))
for i in range(N):
    for t in range(T):
        X_twfe.append(np.concatenate([x[i,t], np.eye(N)[i], [1.0 if t==s else 0.0 for s in range(1,T)]]))
        X_twm.append(np.concatenate([[1.0], x[i,t], xbar_i[i], xbar_t[t], z[i], m[t]]))
X_twfe=np.array(X_twfe); X_twm=np.array(X_twm)
b_twfe=ols(X_twfe,yv)[:K]; b_twm_full=ols(X_twm,yv); b_twm=b_twm_full[1:1+K]
print("Thm3.1 beta diff", maxdiff(b_twfe,b_twm))
# drop zi,mt from TWM
b_twm2=ols(X_twm[:,:1+3*K],yv)[1:1+K]
print("Thm3.1 drop zi,mt diff", maxdiff(b_twfe,b_twm2))
# Corollary RE GLS one-way: transform theta quasi-demean per unit; regressors same as (3.2)
for theta in [0.0,0.3,0.7,1.0]:
    # transform y and each regressor: v_it - theta*vbar_i.
    def qd(M):
        M=M.reshape(N,T,-1); return (M - theta*M.mean(axis=1,keepdims=True)).reshape(N*T,-1)
    b_re=ols(qd(X_twm), qd(yv.reshape(-1,1)).reshape(-1))
    print(f" Cor3.2 theta={theta} all-coef diff vs POLS", maxdiff(b_re,b_twm_full), " beta diff", maxdiff(b_re[1:1+K],b_twm))

# ---------- Staggered: q=3,T=6 cohorts 3,4,5,6,inf ----------
T=6; q=3; cohorts=[3,4,5,6,10**9]
Ng={} ; 
units=[]
for g in cohorts: units += [g]*40
N=len(units); garr=np.array(units)
x=rng.normal(size=(N,2)); tau={}
y=np.zeros((N,T)); ci=rng.normal(size=N)
for i,g in enumerate(garr):
    for t in range(1,T+1):
        val=ci[i]+0.3*t + x[i]@[0.5,-0.2] + (0.2*t*x[i,0] if t>=2 else 0)
        if g<=t:
            val+= (g*0.1+t*0.05) + (x[i,0]-0.3)*0.4  # heterogeneous (not centered - fine for algebra)
        y[i,t-1]=val+rng.normal(scale=0.7)
def dg(i,g): return 1.0 if garr[i]==g else 0.0
def fst(t,s): return 1.0 if t==s else 0.0
def wt(i,t): return 1.0 if garr[i]<=t else 0.0
xbar_g={g: x[garr==g].mean(axis=0) if np.any(garr==g) else np.zeros(2) for g in [3,4,5,6]}
treat_cells=[(g,s) for g in [3,4,5,6] for s in range(g,T+1)]
# POLS 5.3
def build_pols():
    cols=[]; names=[]
    rows=[]
    for i in range(N):
        for t in range(1,T+1):
            r=[]
            for (g,s) in treat_cells: r.append(wt(i,t)*dg(i,g)*fst(t,s))
            for (g,s) in treat_cells: r.append(wt(i,t)*dg(i,g)*fst(t,s)*(x[i]-xbar_g[g][0] if False else (x[i]-xbar_g[g]))[0] if False else 0)
            rows.append(r)
    return rows
# easier construct with loops properly
def design_pols(hetero_trends=False, leads=False):
    X=[]; 
    cells=[]
    # control part definitions later by slicing? Build full
    for i in range(N):
        for t in range(1,T+1):
            r=[1.0]
            r+=[dg(i,g) for g in [3,4,5,6]]
            r+=list(x[i])
            for g in [3,4,5,6]: r+=list(dg(i,g)*x[i])
            r+=[fst(t,s) for s in range(2,T+1)]
            for s in range(2,T+1): r+=list(fst(t,s)*x[i])
            if leads:
                # pre cells s<g, s!=g-1 ; plus post cells are treat part below separate? We'll append lead dummies+interactions as extra varying, treat cells as varying too via loop below
                pass
            X.append(r)
    return np.array(X)
def treat_design(leads=False, hetero=False):
    X=[]; idx={}
    for i in range(N):
        for t in range(1,T+1):
            r=[]
            cells_t=[]
            # post
            for (g,s) in treat_cells:
                r.append(dg(i,g)*fst(t,s)); cells_t.append(('tau',g,s))
            for (g,s) in treat_cells:
                v=dg(i,g)*fst(t,s)*(x[i]-xbar_g[g]); r+=list(v); cells_t.append(('delta',g,s))
            if leads:
                for g in [3,4,5,6]:
                    for s in range(1,g-1):
                        r.append(dg(i,g)*fst(t,s)); cells_t.append(('theta',g,s))
                for g in [3,4,5,6]:
                    for s in range(1,g-1):
                        r+=list(dg(i,g)*fst(t,s)*(x[i]-xbar_g[g])); cells_t.append(('theta_delta',g,s))
            if hetero:
                for g in [3,4,5,6]:
                    r.append(dg(i,g)*t); cells_t.append(('trend',g,0))
                for g in [3,4,5,6]:
                    r+=list(dg(i,g)*t*(x[i]-xbar_g[g])); cells_t.append(('trend_delta',g,0))
            X.append(r)
    return np.array(X), cells_t
yv=y.reshape(-1)
mask=np.array([[wt(i,t)==0 for t in range(1,T+1)] for i in range(N)]).reshape(-1)
# Cohort imputation (Procedure 4.1): first step on wit=0 with controls (1,dg,x,dg x, f2.., f x)
Xc=design_pols()
b_first=ols(Xc[mask], yv[mask])
# prediction NT for all obs using b_first; residuals; tau = avg residual in cell
pred=Xc@b_first; resid=yv-pred
tau_imp={}
idx=0
for i in range(N):
    for t in range(1,T+1):
        if wt(i,t): tau_imp.setdefault((garr[i],t),[]).append(resid[idx])
        idx+=1
tau_imp={k:float(np.mean(v)) for k,v in tau_imp.items()}
# POLS long
Xt,cells=treat_design()
Xfull=np.hstack([Xt,Xc])
b_pols=ols(Xfull,yv)
tau_pols={ (g,s): b_pols[j] for j,(typ,g,s) in enumerate(cells) if typ=='tau'}
print("Prop5.2 POLS vs cohort imp tau maxdiff", max(k for k in tau_imp), maxdiff([tau_imp[k] for k in sorted(tau_imp)],[tau_pols[k] for k in sorted(tau_imp)]))
print(" control coefs equal?", maxdiff(b_pols[Xt.shape[1]:], b_first))
# ETWFE: treat design + unit FE + time FE + f x (drop time-constant controls)
Xet=[]; 
for i in range(N):
    for t in range(1,T+1):
        r=list(np.eye(N)[i])+[fst(t,s) for s in range(2,T+1)]
        for s in range(2,T+1): r+=list(fst(t,s)*x[i])
        Xet.append(r)
b_et=ols(np.hstack([Xt,np.array(Xet)]),yv)
tau_et={ (g,s): b_et[j] for j,(typ,g,s) in enumerate(cells) if typ=='tau'}
print(" ETWFE vs POLS tau", maxdiff([tau_pols[k] for k in sorted(tau_pols)],[tau_et[k] for k in sorted(tau_pols)]))
# RE GLS on POLS regressors (same Xfull), theta grid
for theta in [0.2,0.8]:
    def qd(M):
        M=M.reshape(N,T,-1); return (M-theta*M.mean(axis=1,keepdims=True)).reshape(N*T,-1)
    b_re=ols(qd(Xfull), qd(yv.reshape(-1,1)).reshape(-1))
    print(f" RE theta={theta} vs POLS all", maxdiff(b_re,b_pols))
# BJS: first step wit=0: unit FE + time FE + fx ; predict treated, avg resid by cell
Xb=np.array(Xet)  # unit, time, fx
bb=ols(Xb[mask], yv[mask])
resb=yv-Xb@bb
tau_bjs={}
idx=0
for i in range(N):
    for t in range(1,T+1):
        if wt(i,t): tau_bjs.setdefault((garr[i],t),[]).append(resb[idx])
        idx+=1
tau_bjs={k:float(np.mean(v)) for k,v in tau_bjs.items()}
print(" BJS vs POLS tau", maxdiff([tau_pols[k] for k in sorted(tau_pols)],[tau_bjs[k] for k in sorted(tau_pols)]))
# Leads/lags (6.4): treat_design leads + controls ; compare TWFE and CS long diff (6.5)
Xl,cellsl=treat_design(leads=True)
b_lead=ols(np.hstack([Xl,Xc]),yv)
tau_lead={(g,s):b_lead[j] for j,(typ,g,s) in enumerate(cellsl) if typ=='tau'}
theta_lead={(g,s):b_lead[j] for j,(typ,g,s) in enumerate(cellsl) if typ=='theta'}
delta_lead={(g,s):b_lead[j:j+2] for j,(typ,g,s) in enumerate(cellsl) if typ=='delta'}
# mapping indices: delta entries are vectors length2 but enumerate gives first component index; handle via sequential counter instead
# redo extraction with counter
def extract(b,cells):
    out={}; j=0
    for (typ,g,s) in cells:
        if typ in ('tau','theta','trend'): out[(typ,g,s)]=b[j]; j+=1
        elif typ in ('delta','theta_delta','trend_delta'): out[(typ,g,s)]=b[j:j+2]; j+=2
    return out
ext_lead=extract(b_lead,cellsl)
# CS long diff for each (g,s != g-1): sample cohorts g and never(1e9), regress y_s-y_{g-1} on 1,dg, xdot_g, dg*xdot_g
cs={}
for g in [3,4,5,6]:
    sel=[i for i in range(N) if garr[i] in (g,10**9)]
    for s in list(range(1,g-1))+list(range(g,T+1)):
        dy=np.array([y[i,s-1]-y[i,g-2] for i in sel])
        Xl2=[]
        for i in sel:
            d=1.0 if garr[i]==g else 0.0; xd=x[i]-xbar_g[g]
            Xl2.append([1.0,d,xd[0],xd[1],d*xd[0],d*xd[1]])
        bb2=ols(np.array(Xl2),dy)
        key=('tau',g,s) if s>=g else ('theta',g,s)
        cs[key]=(bb2[1], bb2[2:4], bb2[4:6])
diffs=[]; maindiffs=[]; intdiffs=[]
for k,v in cs.items():
    typ=('delta' if k[0]=='tau' else 'theta_delta')
    diffs.append(abs(v[0]-ext_lead[k]))
    intdiffs.append(maxdiff(v[2], ext_lead[(typ,k[1],k[2])]))
    # text claim: coefficients on xdot_ig (main, bb2[2:4]) same as moderating effects on dg fs xdot in 6.4 ?
    maindiffs.append(maxdiff(v[1], ext_lead[(typ,k[1],k[2])]))
print("Leads: CS tau/theta vs (6.4) maxdiff", max(diffs))
print("Leads: CS interaction (dg*xdot) vs (6.4) moderating maxdiff", max(intdiffs))
print("Leads: CS main xdot vs (6.4) moderating maxdiff (text literal claim)", max(maindiffs))
# Hetero trends: add dg*t etc to POLS; imputation first step adds dg*t, dg*t*xdot to controls on wit=0
Xh,cellsh=treat_design(hetero=True)
b_h=ols(np.hstack([Xh,Xc]),yv)
ext_h=extract(b_h,cellsh)
# imputation hetero
trend_cols=[]
for i in range(N):
    for t in range(1,T+1):
        r=[]
        for g in [3,4,5,6]: r.append(dg(i,g)*t)
        for g in [3,4,5,6]: r+=list(dg(i,g)*t*(x[i]-xbar_g[g]))
        trend_cols.append(r)
Xc_h=np.hstack([Xc,np.array(trend_cols)])
bf_h=ols(Xc_h[mask],yv[mask]); resh=yv-Xc_h@bf_h
tau_imp_h={}; idx=0
for i in range(N):
    for t in range(1,T+1):
        if wt(i,t): tau_imp_h.setdefault((garr[i],t),[]).append(resh[idx])
        idx+=1
tau_imp_h={k:float(np.mean(v)) for k,v in tau_imp_h.items()}
print("Hetero trends POLS vs imp tau", maxdiff([tau_imp_h[k] for k in sorted(tau_imp_h)],[ext_h[('tau',k[0],k[1])] for k in sorted(tau_imp_h)]))
print("Hetero: POLS trend coefs vs first-step trend coefs", maxdiff(b_h[len(cellsh)-12:len(cellsh)] if False else [ext_h[('trend',g,0)] for g in [3,4,5,6]]+[v for g in [3,4,5,6] for v in ext_h[('trend_delta',g,0)]], bf_h[-12:]))
# Eq 8.3 simple T=3
rng2=np.random.default_rng(1); N2=80; d=rng2.integers(0,2,N2); y2=rng2.normal(size=(N2,3))
rows=[]
for i in range(N2):
    for t in range(1,4):
        rows.append([1,d[i],1 if t==2 else 0,1 if t==3 else 0,d[i]*t,d[i]*(1 if t==3 else 0)])
b83=ols(np.array(rows),y2.reshape(-1))
def ybar(dd,t): return y2[d==dd,t-1].mean()
formula=((ybar(1,3)-ybar(1,2))-(ybar(0,3)-ybar(0,2)))-((ybar(1,2)-ybar(1,1))-(ybar(0,2)-ybar(0,1)))
print("Eq8.3 coef", b83[-1], "formula", formula, "diff", abs(b83[-1]-formula))
# count example
print("Sec5.2 count: 1 intercept+5 dg+10 x+50 dg.x =", 1+5+10+50)
print("Exposure weight typo check: omega_{T-1,1} denom excludes NT; omega_{T-1,0} includes NT")
