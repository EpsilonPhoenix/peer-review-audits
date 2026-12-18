import numpy as np

def twfe_coef(D,Y,reg_l):
    # reg_l not used generic? We'll do specific below
    pass

def coef_on_D(D,Y):
    G,T=D.shape
    rows=[]; yy=[]
    for g in range(G):
        for t in range(T):
            x=np.zeros(G+(T-1)+1)
            x[g]=1
            if t>0: x[G+t-1]=1
            x[-1]=D[g,t]
            rows.append(x); yy.append(Y[g,t])
    c,*_=np.linalg.lstsq(np.array(rows),np.array(yy),rcond=None)
    return c[-1]

# Ticket B candidate K=0 Design4 nonbinary phi=d^2, gamma=1
D=np.array([[0,1,1,1,1],[0,0,2,2,2],[0,0,0,1,2],[0,0,0,0,0]],dtype=float)
G,T=D.shape
Y=np.zeros_like(D)
for g in range(G):
    for t in range(T):
        Y[g,t]=10*g + (t+1) + D[g,t]**2
print("B D\n",D,"\nY\n",Y,"\nbeta",coef_on_D(D,Y),"pred gamma=1")

# try variants
for Dd in [
 [[0,2,2,2],[0,0,1,1],[0,0,0,2],[0,0,0,0]],
 [[0,1,2,2],[0,0,2,1],[0,0,0,1],[0,0,0,0]],
 [[0,2,1,1],[0,0,2,2],[0,1,0,2],[0,0,0,0]],
]:
    D=np.array(Dd,dtype=float); G,T=D.shape
    Y=np.array([[10*g+(t+1)+D[g,t]**2 for t in range(T)] for g in range(G)],dtype=float)
    print(Dd, coef_on_D(D,Y))

# Ticket A dropped dummy check
D=np.array([[0,0,1,1,1,1],[0,0,0,0,1,1],[0,0,0,0,0,0],[1,1,1,0,0,0],[1,1,1,1,0,0],[1,1,1,1,1,1]],dtype=float)
Y=np.array([[0,0,2,2,2,2],[10,10,10,10,12,12],[20,20,20,20,20,20],[33,34,35,34,35,36],[43,44,45,46,45,46],[53,54,55,56,57,58]],dtype=float)
print("A beta dropped",coef_on_D(D,Y))

# Ticket C
I=np.array([0.,1.,3.]); F=4; T=7; G=3
lvals=[l for l in range(-F+2,T-F+2) if l!=0]
Y=np.zeros((G,T))
for g in range(G):
    for t in range(T):
        y=10*g+t
        if t>=F-1:
            y+= I[g]*1.0  # delta_{g,l}=Ig, delta/Ig=1 for treated, 0 for Ig=0 group actually zero anyway
        Y[g,t]=y
rows=[]; yy=[]
for g in range(G):
    for t in range(T):
        x=np.zeros(G+(T-1)+len(lvals)); x[g]=1
        if t>0: x[G+t-1]=1
        for j,l in enumerate(lvals):
            if t+1==F-1+l: x[G+T-1+j]=I[g]
        rows.append(x); yy.append(Y[g,t])
c,*_=np.linalg.lstsq(np.array(rows),np.array(yy),rcond=None)
print("C lvals",lvals,"beta",c[G+T-1:])
