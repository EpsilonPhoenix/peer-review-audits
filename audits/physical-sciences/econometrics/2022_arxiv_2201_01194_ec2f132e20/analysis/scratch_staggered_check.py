import numpy as np

def ols(X,y):
    coef, *_ = np.linalg.lstsq(X,y,rcond=None)
    return coef

# Dynamic homogeneous check
# T=6 periods 1..6, cohorts G=3,4,5, inf(never), many units each identical alpha=0 phi=0
# tau_s for s=t-G >=0 : s0=2, s1=5, s2=9, s3=14, s4=20
taus={0:2.0,1:5.0,2:9.0,3:14.0,4:20.0}
rows=[]; ys=[]; meta=[]
T=6
cohorts=[3,4,5,10**9]
for gi,g in enumerate(cohorts):
    for t in range(1,T+1):
        y=0.0
        if g!=10**9 and t>=g:
            y=taus[t-g]
        # R = t-G+1 ; for never, define R=inf -> no dummies
        R = (t-g+1) if g!=10**9 else 999
        rows.append((gi,t,R,g))
        ys.append(y); meta.append((g,t,R,y))
ys=np.array(ys)
# design: unit FE (4), time FE (6, drop? use lstsq with full dummies and no intercept, rank issues handled by lstsq min norm) better: demean? Use dummies unit+time drop one time, plus R dummies for R in sorted unique !=0 and !=999
Rvals=sorted(set(r for _,_,r,_ in rows if r!=0 and r!=999))
print("Rvals included",Rvals)
X=[]
for gi,t,R,g in rows:
    row=[]
    ui=[0]*len(cohorts); ui[gi]=1; row+=ui
    tf=[0]*(T-1)
    if t>1: tf[t-2]=1
    row+=tf
    rd=[1 if R==rv else 0 for rv in Rvals]
    row+=rd
    X.append(row)
X=np.array(X,float)
coef=ols(X,ys)
print("dynamic coef beta_R for R=",Rvals)
print(coef[-len(Rvals):])
print("taus by s=t-g:",taus)
print("Implied mapping: beta_1 should be tau_0=2, beta_2=tau_1=5, etc. Paper statement beta_s=tau_s would predict beta_1=5, beta_2=9")

# Static sign reversal search: T=3, cohorts never, g2, g3 equal.
# effects: g2: at t2 =1, t3 = a ; g3: at t3=1 . Y0=0.
for a in [1,2,3,5,10,20]:
    Y=[]; D=[]; uid=[]; tt=[]
    for gi,g in enumerate([2,3,10**9]):
        for t in range(1,4):
            y=0.0; d=0
            if g==2 and t==2: y=1; d=1
            if g==2 and t==3: y=a; d=1
            if g==3 and t==3: y=1; d=1
            Y.append(y); D.append(d); uid.append(gi); tt.append(t)
    Y=np.array(Y); D=np.array(D,float)
    X=[]
    for gi,t,d in zip(uid,tt,D):
        row=[1 if gi==k else 0 for k in range(3)]+[1 if t==2 else 0,1 if t==3 else 0,d]
        X.append(row)
    c=ols(np.array(X,float),Y)
    print(f"static a={a} beta_post={c[-1]:.4f}")

# beta with a large? homogeneous growing for all cohorts by event time: tau0=1 tau1=10
for tau1 in [2,5,10,20,50]:
    Y=[]; D=[]; uid=[]; tt=[]
    for gi,g in enumerate([2,3,10**9]):
        for t in range(1,4):
            y=0; d=0
            if g<=3 and t>=g:
                d=1; y=1 if t-g==0 else tau1
            Y.append(y); D.append(d); uid.append(gi); tt.append(t)
    X=[]
    for gi,t,d in zip(uid,tt,D):
        X.append([1 if gi==k else 0 for k in range(3)]+[1 if t==2 else 0,1 if t==3 else 0,d])
    c=ols(np.array(X,float),np.array(Y,float))
    print(f"static homog tau1={tau1} beta={c[-1]:.4f}")

# Dhat formula check random balanced
rng=np.random.default_rng(0)
N=7; T=5
G=rng.integers(2,8,size=N) # 8=never-ish >5
D=np.array([[1 if t+1>=g else 0 for t in range(T)] for g in G],float)
Dvec=D.reshape(-1)
# projection on unit and time FE
X=[]
for i in range(N):
    for t in range(T):
        row=[1 if i==k else 0 for k in range(N)]+[1 if t==k else 0 for k in range(1,T)]
        X.append(row)
X=np.array(X,float)
beta,_ ,_,_=np.linalg.lstsq(X,Dvec,rcond=None)
Dhat=X@beta
formula=(D.mean(axis=1,keepdims=True)+D.mean(axis=0,keepdims=True)-D.mean()).reshape(-1)
print("Dhat max abs diff formula",np.max(np.abs(Dhat-formula)),"Dhat range",Dhat.min(),Dhat.max())

# CS vs BJS simple arithmetic: means
# cohorts treated3 vs never, periods1-3
Ybar={(3,1):10,(3,2):12,(3,3):20,('inf',1):0,('inf',2):1,('inf',3):3}
CS=(Ybar[(3,3)]-Ybar[('inf',3)])-(Ybar[(3,2)]-Ybar[('inf',2)])
pre3=(Ybar[(3,1)]+Ybar[(3,2)])/2; preinf=(Ybar[('inf',1)]+Ybar[('inf',2)])/2
BJS=(Ybar[(3,3)]-Ybar[('inf',3)])-(pre3-preinf)
print("CS ATT33",CS,"BJS",BJS)
