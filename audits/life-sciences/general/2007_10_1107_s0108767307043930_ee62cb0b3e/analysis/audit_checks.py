import math
# Table 1 (Section 2.3): (compound, N no solvent, N incl solvent, heavy, resolution)
rows = [
 ("Hirustasin",402,467,"10 S",1.40),
 ("Cyclodextrin",448,467,"None",0.88),
 ("Decaplanin",448,635,"4 Cl",1.00),
 ("Cyclodextrin",483,562,"None",1.00),
 ("Buchandin",516,634,"10 S",1.05),
 ("Amylose-CA26",624,771,"None",1.10),
 ("Viscotoxin B2",722,818,"12 S",1.05),
 ("Mersacidin",750,826,"24 S",1.04),
 ("PNA",750,900,"None",1.05),
 ("Feglymycin",828,1026,"None",1.10),
 ("Tsuchimycin",1069,1283,"24 Ca",1.00),
 ("HiPIP Cv",1264,1599,"8 Fe",1.20),
 ("Cytochrome c3",2024,2208,"8 Fe",1.20),
]
print("n_rows", len(rows))
print("incl>=no_solvent all", all(a<=b for _,a,b,_,_ in rows))
print("no_solvent_nondec", all(rows[i][1]<=rows[i+1][1] for i in range(len(rows)-1)))
none=[r for r in rows if r[3]=="None"]
print("largest_none_by_no_solvent", max(none,key=lambda r:r[1]))
print("largest_none_by_incl_solvent", max(none,key=lambda r:r[2]))
print("feglymycin_incl_minus_no", 1026-828)
print("tetrahedron_edge_over_center_distance sqrt(8/3)", math.sqrt(8/3))
print("random_omit_retained_fraction_of_N 1.3*0.70", 1.3*0.70)
print("pdb2pnk_recall 197/205", 197/205, "unlocated", 205-197)
print("fig3c 23/100", 23/100)
print("memory_factor_GB_decimal", (4e9/2)/(32*1024))
print("memory_factor_GiB", (4*1024**3/2)/(32*1024))
print("dual_space_1993_minus_1986", 1993-1986)
print("dfix_o_o 1.6330*1.5", 1.6330*1.5)
