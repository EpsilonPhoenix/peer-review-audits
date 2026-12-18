import numpy as np, itertools, random

def ols(X,y):
    coef, *_ = np.linalg.lstsq(X,y,rcond=None)
    return coef

def dummies(n, idx):
    # idx array values categories
    cats=sorted(set(idx.tolist()))
    M=np.zeros((n,len(cats)))
    for j,c in enumerate(cats):
        M[idx==c,j]=1
    return M

# ---- Prop1 test ----
def prop1(I,F,T,delta):
    G=len(I)
    # Y[g,t] t=0..T-1 (period1 index0), F is 1-indexed first treated period
    Y=np.zeros((G,T))
    ag=np.array([10*g for g in range(G)],dtype=float)
    gam=np.array([t for t in range(T)],dtype=float)
    for g in range(G):
        for t in range(T):
            y=ag[g]+gam[t]
            if t>=F-1:
                l=t-(F-1)+1
                y+=delta[g,l-1]  # delta[g,l-1] for l=1..
            Y[g,t]=y
    rows=[]; yy=[]
    regs=[]
    lvals=[l for l in range(-F+2, T-F+2) if l!=0]  # -F+2 .. T-F+1 inclusive: in 1-indexed l, t=F-1+l (1idx) => idx...
    # regressors for l in range: Ig*1{t(1idx)=F-1+l}
    for g in range(G):
        for t in range(T):
            t1=t+1
            row=[]
            row_reg=[]
            for l in lvals:
                v=I[g] if t1==F-1+l else 0.0
                row_reg.append(v)
            rows.append((g,t,row_reg)); yy.append(Y[g,t])
    # design: group FE (G), period FE (T-1 drop first to avoid collinearity? lstsq min norm handles; coefficients on regs identified)
    X=[]
    for (g,t,rr),y in zip(rows,yy):
        x=np.zeros(G+T+len(lvals))
        x[g]=1; x[G+t]=1; x[G+T:]=rr
        X.append(x)
    X=np.array(X); coef=ols(X,np.array(yy))
    beta=dict(zip(lvals, coef[G+T:]))
    Ibar=I.mean()
    w={}
    den=sum(I[g]*(I[g]-Ibar) for g in range(G) if I[g]!=0)
    for g in range(G):
        if I[g]!=0: w[g]=I[g]*(I[g]-Ibar)/den
    pred={}
    for l in range(1,T-F+2):
        pred[l]=sum(w[g]*(delta[g,l-1]/I[g]) for g in w)
    return beta,pred,w

rng=np.random.default_rng(0)
for trial in range(5):
    G=6; T=8; F=4
    I=rng.choice([0,1,2,3,5],size=G).astype(float)
    if len(set(I))<2: continue
    delta=rng.normal(size=(G,T-F+1))
    beta,pred,w=prop1(I,F,T,delta)
    print("P1 trial",trial,"I",I,"w",w)
    for l in range(1,T-F+2):
        print(f" l={l} beta={beta[l]:.6f} pred={pred[l]:.6f} diff={beta[l]-pred[l]:.2e}")
    for l in [-2,-1]:
        print(f" placebo l={l} beta={beta[l]:.2e}")
    print()

# Counterexample to interpretation sentence: F=4, l=1 in {1,..,F-2}
I=np.array([0.,1.,3.]); F=4; T=7
delta=np.zeros((3,T-F+1))
for g in range(3): delta[g,:]=I[g]*1.0  # delta/I=1 for treated
beta,pred,w=prop1(I,F,T,delta)
print("P1 counterexample interpretation: beta1=",beta[1],"pred",pred[1],"beta2",beta[2])

# ---- Prop2 brute ----
def prop2_weights(D,Fg,l):
    # D GxT (t 1..T indices 0..)
    G,T=D.shape
    # subsample t=1..T-l+1 (idx0..T-l)
    Tm=T-l+1
    # residual eps^l_{g,t} for t in subsample: regress D on group+time FE
    rows=[]; yy=[]
    for g in range(G):
        for tt in range(Tm):
            x=np.zeros(G+Tm); x[g]=1; x[G+tt]=1; rows.append(x); yy.append(D[g,tt])
    X=np.array(rows); y=np.array(yy)
    coef=ols(X,y); eps=(y-X@coef).reshape(G,Tm)
    # Dbar_{g,k}: for Fg<=T, k=1..T-Fg+1 average D from Fg to Fg-1+k (1idx)
    Dbar={}
    Fmin=min([f for f in Fg if f<=T], default=None)
    for g in range(G):
        if Fg[g]<=T:
            for k in range(1,T-Fg[g]+2):
                Dbar[(g,k)]=np.mean(D[g,Fg[g]-1:Fg[g]-1+k])
    # denominator per formula: sum_{g',k'>=l, Fg'<=T-k'+1} D_{g',Fg'-l+k'} eps_{g',Fg'-l+k'}
    # eps index t=Fg'-l+k' (1idx) must <=Tm ; D at that t
    den=0.0
    for g in range(G):
        if Fg[g]<=T:
            for kp in range(l, T-Fg[g]+2):  # k' up to T-Fg'+1
                t1=Fg[g]-l+kp  #1idx
                if 1<=t1<=Tm:
                    den+=D[g,t1-1]*eps[g,t1-1]
    w={}
    for g in range(G):
        if Fg[g]>T: continue
        for k in range(1,T-Fg[g]+2):
            if not (l-k+1 <= Fg[g] <= T-k+1): continue
            t1=Fg[g]-l+k
            if not (1<=t1<=Tm): continue
            if den==0: w[(g,k)]=np.nan
            else: w[(g,k)]=Dbar[(g,k)]*eps[g,t1-1]/den
    return eps,Dbar,den,w

def prop2_beta(D,Fg,l,delta_over_Dbar):
    # construct Y expected: alpha+gamma_t + delta_{g,k} where k=t-Fg+1, delta = (delta/Dbar)*Dbar
    G,T=D.shape
    Y=np.zeros((G,T))
    _,Dbar,_,_=prop2_weights(D,Fg,l)
    for g in range(G):
        for t in range(T):
            y=10*g+0.3*t
            if Fg[g]<=T and t>=Fg[g]-1:
                k=t-Fg[g]+2
                y+=delta_over_Dbar.get((g,k),0.0)*Dbar.get((g,k),0.0)
            Y[g,t]=y
    Tm=T-l+1
    rows=[]; yy=[]
    for g in range(G):
        for tt in range(Tm):  # t (regressor period) 1idx tt+1, outcome period tt+l (1idx? t-1+l => idx tt-1+l)
            outcome_t_idx=tt+(l-1)  # t-1+l in 1idx => 0idx = (tt+1)-1+l-1 = tt+l-1
            x=np.zeros(G+Tm+1); x[g]=1; x[G+outcome_t_idx - (l-1)]=1  # period FE categories for outcome periods l..T : index tt
            # Wait G+tt is fine (category by tt)
            x[-1]=D[g,tt]
            rows.append(x); yy.append(Y[g,outcome_t_idx])
    coef=ols(np.array(rows),np.array(yy))
    return coef[-1]

# test basis equality random Design1
rng=np.random.default_rng(1)
bad=0; tested=0
for trial in range(200):
    G=rng.integers(3,7); T=int(rng.integers(4,9))
    Fg=rng.integers(2,T+2,size=G)  # T+1 = never (Fg=T+1 convention >T)
    D=np.zeros((G,T))
    for g in range(G):
        if Fg[g]<=T: D[g,Fg[g]-1:]=1
    Fmin=min(Fg)
    for l in range(1,T):
        eps,Dbar,den,w=prop2_weights(D,Fg,l)
        if den==0 or not np.isfinite(list(w.values())+ [0]).all() if w else True:
            pass
        if abs(den)<1e-9: continue
        # basis test for a few cells
        for (g,k) in list(w.keys())[:2]:
            dodb={(g,k):1.0}
            b=prop2_beta(D,Fg,l,dodb)
            tested+=1
            if abs(b-w[(g,k)])>1e-6:
                print("MISMATCH P2 basis",trial,G,T,Fg,l,g,k,b,w[(g,k)],"den",den)
                bad+=1
print("P2 basis tested",tested,"bad",bad)

# Search counterexamples to point2 claims in Design1
print("\nSearch P2 point2 counterexamples (well-defined den!=0)")
counter_min=[]; counter_sum=[]
for trial in range(3000):
    rng=np.random.default_rng(trial+12345)
    G=int(rng.integers(2,8)); T=int(rng.integers(3,10))
    Fg=rng.integers(2,T+2,size=G)
    if len(set(Fg))<2: continue
    D=np.zeros((G,T))
    for g in range(G):
        if Fg[g]<=T: D[g,Fg[g]-1:]=1
    Fmin=int(min(Fg))
    if Fmin>T: continue
    for l in range(2,T):
        eps,Dbar,den,w=prop2_weights(D,Fg,l)
        if abs(den)<1e-9: continue
        if not w: continue
        mn=min(w.values()); s=sum(w.values())
        if mn>=-1e-9:
            counter_min.append((trial,G,T,tuple(Fg),l,mn,s,den))
        if l<=Fmin and l<=T-Fmin+1:  # well-defined range intersect
            if s>=1-1e-9:
                counter_sum.append((trial,G,T,tuple(Fg),l,mn,s))
print("counter min>=0 count",len(counter_min), counter_min[:10])
print("counter sum>=1 count",len(counter_sum), counter_sum[:10])

# Design3 l=1 sum
print("\nDesign3 l=1 sum check")
bad3=0
for trial in range(200):
    rng=np.random.default_rng(999+trial)
    G=int(rng.integers(3,7)); T=int(rng.integers(4,9))
    Fg=rng.integers(2,T+2,size=G)
    Ig=rng.choice([0.,1.,2.,3.],size=G)
    D=np.zeros((G,T))
    for g in range(G):
        if Fg[g]<=T: D[g,Fg[g]-1:]=Ig[g]
    if np.all(D==0): continue
    eps,Dbar,den,w=prop2_weights(D,Fg,1)
    if abs(den)<1e-9: continue
    s=sum(w.values())
    if abs(s-1)>1e-6:
        print("bad3",trial,G,T,Fg,Ig,s,den); bad3+=1
print("bad3",bad3)

# ---- Prop3 ----
def prop3_test(binary=True, nonlinear2=False, seed=0):
    rng=np.random.default_rng(seed)
    G=8; T=10; K=2
    if binary:
        D=rng.integers(0,2,size=(G,T)).astype(float)
    else:
        D=rng.integers(0,3,size=(G,T)).astype(float)  # 0,1,2
    # gamma^l_{g,t} for t>=K (0idx t>=2)
    gamma=rng.normal(size=(G,T,K+1))
    Y=np.zeros((G,T))
    phi=lambda d: d*d if nonlinear2 else d  # phi(0)=0,1=1,2=4 vs 2
    # if nonlinear2, binary linearity holds (phi(d)=d for d in {0,1}) but fails at 2
    ag=rng.normal(size=G); gt=rng.normal(size=T)
    for g in range(G):
        for t in range(T):
            y=ag[g]+gt[t]
            if t>=K:
                for l in range(K+1):
                    y+=gamma[g,t,l]*phi(D[g,t-l])
            Y[g,t]=y
    # Regression3 sample t>=K (0idx), regressors D_{t-l}, group+period FE
    rows=[]; yy=[]; cells=[]
    periods=list(range(K,T))
    for g in range(G):
        for t in periods:
            x=np.zeros(G+len(periods)+(K+1))
            x[g]=1; x[G+periods.index(t)]=1
            for l in range(K+1): x[G+len(periods)+l]=D[g,t-l]
            rows.append(x); yy.append(Y[g,t]); cells.append((g,t))
    X=np.array(rows); coef=ols(X,np.array(yy)); beta_dl=coef[G+len(periods):]
    # weights per formula
    out=[]
    for l in range(K+1):
        # eta: residual of D_{t-l} on FE + other lags, sample t>=K
        ylag=np.array([D[g,t-l] for (g,t) in cells])
        cols=[]
        # build X_without_l
        Xw=[]
        for (g,t) in cells:
            x=np.zeros(G+len(periods)+K); x[g]=1; x[G+periods.index(t)]=1
            j=0
            for lp in range(K+1):
                if lp==l: continue
                x[G+len(periods)+j]=D[g,t-lp]; j+=1
            Xw.append(x)
        Xw=np.array(Xw); cw=ols(Xw,ylag); eta=ylag-Xw@cw
        den=np.sum(ylag*eta)  # sum D_{t-l} eta
        weights={}
        for lp in range(K+1):
            s=0.0; val=0.0; wsum=0.0
            for idx,(g,t) in enumerate(cells):
                if D[g,t-lp]==0: continue
                wgt=D[g,t-lp]*eta[idx]/den
                wsum+=wgt; val+=wgt*gamma[g,t,lp]
            weights[lp]=(val,wsum)
        pred=sum(v[0] for v in weights.values())
        out.append((l,beta_dl[l],pred,weights))
    return out

for binary,nonlin,label in [(True,False,"binary linear"),(False,False,"nonbinary linear at all doses"),(False,True,"nonbinary, phi=d^2 (binary-linear only)")]:
    print("\nProp3",label)
    for seed in range(3):
        o=prop3_test(binary=binary,nonlinear2=nonlin,seed=seed)
        for l,b,pred,w in o:
            print(f" seed{seed} l={l} beta={b:.6f} pred={pred:.6f} diff={b-pred:.2e} wsums={[round(w[lp][1],6) for lp in w]}")
