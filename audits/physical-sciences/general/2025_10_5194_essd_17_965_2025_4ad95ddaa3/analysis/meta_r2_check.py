# Standalone checks, numbers hardcoded from paper. No local file reads.
# China Carbon Monitor range (Sect 3.1.4)
est, lo, hi = -0.8, -1.3, -1.4
print("China CM: lo<=hi", lo <= hi, "est in [lo,hi]", lo <= est <= hi,
      "est in swapped", min(lo,hi) <= est <= max(lo,hi), "width", hi-lo)
# Table 7 2024: EFOS 10.2 ELUC 1.2 GATM 6.1 SOCEAN 3.0 SLAND 3.2 BIM -0.9
print("Table7 total", 10.2+1.2, "BIM", 10.2+1.2-(6.1+3.0+3.2))
# EFOS growth: 10.1 *1.008
print("EFOS 2024 from 10.1 +0.8%:", 10.1*1.008)
# GATM conversion Table1 factor 2.124 GtC/ppm
for ppm in (2.85, 2.88, 2.87):
    print(f"{ppm} ppm -> {ppm*2.124:.3f} GtC")
print("avg ppm", (2.85+2.88)/2, "52% check", (422.45-278.3)/278.3*100)
# RCB averages GtC and GtCO2 factor 44/12=3.6667, rounding to nearest 5
ipcc=[85,180,315]; forster=[45,140,290]
for a,b in zip(ipcc,forster):
    print("RCB avg GtC", (a+b)/2, "-> GtCO2 raw", (a+b)/2*44/12)
print("years at 11.4:", [x/11.4 for x in (65,160,305)], [x/11.4 for x in (65,160,302.5)])
# Net-zero illustrative: linear decline from 11.4 in 2025
# continuous triangle 2025-2050 (26y to zero at end 2050): 0.5*26*11.4
print("NZ2050 triangle26", 0.5*26*11.4, "annual cut GtC", 11.4/26, "pct", 11.4/26/11.4*100)
print("NZ2040 triangle16", 0.5*16*11.4, "annual cut", 11.4/16)
# discrete sums: emissions in year k (2025..2049/2050) decline linearly to 0
for end_year in (2050,2040):
    start=2025; n=end_year-start+1
    # if 2025 emissions = 11.4*(n-1)/n ... 2050=0? sum variants
    vals=[11.4*(end_year-y)/(end_year-2024) for y in range(2025,end_year+1)]
    print(f"discrete to zero in {end_year} (2025=11.4*frac) sum={sum(vals):.1f} n={n}")
    vals2=[11.4*(end_year-y+1)/(end_year-2024+1) for y in range(2025,end_year+1)]
    print(f"  variant sum={sum(vals2):.1f}")
# ELUC fires TgC: -25 -25 +213
print("ELUC fire net TgC", (2-27)+(8-33)+(334-121))
# total growth using GtCO2 pairs 40.6 ->41.6
print("total growth GtCO2 pair %", (41.6/40.6-1)*100, "GtC rounded pair %", (11.4/11.1-1)*100)
# range containment all 3.1.4 ranges
ranges=[("global GCB",0.8,-0.2,1.7),("global CM",0.8,0.5,1.1),("coal",0.1,-1.0,1.2),("oil",0.9,0.3,1.6),
("gas",2.5,1.3,3.8),("cement",-3.5,-5.3,-1.6),("China GCB",0.1,-1.7,1.9),("China CM",-0.8,-1.3,-1.4),
("USA GCB",-0.9,-2.1,0.3),("USA CM",1.3,1.0,1.6),("EU GCB",-2.8,-5.2,-0.3),("EU CM",-4.5,-5.4,-3.6),
("India GCB",3.7,3.3,4.0),("India CM",5.0,4.4,5.5),("RoW GCB",1.2,-0.7,3.2),("RoW CM",1.5,-1.2,1.8)]
for name,e,l,u in ranges:
    print(name, l<=e<=u)
