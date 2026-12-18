import numpy as np, math
rng=np.random.default_rng(1)
n=2000000
X=rng.standard_normal((n,4))
T=np.column_stack([np.exp(0.5*X[:,0]),10+X[:,1]/(1+np.exp(X[:,0])),(0.6+X[:,0]*X[:,2]/25)**3,(20+X[:,1]+X[:,3])**2])
MUth=np.array([math.exp(0.125),10,0.21888,402.]); SDth=np.array([math.sqrt(math.exp(.5)-math.exp(.25)),0.5416447506051295,0.04453406785821403,56.639209034185])
Z=(T-MUth)/SDth
def freg(W): return 210+27.4*W[:,0]+13.7*(W[:,1]+W[:,2]+W[:,3])
def fps(W): return 0.75*(-W[:,0]+0.5*W[:,1]-0.25*W[:,2]-0.1*W[:,3])
def ols_coef(Xm,y,idx):
    b,*_=np.linalg.lstsq(Xm,y,rcond=None)
    return b[idx]

paper={1:-20.952,2:-19.286,3:-13.170,4:-16.385}
for dgp in [1,2,3,4]:
    Wreg=Z if dgp in (1,2) else X
    Wps=Z if dgp in (1,3) else X
    p=1/(1+np.exp(-fps(Wps)))
    D=(rng.random(n)<p).astype(float)
    f=freg(Wreg)
    Y0m=f+D*f  # + E v? v mean D*f, so f+vmean = f+Df ; careful: Y0=f+v+eps, Ev=Df
    Y1m=2*f+D*f
    dY=Y1m-Y0m  # = f
    print(f"\nDGP{dgp} paper TWFE bias {paper[dgp]}")
    # raw
    print(f" rawDD delta means {dY[D==1].mean()-dY[D==0].mean():.3f}")
    # Delta regressions
    specs_delta=[
        ("Delta~1+D", np.column_stack([np.ones(n),D]),1),
        ("Delta~1+D+Z", np.column_stack([np.ones(n),D,Z]),1),
        ("Delta~1+D+Xraw", np.column_stack([np.ones(n),D,X]),1),
        ("Delta~1+D+Z+D*Z", np.column_stack([np.ones(n),D,Z,D[:,None]*Z]),1),
        ("Delta~1+D+X+D*X", np.column_stack([np.ones(n),D,X,D[:,None]*X]),1),
        ("Delta~D+Z(no const)", np.column_stack([D,Z]),0),
    ]
    for name,Xm,idx in specs_delta:
        y=dY
        print(f" {name}: {ols_coef(Xm,y,idx):.3f}")
    # stacked levels specs: build population means stacked (2n rows may be heavy 4M x ~10 ok)
    Ys=np.concatenate([Y0m,Y1m]); Post=np.concatenate([np.zeros(n),np.ones(n)]); Ds=np.concatenate([D,D]); Zs=np.vstack([Z,Z]); Xs=np.vstack([X,X])
    ones=np.ones(2*n)
    specs_levels=[
        ("pool 1+Post+D+DPost+Z", np.column_stack([ones,Post,Ds,Ds*Post,Zs]),3),
        ("pool 1+Post+D+DPost (no cov)", np.column_stack([ones,Post,Ds,Ds*Post]),3),
        ("pool 1+Post+DPost+Z (omit D)", np.column_stack([ones,Post,Ds*Post,Zs]),2),
        ("pool 1+D+DPost+Z (omit Post)", np.column_stack([ones,Ds,Ds*Post,Zs]),2),
        ("pool 1+Post+DPost (omit D,cov)", np.column_stack([ones,Post,Ds*Post]),2),
        ("pool 1+DPost+Z", np.column_stack([ones,Ds*Post,Zs]),1),
        ("pool 1+Post+D+DPost+Z+ZPost", np.column_stack([ones,Post,Ds,Ds*Post,Zs,Zs*Post[:,None]]),3),
        ("pool 1+Post+D+DPost+Xraw", np.column_stack([ones,Post,Ds,Ds*Post,Xs]),3),
        ("pool no const Post+D+DPost+Z", np.column_stack([Post,Ds,Ds*Post,Zs]),2),
    ]
    for name,Xm,idx in specs_levels:
        print(f" {name}: {ols_coef(Xm,Ys,idx):.3f}")
