efos = 9.6
eluc = 1.3
gatm = 5.2
sland = 3.3
total = efos + eluc
for label, socean in [("Table 7 ocean sink", 2.8), ("executive summary ocean sink", 2.9)]:
    bim = efos + eluc - (gatm + socean + sland)
    share = socean / 10.9 * 100
    print(f"{label} {socean}: BIM = {bim:.1f} Gt C yr-1, share = {share:.1f}% of 10.9")
print("Table 7 BIM for 2013-2022: -0.4 Gt C yr-1; total emissions 10.9 Gt C yr-1")
