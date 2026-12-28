# Verify MicroED compound counts and accession codes
commercial_named = [
    "1: progesterone", "2: acetaminophen", "3: ibuprofen",
    "4: carbamazepine", "5: thiostrepton", "6: biotin",
    "7: ethisterone", "8: cinchonine", "9: brucine",
]
chrom_purified_solved = ["10: (+)-limaspermidine", "11: compound 11"]
pdb_codes = ["6MXF"]
ccdc_codes = list(range(1876036, 1876046))
emdb_codes = ["EMD-9282"] + [f"EMD-{i}" for i in range(9284, 9293)]

print(f"Commercial named: {len(commercial_named)} (text claims 11)")
print(f"Chromatographically purified solved: {len(chrom_purified_solved)} (out of 4)")
print(f"Total solved (named 1-11): {len(commercial_named) + len(chrom_purified_solved)}")
print(f"Implied total if 11 commercial + 2 chrom: {11 + len(chrom_purified_solved)}")
print(f"Deposited structures: PDB={len(pdb_codes)} + CCDC={len(ccdc_codes)} = {len(pdb_codes)+len(ccdc_codes)} (EMDB maps={len(emdb_codes)})")
print(f"Stage rotation time at 140 deg / 0.6 deg/s = {140/0.6:.1f} s = {140/0.6/60:.2f} min (text says <3 min)")
