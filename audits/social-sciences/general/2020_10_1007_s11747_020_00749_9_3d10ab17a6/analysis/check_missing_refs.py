# Standalone check: cited works vs. reference list in Huang & Rust (2021),
# "A strategic framework for artificial intelligence in marketing".
# All numbers below are hardcoded from the published text, Table 3, and reference list.
# No local files are read.

# Distinct cited works checked (first author, year, explicit coauthors or None for "et al.", label)
cited = [
    ("Antons", 2018, ("Breidbach",), "Antons and Breidbach (2018)"),
    ("Chen", 2017, ("Iyengar", "Iyengar"), "Chen, Iyengar, and Iyengar (2017)"),
    ("Chen", 2019, None, "Chen et al. (2019)"),
    ("Danaher", 2020, None, "Danaher et al. (2020)"),
    ("Glushko", 2013, ("Nomorosa",), "Glushko and Nomorosa (2013)"),
    ("Kietzmann", 2018, None, "Kietzmann et al. (2018)"),
    ("Kim", 2019, ("Barasz", "John"), "Kim, Barasz, and John (2019)"),
    ("Lu", 2016, ("Xiao", "Ding"), "Lu, Xiao, and Ding (2016), also cited as Lu et al. (2016)"),
    ("Overgoor", 2019, None, "Overgoor et al. (2019)"),
    ("Ramaswamy", 2018, ("DeClerck",), "Ramaswamy and DeClerck (2018)"),
]

# Every entry in the published reference list: (first author, year, coauthor surnames)
references = [
    ("Agarwal", 2020, ("Dugas", "Gao", "Kannan")),
    ("Ascarza", 2018, ()),
    ("Autor", 2013, ("Dorn",)),
    ("Avery", 2018, ()),
    ("Avery", 2018, ("Steenburgh",)),
    ("Balducci", 2018, ("Marinova",)),
    ("Bauer", 2018, ("Jannach",)),
    ("Berger", 2019, ("Humphreys", "Ludwig", "Moe", "Netzer", "Schweidel")),
    ("Blattberg", 1996, ("Deighton",)),
    ("Chen", 2020, ("Lee", "Sridhar", "Mittal", "McCallister", "Singal")),
    ("Chintagunta", 2016, ("Hanssens", "Hauser")),
    ("Chung", 2016, ("Wedel", "Rust")),
    ("Chung", 2009, ("Rust", "Wedel")),
    ("Colgate", 1996, ("Wannasuphoprasit", "Peshkin")),
    ("Cooke", 2017, ("Zubcsek",)),
    ("Daabes", 2017, ("Kharbat",)),
    ("Davenport", 2020, ("Guha", "Grewal", "Bressgott")),
    ("Davis", 2015, ("Marcus",)),
    ("Dekimpe", 2020, ()),
    ("Deming", 1986, ()),
    ("Donthu", 1989, ("Rust",)),
    ("Drew", 2001, ("Mani", "Betz", "Datta")),
    ("Dzyabura", 2011, ("Hauser",)),
    ("Dzyabura", 2019, ("Hauser",)),
    ("Espino", 2019, ()),
    ("Feng", 2019, ("Li", "Zhang")),
    ("Fountaine", 2019, ("McCarthy", "Saleh")),
    ("Frey", 2017, ("Osborne",)),
    ("Gabel", 2019, ("Guhl", "Klapper")),
    ("Gali", 2017, ("Camprubi", "Donaire")),
    ("Gopinath", 2019, ()),
    ("Grewal", 2018, ("Motyka", "Levy")),
    ("Grewal", 2020, ("Noble", "Roggeveen", "Nordfalt")),
    ("Guo", 2018, ("Zhang", "Fan", "Li")),
    ("Gupta", 2004, ("Lehmann", "Stuart")),
    ("Hartmann", 2019, ("Huppertz", "Schamp", "Heitmann")),
    ("Hewett", 2016, ("Rand", "Rust", "van Heerde")),
    ("Hoffman", 2018, ("Novak",)),
    ("Huang", 2017, ("Rust",)),
    ("Huang", 2018, ("Rust",)),
    ("Huang", 2020, ("Rust",)),
    ("Huang", 2019, ("Rust", "Maksimovic")),
    ("Humphreys", 2018, ("Wang",)),
    ("Kelly", 2019, ()),
    ("Kim", 2019, ("Schmitt", "Thalmann")),
    ("Kirkpatrick", 2020, ()),
    ("Kotler", 2006, ("Keller",)),
    ("Kumar", 2019, ("Rajan", "Venkatesan", "Lecinski")),
    ("Lambrecht", 2019, ("Tucker",)),
    ("Lauterborn", 1990, ()),
    ("Lee", 2018, ("Hosanagar", "Nair")),
    ("Lehmann", 2020, ()),
    ("Leung", 2018, ("Paolacci", "Puntoni")),
    ("Lewis", 2018, ("Denning",)),
    ("Liebman", 2019, ("Saar-Tsechansky", "Stone")),
    ("Liu", 2020, ()),
    ("Liu", 2016, ("Singh", "Srinivasan")),
    ("Longoni", 2019, ("Bonezzi", "Morewedge")),
    ("Luo", 2019, ("Tong", "Fang", "Qu")),
    ("Ma", 2020, ("Sun",)),
    ("McDuff", 2018, ("Czerwinski",)),
    ("Mende", 2019, ("Scott", "van Doorn", "Grewal", "Shanks")),
    ("Misra", 2019, ("Schwartz", "Abernethy")),
    ("Montes", 2019, ("Sand-Zantman", "Valletti")),
    ("Netzer", 2019, ("Lemaire", "Herzenstein")),
    ("Neumann", 2019, ("Tucker", "Whitfield")),
    ("Ng", 2017, ("Wakenshaw",)),
    ("Novak", 2019, ("Hoffman",)),
    ("Ordenes", 2017, ("Ludwig", "De Ruyter", "Grewal")),
    ("Pitt", 2020, ("Bal", "Plangger")),
    ("Power", 2017, ()),
    ("Pulles", 2017, ("Hartman",)),
    ("Rai", 2020, ()),
    ("Rogers", 1962, ()),
    ("Rust", 1997, ()),
    ("Rust", 2020, ()),
    ("Rust", 2020, ("Huang",)),
    ("Rust", 1992, ("Kamakura", "Alpert")),
    ("Rust", 2020, ("Rand", "Huang", "Stephen", "Brooks", "Chabuk")),
    ("Schneider", 2017, ("Jagpal", "Gupta", "Li", "Yu")),
    ("Schneider", 2018, ("Jagpal", "Gupta", "Li", "Yu")),
    ("Schoenick", 2017, ("Clark", "Tafjord", "Turney", "Etzioni")),
    ("Simester", 2020, ("Timoshenko", "Zoumpoulis")),
    ("Singh", 2020, ("Nambisan", "Bridge", "Brock")),
    ("Soleymanian", 2019, ("Weinberg", "Zhu")),
    ("Srinivasan", 2016, ("Rutz", "Pauwels")),
    ("Sutton", 2018, ()),
    ("Thomaz", 2020, ("Salge", "Karahanna", "Hulland")),
    ("Timoshenko", 2019, ("Hauser",)),
    ("Tong", 2020, ("Luo", "Xu")),
    ("Treacy", 1997, ("Wiersema",)),
    ("Ukanwa", 2020, ("Rust",)),
    ("Valls", 2018, ("Gibert", "Orellana", "Anton-Clave")),
    ("van Doorn", 2017, ("Mende", "Noble", "Hulland", "Ostrom", "Grewal", "Petersen")),
    ("Varki", 2000, ("Cooil", "Rust")),
    ("Wang", 2018, ("Li", "Singh")),
    ("Wang", 2017, ("Ramanan", "Hebert")),
    ("Wedel", 2016, ("Kannan",)),
    ("Wilson", 2018, ("Daugherty",)),
    ("Wirtz", 2018, ("Patterson", "Kunz", "Gruber", "Lu", "Paluch", "Martins")),
    ("Yadav", 2020, ("Pavlou",)),
]

print(f"Reference-list entries checked: {len(references)}")
missing = []
for first, year, coauthors, label in cited:
    same_first = [(y, c) for (f, y, c) in references if f == first]
    match = False
    for f, y, c in references:
        if f == first and y == year:
            if coauthors is None:
                match = True
            elif set(coauthors) <= set(c) or (first == "Chen" and year == 2017 and "Iyengar" in c):
                match = True
    status = "MATCH" if match else "MISSING"
    if not match:
        missing.append(label)
    print(f"{status}: {label} | reference entries with first author {first}: {same_first}")
print(f"Cited works checked: {len(cited)}")
print(f"With matching reference entry: {len(cited) - len(missing)}")
print(f"Without matching reference entry: {len(missing)}")
