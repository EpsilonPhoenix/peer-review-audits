import math

F=3.664  # GtCO2 per GtC Table1
PPM=2.124

print("=== Table7 2024 BIM ===")
efos,eluc,gatm,socean,sland=10.2,1.2,6.1,3.0,3.2
print("total",efos+eluc,"sinks",gatm+socean+sland,"BIM",efos+eluc-(gatm+socean+sland))
efos23,eluc23,g23,s23,sl23=10.1,1.0,5.9,2.9,2.3
print("2023 total",efos23+eluc23,"sinks",g23+s23+sl23,"BIM rounded inputs",efos23+eluc23-(g23+s23+sl23),"text -0.02")

print("\n=== EFOS growth ===")
print("10.1*1.008=",10.1*1.008)
print("range -0.2% to 1.7%:",10.1*0.998,10.1*1.017)

print("\n=== China Carbon Monitor range ===")
est=-0.8; lo=-1.3; hi=-1.4
print(f"est {est} lo {lo} hi {hi} lo<=hi? {lo<=hi} lo<=est<=hi? {lo<=est<=hi}")

print("\n=== GATM ppm ===")
for ppm in [2.85,2.88,2.87,2.79]:
    print(ppm, ppm*PPM)
print("avg ppm",(2.85+2.88)/2)

print("\n=== concentration ===")
print("422.45-419.31",422.45-419.31)
print("419.31+2.87",419.31+2.87)
print("pct above 278",(422.45-278)/278*100)
print("pct above 278.3",(422.45-278.3)/278.3*100)

print("\n=== conversions GtC->GtCO2 ===")
for c,co2 in [(10.2,37.4),(1.2,4.2),(11.4,41.6),(11.1,40.6),(10.1,36.8),(3.3,11.9),(1.3,4.9),(0.7,2.4),(0.9,3.2),(0.3,1.2),(4.0,14.5),(2.2,8.2)]:
    print(c,co2,"calc",round(c*F,3),"diff",round(co2-c*F,3))

print("\n=== RCB averaging ===")
ipcc=[85,180,315]; fors=[45,140,290]; rep=[65,160,305]
for a,b,r in zip(ipcc,fors,rep):
    print((a+b)/2, r)
ipcc_co2=[305,655,1155]; fors_co2=[160,510,1060]; rep_co2=[235,585,1110]
for a,b,r in zip(ipcc_co2,fors_co2,rep_co2):
    print("CO2 avg",(a+b)/2,r,"repGtC*F",r*F if False else "")
for c,co2 in zip(rep,rep_co2):
    print(c,co2,c*F)

print("\n=== years equivalent ===")
for rc in rep:
    print(rc, rc/11.4)
for rc in rep_co2:
    print(rc, rc/41.6)

print("\n=== net-zero scenarios ===")
E=11.4
for target_years,label in [(26,"2050 (2024->2050)"),(16,"2040")]:
    n=target_years
    cut=E/n
    print(label,"cut",cut,"pct",cut/E*100,"cut GtCO2",cut*F)
    discrete_first_cut=n*E - cut*n*(n+1)/2  # sum k=1..n (E-cut*k), last=0
    continuous=E*n/2
    print(" discrete sum (first year E-cut ... 0):",discrete_first_cut)
    print(" continuous triangle:",continuous)
    # annual totals starting at E in 2025 declining to ... if zero after n years but n+1 points?
    print(" reported cum GtC:",145 if n==26 else 90)

print("\n=== net zero with reported % ===")
for pct,rep_cum,rep_cut in [(3.9,145,0.4)]:
    print("cut from 3.9% of 11.4",11.4*pct/100)

print("\n=== Table9 text checks ===")
# OECD etc already eyeballed

print("\n=== country weighted 2024 growth (approx rounded levels) ===")
# Use 2024 levels given approx, back out 2023
data=[
 ("China",3.3,0.1),
 ("USA",None,-0.9), # level ambiguous wording 1.3 is 2023 per text
 ("EU27",0.7,-2.8),
 ("India",0.9,3.7),
 ("IAS",0.3,7.8),
 ("ROW",4.0,1.2),
]
# USA 2023=1.3 =>2024=1.2883
levels2023={"China":3.3/1.001,"USA":1.3,"EU27":0.7/0.972,"India":0.9/1.037,"IAS":0.3/1.078,"ROW":4.0/1.012}
growth={"China":0.1,"USA":-0.9,"EU27":-2.8,"India":3.7,"IAS":7.8,"ROW":1.2}
tot23=sum(levels2023.values()); change=sum(levels2023[k]*growth[k]/100 for k in levels2023)
print(levels2023,"sum2023",tot23,"change",change,"pct",change/tot23*100,"sum2024",tot23+change)
print("with cement carbonation -0.21: 2024",tot23+change-0.21)

print("\n=== ELUC fires TgC ===")
# SE Asia peat 27->2, SE Asia trop 33->8, SAm trop 121->334
d=(2-27)+(8-33)+(334-121)
print("net TgC listed regions",d,"GtC",d/1000,"text +0.17 GtC")

print("\n=== interval feasibility for ELUC pair 1.2 GtC / 4.2 GtCO2 ===")
# GtC rounds to1.2: [1.15,1.25); GtCO2 rounds4.2: [4.15,4.25)/F
print(4.15/F,4.25/F,"overlap with [1.15,1.25):",max(1.15,4.15/F),min(1.25,4.25/F))
print("total pair 11.4/41.6")
print(41.55/F,41.65/F,"overlap",max(11.35,41.55/F),min(11.45,41.65/F))
