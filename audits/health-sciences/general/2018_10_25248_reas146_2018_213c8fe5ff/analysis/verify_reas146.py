# 1) Cavalcanti et al. (2012) binary operational classification reported in Results
pb_pct = 54.3
mb_pct = 47.7
print(f"Cavalcanti (E3) operational classification: PB {pb_pct}% + MB {mb_pct}% = {pb_pct + mb_pct:.1f}% (expected 100.0%, excess +{pb_pct+mb_pct-100:.1f}%)")
# 2) Publication years in Quadro 01 vs References list
q1_2015 = ["E6", "E7", "E8", "E9", "E10", "E11"]
q1_2016 = ["E12", "E13", "E14", "E15"]
ref_mismatches = [("E5 (Pieri)", 2014, 2012), ("E12 (Matos)", 2016, 2015), ("E13 (Oliveira)", 2016, 2015)]
print(f"Quadro 01 counts: 2015={len(q1_2015)} ({100*len(q1_2015)/15:.0f}%), 2016={len(q1_2016)} ({100*len(q1_2016)/15:.0f}%)")
print(f"Quadro 01 vs References year mismatches: {len(ref_mismatches)}")
for name, yq, yr in ref_mismatches:
    print(f"  {name}: Quadro 01={yq}, References={yr}")
# 3) Palu & Cetolin (E8) operational check
print(f"Palu & Cetolin (E8): 102/129={100*102/129:.2f}% (rep 79.05%), 27/129={100*27/129:.2f}% (rep 20.95%)")
