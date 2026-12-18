import numpy as np, itertools

def beta_static(D,Y):
    G,T=D.shape
    rows=[]; yy=[]
    for g in range(G):
        for t in range(T):
            x=np.zeros(G+T+1); x[g]=1; x[G+t]=1; x[-1]=D[g,t]
            rows.append(x); yy.append(Y[g,t])
    coef,*_=np.linalg.lstsq(np.array(rows),np.array(yy),rcond=None)
    return coef[-1]

# try hand designs
designs=[]
# G=6, T=6, baseline 0 groups switch up at diff times, baseline1 groups switch down at diff times / stay
D=np.array([
 [0,0,1,1,1,1],
 [0,0,0,0,1,1],
 [0,0,0,0,0,0],
 [1,1,1,0,0,0],
 [1,1,1,1,0,0],
 [1,1,1,1,1,1],
],dtype=float)
for psi1_slope in [1,2,3]:
 for gamma in [2.0]:
  Y=np.zeros_like(D)
  for g in range(6):
    d1=int(D[g,0])
    for t in range(6):
        Y[g,t]= (10*g) + (psi1_slope*(t+1) if d1==1 else 0) + gamma*D[g,t]
  print("slope",psi1_slope,"gamma",gamma,"beta",beta_static(D,Y))
  print(Y)

# random search monotone paths
rng=np.random.default_rng(0)
best=None
for trial in range(5000):
    G=6; T=int(rng.integers(4,8))
    D=np.zeros((G,T))
    baselines=[0,0,0,1,1,1]
    for g in range(G):
        b=baselines[g]
        # switch time 2..T (1idx) or never T+1, direction up if b=0 to 1 or2, down if b=1 to 0
        F=int(rng.integers(2,T+2))
        if b==0:
            val=float(rng.choice([1,2]))
            if F<=T: D[g,F-1:]=val
        else:
            D[g,:]=1
            if F<=T: D[g,F-1:]=0
    if len(set(D[:,0]))<2: continue
    gamma=2.0; slope=2.0
    Y=np.zeros_like(D)
    for g in range(G):
        for t in range(T):
            Y[g,t]=10*g + (slope*(t+1) if D[g,0]==1 else 0)+gamma*D[g,t]
    b=beta_static(D,Y)
    if best is None or abs(b-gamma)>best[0]:
        best=(abs(b-gamma),b,trial,T,D.copy(),Y.copy())
print("best diff",best[0],"beta",best[1],"trial",best[2],"T",best[3])
print("D=\n",best[4])
print("Y=\n",best[5])
