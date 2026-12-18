"""Local audit checks for pkt_59b3a3467b67 (PRISMA 2020 statement paper).
Reads workspace files locally only to document the audit; not part of submission.
"""
import json, re, collections

paper = open("parsed/paper.md").read()
tbl1 = json.load(open("parsed/tables/tbl1.json"))
tbl2 = json.load(open("parsed/tables/tbl2.json"))

def items(tbl):
    return [r[1] for r in tbl["rows"] if len(r) > 1 and r[1].strip()]

i1, i2 = items(tbl1), items(tbl2)
tops1 = sorted({re.match(r"\d+", x).group() for x in i1}, key=int)
print("Table 1 labelled rows:", len(i1), i1)
print("Table 1 distinct top-level items:", len(tops1), "missing:", [n for n in range(1, 28) if str(n) not in tops1],
      "duplicates:", [k for k, v in collections.Counter(i1).items() if v > 1])
sections1 = [r[0] for r in tbl1["rows"] if r[1].strip() == "" and r[0].strip()]
print("Table 1 sections:", sections1, "count:", len(sections1))
print("Table 2 items:", len(i2), i2, "sequential 1..12:", i2 == [str(n) for n in range(1, 13)])

# Sub-item ranges named in text/Box 2
for top, expected in [("10", ["10a", "10b"]), ("13", [f"13{c}" for c in "abcdef"]),
                      ("16", ["16a", "16b"]), ("20", [f"20{c}" for c in "abcd"]),
                      ("23", [f"23{c}" for c in "abcd"]), ("24", ["24a", "24b", "24c"])]:
    got = [x for x in i1 if re.match(rf"^{top}[a-z]$", x)]
    print(f"Item {top} sub-items ok:", got == expected, got)

# Box 2 cross-references exist in Table 1
box = paper[paper.find("Box 2Noteworthy"):paper.find("Fig 1PRISMA")]
boxrefs = re.findall(r"#(\d+[a-z]?(?:-\d+[a-z])?)", box)
def expand(s):
    if "-" not in s:
        return [s]
    a, b = s.split("-")
    ma, mb = re.match(r"(\d+)([a-z])", a), re.match(r"(\d+)([a-z])", b)
    return [f"{ma.group(1)}{c}" for c in "abcdefghijklmnopqrstuvwxyz"[ord(ma.group(2)) - 97: ord(mb.group(2)) - 96]]
expanded = [x for r in boxrefs for x in expand(r)]
print("Box 2 refs:", boxrefs)
print("Box 2 refs all in Table 1:", all(x in i1 for x in expanded))

# Development / Discussion fractions (hardcoded from text, denominators >= numerators)
print(f"Survey 110/220 = {110/220:.3f}; feedback 15/22 = {15/22:.3f}; evaluated 11/31 = {11/31:.3f}")
assert 110 <= 220 and 15 <= 22 and 11 <= 31

# No inferential statistics to recompute in main text
print("p-value statements:", re.findall(r"\b[Pp]\s*[<=>]\s*0\.\d+", paper))
print("percent statements:", re.findall(r"\d+%", paper))
print("Citations max numeric token (incl. years/items, upper bound):",
      max(int(x) for x in re.findall(r"\b(\d{1,2})\b", paper)))
print("Reference entries:", len(json.load(open("parsed/document.json"))["references"]))
print("ALL CHECKS DONE")
