"""Standalone audit counts for PRISMA 2020 statement (hardcoded from paper tables/text).

Table 1 (PRISMA 2020 item checklist): primary items 1-27, sub-items
10a-10b, 13a-13f, 16a-16b, 20a-20d, 23a-23d, 24a-24c; seven section
headers: Title, Abstract, Introduction, Methods, Results, Discussion,
Other information.
Table 2 (PRISMA 2020 for Abstracts): primary items 1-12.
Development text: 110 of 220 survey respondents; 15 of 22 feedback;
60 documents. Discussion text: 11 of 31 interventions evaluated.
Box 2 ranges: 10a, 13a-13f (six), 16b, 20a-20d (four), 24a-24c.
"""
import re
from collections import defaultdict

table1_items = ["1","2","3","4","5","6","7","8","9","10a","10b","11","12",
 "13a","13b","13c","13d","13e","13f","14","15","16a","16b","17","18","19",
 "20a","20b","20c","20d","21","22","23a","23b","23c","23d","24a","24b","24c",
 "25","26","27"]
table1_sections = ["Title","Abstract","Introduction","Methods","Results",
 "Discussion","Other information"]
table2_items = [str(i) for i in range(1, 13)]

def primary(items):
    return sorted({int(re.match(r"\d+", x).group()) for x in items})

def subitems(items):
    d = defaultdict(list)
    for x in items:
        m = re.match(r"(\d+)([a-z])?$", x)
        if m and m.group(2):
            d[m.group(1)].append(m.group(2))
    return dict(d)

p1 = primary(table1_items)
print(f"Table1 primary count={len(p1)} range={p1[0]}-{p1[-1]} sequential={p1==list(range(1,28))}")
print(f"Table1 sections count={len(table1_sections)} sections={table1_sections}")
print(f"Table1 subitems={subitems(table1_items)}")
print(f"Table1 total rows with item numbers={len(table1_items)}")
p2 = primary(table2_items)
print(f"Table2 primary count={len(p2)} range={p2[0]}-{p2[-1]} sequential={p2==list(range(1,13))}")
print(f"Box2 13a-13f count={len(subitems(table1_items)['13'])} (paper says six)")
print(f"Box2 20a-20d count={len(subitems(table1_items)['20'])} (paper says four)")
print(f"Survey 110/220={110/220} numerator<=denominator={110<=220}")
print(f"Feedback 15/22={15/22:.6f} numerator<=denominator={15<=22}")
print(f"Evaluated interventions 11/31={11/31:.6f} numerator<=denominator={11<=31}")
assert p1 == list(range(1, 28)) and len(table1_sections) == 7
assert p2 == list(range(1, 13))
assert len(subitems(table1_items)["13"]) == 6
assert len(subitems(table1_items)["20"]) == 4
print("ALL CHECKS PASS")
