import math
from scipy import stats
# Identity Delta ln(VA/H) coef = Delta ln(VA) coef - Delta ln(H) coef (same sample/spec)
print("OLS no ind trends (A3): 0.602-0.030=",0.602-0.030,"vs VA/H 0.572")
print("OLS ind trends (A3): 0.358-0.006=",0.358-0.006,"vs VA/H 0.352")
print("IV no country trends (Table4): 0.545-(-0.289)=",0.545+0.289,"vs 0.833")
print("IV country trends (Table4): 0.607-(-0.266)=",0.607+0.266,"vs 0.873")
# Reduced form (Table5 Panel A) / first stage (A5, 1.321) = IV Table4 col with country trends
print("RF/first-stage VA/H:",1.153/1.321,"VA:",0.802/1.321,"H:",-0.351/1.321)
# Annualised translations
print("0.446/14=",0.446/14," exp-1=",math.exp(0.446/14)-1)
print("Table4 range 0.36/14,0.57/14:",0.36/14,0.57/14," exp-1:",math.exp(0.36/14)-1,math.exp(0.57/14)-1)
print("IV vs OLS country trends VA/H ratio:",0.873/0.572)
# Sample drift flag: Table5 Panel D 27 obs explained in text
print("17*14=",17*14," Table5 panels 238/72/72/27 all reported with subsample definitions in text")
# A5 first stages t^2 vs F
for label,b,se,F in [("replaceable alone",1.321,0.107,152.6),("initial density alone",0.515,0.057,82.9),("shift-share alone",0.898,0.063,203.0)]:
    print(label, "t^2=",(b/se)**2,"reported F=",F)
# A8 depreciation: all percentile productivity t
for label,b,se in [("d05 OLS VA/H",0.593,0.126),("d10 OLS VA/H",0.572,0.118),("d15 OLS VA/H",0.395,0.122),("d05 IV VA/H",0.824,0.150),("d10 IV VA/H",0.873,0.157),("d15 IV VA/H",1.107,0.218)]:
    print(label, round(b/se,2))
