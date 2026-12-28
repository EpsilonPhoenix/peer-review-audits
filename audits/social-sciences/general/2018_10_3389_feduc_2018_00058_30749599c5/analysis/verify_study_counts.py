# Study counts reported in Results -> Study Characteristics (Akosah-Twumasi et al., 2018)
both_listed = [
    "Mau, 2000", "Lee, 2001", "Caldera et al., 2003", "Howard et al., 2009",
    "Fan et al., 2012", "Fan et al., 2014", "Cheung et al., 2013",
    "Choi and Kim, 2013", "Gunkel et al., 2013", "Shin and Kelly, 2013",
    "Zhang et al., 2014", "Guan et al., 2015", "Fouad et al., 2016",
    "Wust and Leko Simic, 2017", "Atitsogbe et al., 2018",
    "Hui and Lent, 2018", "Polenova et al., 2018", "Tao et al., 2018",
]
collectivist_listed = [
    "Yamashita et al., 1999", "Bojuwoye and Mbanjwa, 2006", "Agarwala, 2008",
    "Gokuladas, 2010", "Lent et al., 2010", "Cheung and Arnold, 2014",
    "Sawitri et al., 2014", "Sawitri et al., 2015", "Li et al., 2015",
    "Kim et al, 2016", "Sawitri and Creed, 2017",
]
migrant_listed = ["Hui and Lent, 2018", "Polenova et al., 2018", "Tao et al., 2018"]
single_both_listed = ["Howard et al., 2009"]

print(f"'Fourteen studies' list contains: {len(both_listed)} citations (expected 14)")
print(f"'Twelve studies' list contains: {len(collectivist_listed)} citations (expected 12)")
overlap = sorted(set(both_listed) & set(migrant_listed + single_both_listed))
print(f"Double-counted across groups ({len(overlap)}): {overlap}")
union = set(both_listed) | set(collectivist_listed) | set(migrant_listed) | set(single_both_listed)
print(f"Unique citations across all 4 lists: {len(union)} (claimed total: 30)")
