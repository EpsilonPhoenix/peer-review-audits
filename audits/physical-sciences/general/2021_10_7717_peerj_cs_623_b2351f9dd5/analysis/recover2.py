import numpy as np
from scipy.optimize import brentq
table2_correct = {
2:(-16.1555357,0.3419595),3:(-0.1752271,0.5177952),4:(0.7189524,0.6118408),5:(0.7968514,0.6640983),6:(0.8439391,0.7162407),7:(0.8711581,0.7537107),8:(0.8777521,0.7772273),9:(0.9069923,0.7962306),10:(0.9196087,0.8101526),11:(0.9226216,0.8230926),12:(0.9379797,0.8362582),13:(0.9439415,0.8447007),14:(0.9475888,0.8518829),15:(0.9551004,0.8613108),16:(0.9600758,0.8679611),17:(0.9622725,0.8740207),18:(0.9607997,0.8784127),19:(0.9659541,0.8837482),20:(0.9635534,0.8870441),
}
def metrics(eps):
    N=len(eps); y=np.array([i+eps[i-1] for i in range(1,N+1)],float); p=np.arange(1,N+1,dtype=float)
    r2=1-((y-p)**2).sum()/((y-y.mean())**2).sum()
    cn=1-np.mean(np.abs(p-y)/((np.abs(p)+np.abs(y))/2))/2
    return r2,cn

branches=[
[-0.89512468,-1.34381995],
[-0.4803367,-2.27385122],
[8.33662791,4.15606962],
[4.68711411,6.3940293],
]
for bi,init in enumerate(branches):
    eps=list(init); print(f"\nBRANCH {bi} init {init} metrics {metrics(eps)}")
    ok=True
    for N in range(3,21):
        tr,tc=table2_correct[N]
        def find(idx):
            grid=np.linspace(-5,10,3001); vals=np.array([metrics(eps+[en])[idx]-(tr if idx==0 else tc) for en in grid]); sols=[]
            for k in range(len(grid)-1):
                if vals[k]*vals[k+1]<0:
                    sols.append(brentq(lambda en: metrics(eps+[en])[idx]-(tr if idx==0 else tc),grid[k],grid[k+1]))
            return sols
        sr=find(0); sc=find(1)
        pairs=[(x,y) for x in sr for y in sc if abs(x-y)<0.002]
        print(N, "R",[round(x,6) for x in sr],"C",[round(x,6) for x in sc],"pairs",pairs)
        if not pairs:
            ok=False; break
        eps.append(pairs[0][0])
    if ok:
        print("FULL eps",eps)
        xs=np.arange(1,21,dtype=float); ys=xs+np.array(eps)
        coeff=np.polyfit(xs[:10],ys[:10],9); pred=np.polyval(coeff,xs)
        print("wrong pred deg9",np.round(pred,3))
        for N in range(11,21):
            y=ys[:N]; p=pred[:N]
            r2=1-((y-p)**2).sum()/((y-y.mean())**2).sum()
            cn=1-np.mean(np.abs(p-y)/((np.abs(p)+np.abs(y))/2))/2
            print(" wrong N",N,r2,cn)
