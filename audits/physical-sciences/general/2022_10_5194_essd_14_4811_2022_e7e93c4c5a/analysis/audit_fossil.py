import math, itertools

def interval(x, dp):
    h=0.5*10**(-dp)
    return (x-h, x+h)

def dual(gtc, co2, dp_c=1, dp_co2=1):
    a=interval(gtc, dp_c); b=(interval(co2,dp_co2)[0]/3.664, interval(co2,dp_co2)[1]/3.664)
    return (max(a[0],b[0]), min(a[1],b[1]))

print("=== Table6 totals BIM uncertainty ===")
periods=["1960s","1970s","1980s","1990s","2000s","2012-21","2021","2022"]
efos=[3.0,4.7,5.5,6.3,7.7,9.6,9.9,10.0]; efos_u=[0.2,0.2,0.3,0.3,0.4,0.5,0.5,0.5]
eluc=[1.5,1.2,1.3,1.5,1.4,1.2,1.1,1.1]; eluc_u=[0.7]*8
tot=[4.5,5.9,6.8,7.8,9.1,10.8,10.9,11.1]; tot_u=[0.7,0.7,0.8,0.8,0.8,0.8,0.9,0.9]
gatm=[1.7,2.8,3.4,3.1,4.0,5.2,5.2,5.3]; so=[1.1,1.4,1.8,2.1,2.3,2.9,2.9,2.9]; sl=[1.2,2.2,1.9,2.5,2.7,3.1,3.5,3.4]
bim=[0.4,-0.4,-0.3,0.1,0.1,-0.3,-0.6,-0.5]
for i,p in enumerate(periods):
    quad=math.sqrt(efos_u[i]**2+eluc_u[i]**2)
    print(p, f"E+L={efos[i]+eluc[i]:.1f} tot={tot[i]} diff={efos[i]+eluc[i]-tot[i]:+.1f}",
          f"BIMcalc(total)={tot[i]-(gatm[i]+so[i]+sl[i]):+.1f} BIMtab={bim[i]}",
          f"quadU={quad:.3f} rounds{round(quad,1)} tabU={tot_u[i]}")

print("\n=== Conversions 3.664 ===")
vals=[("2021 total abstract",10.9,0.8,40.0,2.9),("2021 total table/results",10.9,0.9,40.0,3.3),
("2021 total exec",11.0,None,40.2,None),("2022 total exec",11.1,None,40.5,None),
("105GtC",105,None,380,None),("200GtC",200,None,730,None),("335GtC",335,None,1230,None),
("shrink32",32,None,121,None),("fossil2021",9.9,0.5,36.3,1.8),("fossil2022",10.0,None,36.6,None),
("China2022",3.1,None,11.4,None),("EU2022",0.8,None,2.8,None),("USA2022",1.4,None,5.1,None),
("India2022",0.8,None,2.9,None),("ROW2022",4.2,None,15.4,None),
("LUC12-21",1.2,0.7,4.5,2.6),("LUC2022proj",1.1,0.7,3.9,2.6)]
for n,c,u,co,uu in vals:
    print(n, f"{c}*3.664={c*3.664:.2f} vs {co}", (f"U {u}*3.664={u*3.664:.2f} vs {uu}" if u else ""))

print("\n=== Dual-unit (1dp both) intervals ===")
for n,c,co in [("abstract total21",10.9,40.0),("exec total21",11.0,40.2),("exec total22",11.1,40.5),
("global fossil22",10.0,36.6),("China22",3.1,11.4),("EU22",0.8,2.8),("USA22",1.4,5.1),("India22",0.8,2.9),("ROW22",4.2,15.4)]:
    print(n, [round(x,4) for x in dual(c,co)])
regs=[dual(c,co) for c,co in [(3.1,11.4),(0.8,2.8),(1.4,5.1),(0.8,2.9),(4.2,15.4)]]
print("regional sum dual range", sum(r[0] for r in regs), sum(r[1] for r in regs))
print("quoted regional sum GtC",3.1+0.8+1.4+0.8+4.2,"GtCO2",11.4+2.8+5.1+2.9+15.4)
glob=dual(10.0,36.6); print("global dual",glob,"gap min reg - max glob",sum(r[0] for r in regs)-glob[1])
# implied 2021 from regional 2022 dual / growth (growth 1dp intervals)
growth=[-0.9,-0.8,1.5,6.0,1.7]
lo=hi=0
for r,g in zip(regs,growth):
    glo,ghi=g-0.05,g+0.05
    # 2021=v/(1+g/100), min when v min,g max; max when v max,g min (g>-100)
    lo+=r[0]/(1+ghi/100); hi+=r[1]/(1+glo/100)
print("implied 2021 regional sum range",lo,hi,"vs global 9.9 interval dual fossil:")
print(" fossil21 dual",dual(9.9,36.3))

print("\n=== Weighted 2022 growth ===")
print("regions using quoted 2021 shares (31,14,8,7,41):",
 (31*-0.9+14*1.5+8*-0.8+7*6+41*1.7)/100, "/101=",(31*-0.9+14*1.5+8*-0.8+7*6+41*1.7)/101)
print("fuels using 2021 shares coal41 oil32 gas22 cem5 others1(unk): known weighted/100=",
 (41*1.0+32*2.2+22*-0.2+5*-1.6)/100)
print("2021 regions backout approx:", end=" ")
sh=[31,14,8,7,41]; g=[3.5,6.2,6.8,11.1,4.5]
w=[s/(1+gg/100) for s,gg in zip(sh,g)]
print("w2020=", [round(x,2) for x in w], "sum",sum(w),"global growth=",sum(x*gg for x,gg in zip(w,g))/sum(w))
print("2021 fuels backout approx shares41,32,22,5,1 growth5.7,5.8,4.8,2.1,unk")
sh=[41,32,22,5]; g=[5.7,5.8,4.8,2.1]; w=[s/(1+gg/100) for s,gg in zip(sh,g)]
print(" known4 weighted growth=",sum(x*gg for x,gg in zip(w,g))/sum(w), "w sum",sum(w))

print("\n=== Table7 2021 errors proj-actual ===")
rows={"World":(4.8,5.1,(4.2,5.4)),"China":(4.3,3.5,(3.0,5.4)),"USA":(6.8,6.2,(6.6,7.0)),"EU":(6.3,6.8,(4.3,8.3)),"India":(11.2,11.1,(10.7,11.7)),"ROW":(3.2,4.5,(2.0,4.3))}
for k,(p,a,r) in rows.items(): print(k,p-a, "actual in range" if r[0]<=a<=r[1] else "OUTSIDE")

print("\n=== Remaining budget years ===")
for b in [105,200,335]: print(b, b/11.1, b*3.664)
for b in [380,730,1230]: print(b, b/40.5, b/3.664)
print("shrink dual: 32 interval",interval(32,0),"121GtCO2 in GtC",(120.5/3.664,121.5/3.664))
print("zero by2050 linear cut 11.1/28=",11.1/28,"11.1/27=",11.1/27)

print("\n=== Table8 ===")
ef=[470,400,465,390,475]; el=[235,195,205,85,205]; tt=[700,595,670,470,680]
ga=[295,235,275,210,280]; sox=[185,155,175,120,180]; sla=[230,185,210,145,210]; bb=[-5,15,15,-5,15]
for i in range(5): print(i, ef[i]+el[i], tt[i], ga[i]+sox[i]+sla[i], "BIMcalc",tt[i]-(ga[i]+sox[i]+sla[i]),"tab",bb[i])
print("EFOS unc 5%:",[x*0.05 for x in ef])
print("1850-22 minus1850-21: EFOS",475-465,"ELUC",205-205,"total",680-670,"GATM",280-275,"SO",180-175,"SL",210-210, "vs 2022 fluxes 10.0,1.1,11.1,5.3,2.9,3.4 (nearest5 rounding)")

print("\n=== Shares ===")
print("2021 fuels 41+32+22+5+1=",41+32+22+5+1)
print("2021 regions 31+14+8+7+41=",31+14+8+7+41,"four=",31+14+8+7,"text59 rest41")
print("2012-21 partitions 48+26+29=",48+26+29, [round(x/10.8*100,2) for x in [5.2,2.9,3.1]])
print("cumulative country: US115/465",115/465*100,"EU80/465",80/465*100,"China70/465",70/465*100)
print("1850-2021 fuel cum 46+35+15+3+1=",46+35+15+3+1)
print("conc 417.2 vs278 above%=",(417.2-278)/278*100,"414.71 to417.2 diff",417.2-414.71)
print("GATM2021 5.2/2.124=",5.2/2.124,"2.46*2.124=",2.46*2.124)
