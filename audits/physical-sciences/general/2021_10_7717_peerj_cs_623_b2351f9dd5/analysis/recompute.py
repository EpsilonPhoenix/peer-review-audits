import numpy as np

def r2(y,p):
    y=np.array(y,float); p=np.array(p,float)
    return 1-((y-p)**2).sum()/((y-y.mean())**2).sum()
def smape(y,p): # 0-2 scale, paper Eq8 without 100%
    y=np.array(y,float); p=np.array(p,float)
    return np.mean(np.abs(p-y)/((np.abs(p)+np.abs(y))/2))
def cn(y,p): return 1-smape(y,p)/2

print("UC1")
y=list(range(1,101))
for j in [5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]:
    p=y.copy()
    for k in range(j):
        idx=5*k+1  # i=5k+1 => 1-indexed position; python index = i-1=5k
        p[5*k]=0
    print(j, round(r2(y,p),4), round(cn(y,p),4))

print("UC2")
for name, idxs in [("start",range(0,10)),("middle",range(50,60)),("end",range(90,100))]:
    p=y.copy()
    for ix in idxs: p[ix]=0
    print(name, r2(y,p), cn(y,p))

print("UC4")
y4=[1,1,1,1,1,2,3]; p4=[1]*7
print(r2(y4,p4), smape(y4,p4), cn(y4,p4))

print("UC5 example")
y5=[1,2,3,4,5]; p5=[1,2,3,5,2]
print(r2(y5,p5), smape(y5,p5), cn(y5,p5))

print("R2=0 example in Methods")
Yi=[90.317571,40.336481,5.619065,44.529437,71.192687,32.036909,6.977097,66.425010,95.971166,5.756337]
Xi=[45.02545,43.75556,41.18064,42.09511,44.85773,44.09390,41.58419,43.25487,44.27568,49.75250]
Yi=np.array(Yi); Xi=np.array(Xi)
print("meanY",Yi.mean())
MSE=np.mean((Xi-Yi)**2)
MST=np.mean((Yi-Yi.mean())**2)
print("MSE",MSE,"MST(mean)",MST,"MST sum",MST*10,"R2",r2(Yi,Xi))

print("SMAPE extreme term n(a,b)=|a-b|/(|a|+|b|)")
def n(a,b):
    return abs(a-b)/(abs(a)+abs(b)) if (abs(a)+abs(b))!=0 else float('nan')
print("n(0,5)=",n(0,5))
print("n(0,0)=",n(0,0))
print("n(0,-3)=",n(0,-3))
print("n(2,2)=",n(2,2))
print("n(5,-5)=",n(5,-5))
print("n(10,1)=",n(10,1))
# zero-zero in SMAPE 0-2 scale term
try:
    print("SMAPE term 0,0:", abs(0-0)/((abs(0)+abs(0))/2))
except ZeroDivisionError as e:
    print("SMAPE term 0,0 ZeroDivision",e)

print("UC3 cnSMAPE wrong pattern 10/N")
for N in range(11,21):
    print(N, 10/N)

print("Check Table2 correct model at N=2 R2 implications? unknown noise")
# MST definition check lines: if MST sum vs mean
print("MSE/MSTmean ratio example", MSE/MST)
