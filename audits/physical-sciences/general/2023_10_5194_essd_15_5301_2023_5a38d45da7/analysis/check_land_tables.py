import math
print("Table7 BIM from printed components (EFOS+ELUC-GATM-SOCEAN-SLAND):")
t7={
 "1960s":(3,1.5,1.7,1.1,1.3,0.4),"1970s":(4.7,1.3,2.8,1.4,2.0,-0.2),
 "1980s":(5.5,1.4,3.4,1.9,1.9,-0.2),"1990s":(6.4,1.6,3.1,2.1,2.5,0.2),
 "2000s":(7.8,1.4,4.0,2.3,2.9,0.0),"2013-22":(9.6,1.3,5.2,2.8,3.3,-0.4),
 "2022":(9.9,1.2,4.6,2.8,3.8,-0.1),"2023":(10,1.1,5.1,2.9,2.9,0.3)}
for k,(e,l,a,o,s,b) in t7.items():
    print(k, round(e+l-(a+o+s),2), "table",b,"diff",round(e+l-(a+o+s)-b,2))
print("\nTable5 components sum vs BK net ELUC:")
comp={
 "1960s":(1.7,-0.8,0.4,0.2,0.2,1.5),"1970s":(1.6,-0.9,0.2,0.2,0.2,1.3),
 "1980s":(1.7,-0.9,0.2,0.2,0.2,1.4),"1990s":(1.9,-1.0,0.1,0.3,0.2,1.6),
 "2000s":(2.0,-1.1,0.1,0.3,0.2,1.4),"2013-22":(1.9,-1.3,0.1,0.3,0.2,1.3),
 "2022":(1.9,-1.3,0.1,0.2,0.2,1.2)}
for k,(d,r,o,p,w,n) in comp.items():
    print(k,"sum",round(d+r+o+p+w,2),"net",n,"diff",round(d+r+o+p+w-n,2))
print("\nTable5 GCB net (DGVM SLAND - BK ELUC) and DGVM net:")
sland={"1960s":1.3,"1970s":2.0,"1980s":1.9,"1990s":2.5,"2000s":2.9,"2013-22":3.3,"2022":3.8}
bk={"1960s":1.5,"1970s":1.3,"1980s":1.4,"1990s":1.6,"2000s":1.4,"2013-22":1.3,"2022":1.2}
dg={"1960s":1.5,"1970s":1.3,"1980s":1.6,"1990s":1.8,"2000s":1.8,"2013-22":1.7,"2022":1.7}
gcb={"1960s":-0.2,"1970s":0.8,"1980s":0.5,"1990s":0.9,"2000s":1.4,"2013-22":2.1,"2022":2.6}
dnet={"1960s":-0.2,"1970s":0.7,"1980s":0.3,"1990s":0.7,"2000s":1.1,"2013-22":1.7,"2022":2.1}
for k in sland:
    print(k,"GCB calc",round(sland[k]-bk[k],2),"table",gcb[k]," DGVM calc",round(sland[k]-dg[k],2),"table",dnet[k])
print("\nResidual SLAND EFOS+ELUC-GATM-SOCEAN from Table7 vs Table5 residual:")
res={"1960s":1.7,"1970s":1.8,"1980s":1.7,"1990s":2.7,"2000s":2.9,"2013-22":2.9,"2022":3.7}
keys=list(t7)[:-1]
for k in keys:
    e,l,a,o,s,b=t7[k]
    print(k,round(e+l-a-o,2),"table5",res[k])
print("\nQuadrature uncertainties:")
print("total emis 2013-22 sqrt(.5^2+.7^2)=",round(math.sqrt(.5**2+.7**2),3),"table0.8; 2022 same inputs table0.9")
print("GCB net land 2013 sqrt(.8^2+.7^2)=",round(math.sqrt(.8**2+.7**2),3),"table1.1")
print("net surface sqrt(.4^2+.8^2+.7^2)=",round(math.sqrt(.4**2+.8**2+.7**2),3),"text1.2 calc mean",2.8+3.3-1.3,"text4.9")
print("\nPercentages:")
print("2013 shares EFOS",9.6/10.9*100,"ELUC",1.3/10.9*100,"GATM",5.2/10.9*100,"OCN",2.8/10.9*100,"LND",3.3/10.9*100)
print("cum SLAND 225/695",225/695*100,"ELUC cum share 220/695",220/695*100)
print("land fraction by decade",[round(x,1) for x in [1.3/4.5*100,2/6*100,1.9/6.9*100,2.5/8*100,2.9/9.2*100,3.3/10.9*100]])
print("top3 0.7/1.3",0.7/1.3*100,"regrowth/deforest 1.3/1.9",1.3/1.9*100,"climate 0.68/3.3",0.68/3.3*100)
print("\nTable9 translated: 2003-12 1.4-1.9=",1.4-1.9," 2013-22 1.3-2.0=",1.3-2.0," printed -0.5/-0.8 (rounding intervals overlap)")
print("\nRegional land sums: DGVM",1.0+0.6+0.05,"vs global1.7; INV land",1.6+0.03+0.02,"vs1.6")
print("Regional ocean: GOBM",1.2-0.03+1.4,"vs2.6; fCO2",1.3+0.2+1.6,"vs3.1; INV printed",1.2-0.3+1.5,"vs3.0")
print("North total process 1.2+1.0=",1.2+1.0,"inv 1.2+1.6=",1.2+1.6)
print("South total process GOBM+DGVMland 1.4+0.05=",1.4+0.05,"inv 1.5+0.02=",1.5+0.02)
print("\nNGHGI forest sum -0.5+0.2-2.0=",-0.5+0.2-2.0)
print("SA DGVM net 0.6-0.4=",0.6-0.4,"printed0.1; NA 0.6-0.2=",0.6-0.2)
