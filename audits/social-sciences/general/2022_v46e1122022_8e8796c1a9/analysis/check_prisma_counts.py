# Standalone audit counts: numbers hardcoded from Rev Panam Salud Publica 2022;46:e112 (PRISMA 2020, Portuguese translation of BMJ 2021;372:n71)
# No local file reads.
sections = ["Title","Abstract","Introduction","Methods","Results","Discussion","Other information"]
print("sections:", len(sections), sections)
items = list(range(1,28))
print("main checklist items 1..27 count:", len(items))
subitems = {"10a-10b":2,"13a-13f":6,"16a-16b":2,"20a-20d":4,"23a-23d":4,"24a-24c":3}
for k,v in subitems.items():
    a,b=k.split("-"); lo=a[-1]; hi=b[-1]
    calc=ord(hi)-ord(lo)+1
    print(k, "claimed", v, "computed", calc, "match", calc==v)
print("abstract checklist items 1..12 count:", len(list(range(1,13))))
print("survey 110/220 =", 110/220, "=", f"{110/220*100:.1f}%")
print("layout feedback 15/22 =", 15/22, "=", f"{15/22*100:.2f}%")
print("adherence interventions evaluated 11/31 =", 11/31, "=", f"{11/31*100:.2f}%")
print("authors on byline:", 26, "named absentees from development meeting: 5 -> meeting members =", 26-5)
print("named preliminary-checklist feedback contributors listed:", 15)
refs=list(range(1,73))
print("references 1..72 count:", len(refs), "sequential no gaps:", refs==list(range(1,73)))
print("PRISMA 2009 simultaneous-publication refs 4-10 count:", len(range(4,11)))
print("explanation-and-elaboration refs 12-16 count:", len(range(12,17)))
