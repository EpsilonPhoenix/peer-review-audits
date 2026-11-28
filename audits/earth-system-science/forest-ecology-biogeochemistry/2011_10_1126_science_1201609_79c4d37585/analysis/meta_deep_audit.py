"""Deep check of every prose number, Table 1-3 consistency, Tropical Asia rate, and Figure 1 crop."""
import math
import fitz  # PyMuPDF

# 1. Crop Figure 1 regions around Americas regrowth and all numbers to verify exact digits
doc = fitz.open("../raw/paper.pdf")
page11 = doc[10]
# Render at high DPI
pix = page11.get_pixmap(dpi=300)
pix.save("fig1_highres.png")
# Also extract text blocks from page 11 if any
print("Page 11 text:", repr(page11.get_text()))

# Crop Americas regrowth region (left-lower quadrant of page 11)
rect = page11.rect
# Americas regrowth is around x: 15%-45%, y: 40%-80%
clip = fitz.Rect(rect.width * 0.10, rect.height * 0.35, rect.width * 0.45, rect.height * 0.80)
pix_crop = page11.get_pixmap(dpi=400, clip=clip)
pix_crop.save("fig1_americas_crop.png")
print("Saved high-res crops.")

# 2. Check SE Asia Tropical Intact assumption vs Table 2
# Text p. 2: "assumed that forest C stocks of SE Asia (9% of total intact tropical forest area)
# are changing at the mean rate of Africa and South America"
# Table 2 Tropical Intact:
# 1990-1999:
#   Asia:     bio=125, dw=13, lit=2, soil=ND, hwp=5,  tot=144, unc=38,  per_area=0.88
#   Africa:   bio=469, dw=48, lit=7, soil=ND, hwp=9,  tot=532, unc=302, per_area=0.94
#   Americas: bio=573, dw=48, lit=9, soil=ND, hwp=22, tot=652, unc=166, per_area=0.77
# 2000-2007:
#   Asia:     bio=100, dw=10, lit=1, soil=ND, hwp=6,  tot=117, unc=30,  per_area=0.90
#   Africa:   bio=425, dw=43, lit=6, soil=ND, hwp=8,  tot=482, unc=274, per_area=0.94
#   Americas: bio=345, dw=45, lit=5, soil=ND, hwp=23, tot=418, unc=386, per_area=0.53

A_asia_90, A_afr_90, A_am_90 = 144/0.88, 532/0.94, 652/0.77
A_asia_00, A_afr_00, A_am_00 = 117/0.90, 482/0.94, 418/0.53

print("\nTropical Intact non-HWP (bio+dw+lit) per area:")
for name, bio, dw, lit, hwp, A in [
    ("Asia 90s", 125, 13, 2, 5, A_asia_90),
    ("Africa 90s", 469, 48, 7, 9, A_afr_90),
    ("Americas 90s", 573, 48, 9, 22, A_am_90),
    ("Asia 00s", 100, 10, 1, 6, A_asia_00),
    ("Africa 00s", 425, 43, 6, 8, A_afr_00),
    ("Americas 00s", 345, 45, 5, 23, A_am_00),
]:
    eco = bio + dw + lit
    print(f"  {name:14s}: A={A:6.1f} Mha | bio/A={bio/A:.3f} | eco/A={eco/A:.3f} | hwp/A={hwp/A:.3f} | tot/A={(eco+hwp)/A:.3f}")

print("  90s mean eco/A (Africa, Americas):", (524/A_afr_90 + 630/A_am_90)/2, "vs Asia:", 140/A_asia_90)
print("  00s mean eco/A (Africa, Americas):", (474/A_afr_00 + 395/A_am_00)/2, "vs Asia:", 111/A_asia_00)
print("  90s mean bio/A (Africa, Americas):", (469/A_afr_90 + 573/A_am_90)/2, "vs Asia:", 125/A_asia_90)
print("  00s mean bio/A (Africa, Americas):", (425/A_afr_00 + 345/A_am_00)/2, "vs Asia:", 100/A_asia_00)

# 3. Check ALL percentage changes in main text vs Table 1 & Table 2
print("\n=== PROSE PERCENTAGE AUDIT ===")
checks = [
    ("Temperate sink increase (T1: 0.67->0.78)", (0.78-0.67)/0.67*100, 17, "Table 1"),
    ("Temperate sink increase (T2: 673->777)", (777-673)/673*100, 17, "Table 2"),
    ("Tropical intact decrease (T1: 1.33->1.02)", (1.02-1.33)/1.33*100, -23, "Table 1"),
    ("Tropical intact decrease (T2: 1328->1017)", (1017-1328)/1328*100, -23, "Table 2"),
    ("European Russia sink increase (T2: 146->199)", (199-146)/146*100, 35, "Table 2"),
    ("US sink increase (T2: 179->239)", (239-179)/179*100, 33, "Table 2"),
    ("Europe temperate biomass increase (T2: 117->137)", (137-117)/117*100, 17, "Table 2"),
    ("China sink increase (T2: 135->182)", (182-135)/135*100, 34, "Table 2"),
    ("China biomass ratio (T2: 60->115)", 115/60, 2.0, "Table 2"),
    ("Tropical intact % of total tropical area (1392/1949)", 1392/1949*100, 70, "Text"),
    ("Tropical regrowth % of total tropical area (557/1949)", 557/1949*100, 30, "Text"),
    ("Gross defor / fossil fuel 90s (3.03/6.5)", 3.03/6.5*100, 40, "T1/T3"),
    ("Gross defor / fossil fuel 00s (2.82/7.6)", 2.82/7.6*100, 40, "T1/T3"),
    ("Gross defor / fossil fuel 90-07 (2.94/6.99)", 2.94/((10*6.5+8*7.6)/18)*100, 40, "T1/T3"),
    ("All tropics sink / gross sink 90s (2.903/4.068)", 2.903/4.068*100, 70, "T2"),
    ("All tropics sink / gross sink 00s (2.740/4.017)", 2.740/4.017*100, 70, "T2"),
    ("Non-biomass stock % of 861 (383+73+43)/861", (383+73+43)/861*100, 60, "Text p1 vs p3"),
    ("Cumulative gross sink / cumulative fossil fuel (73/126)", 73/126*100, 60, "Text p4"),
]
for desc, calc, rep, src in checks:
    print(f"  {desc:55s}: calc={calc:6.2f} vs rep={rep} ({src})")

# 4. Check Table 2 uncertainty patterns!
print("\n=== TABLE 2 RELATIVE UNCERTAINTIES (unc / tot) ===")
import json
from pathlib import Path
t2 = json.loads(Path("../parsed/tables/table_2.json").read_text())
for r in t2["rows"][4:]:
    if not r[1].strip():
        print(f"--- {r[0].strip()} ---")
        continue
    name = r[0].strip()
    t90, u90 = float(r[5]), float(r[6])
    t00, u00 = float(r[12]), float(r[13])
    print(f"  {name:22s}: 90s={u90/t90*100:5.1f}% ({u90:.0f}/{t90:.0f}) | 00s={u00/t00*100:5.1f}% ({u00:.0f}/{t00:.0f})")

# 5. Check significance of claimed "significant" changes!
print("\n=== SIGNIFICANCE TESTS (using reported uncertainties as 1-sigma vs 95% CI) ===")
def z_test(m1, u1, m2, u2, name):
    diff = m2 - m1
    se = math.sqrt(u1**2 + u2**2)
    z = diff / se
    print(f"  {name:35s}: {m1}±{u1} -> {m2}±{u2} | diff={diff:+.2f}±{se:.2f} | z={z:+.2f} (if u=1sigma) | if u=1.96sigma, z={z*1.96:+.2f}")

z_test(0.67, 0.08, 0.78, 0.09, "Temperate (T1)")
z_test(673, 78, 777, 89, "Temperate (T2)")
z_test(1.33, 0.35, 1.02, 0.47, "Tropical Intact (T1)")
z_test(146, 37, 199, 50, "European Russia (T2, 'significant')")
z_test(179, 34, 239, 45, "United States (T2)")
z_test(135, 34, 182, 45, "China (T2)")
z_test(26, 6, 10, 3, "Canada (T2)")
z_test(65, 16, 27, 7, "European boreal (T2)")
z_test(1.46, 0.70, 1.10, 0.70, "Tropical LUC (T1)")
z_test(3.03, 0.49, 2.82, 0.45, "Tropical gross defor (T1)")
