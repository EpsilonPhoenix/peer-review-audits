import json, re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
text = (root / "parsed" / "paper.md").read_text()
print("percentages:", re.findall(r"\d+(?:\.\d+)?\s*%", text))
nums = set()
for c in re.findall(r"\[([0-9,\s–\-]+)\]", text):
    for part in c.replace("–", "-").split(","):
        part = part.strip()
        if "-" in part:
            a, b = part.split("-"); nums.update(range(int(a), int(b) + 1))
        elif part.isdigit():
            nums.add(int(part))
print("cited refs min/max/count/missing:", min(nums), max(nums), len(nums),
      sorted(set(range(1, max(nums) + 1)) - nums))
for kw in ["p <", "p =", "p-value", "confidence interval", "regression",
           "odds ratio", "standard deviation"]:
    print(kw, text.lower().count(kw.lower()))
tab = json.loads((root / "parsed" / "tables" / "table_1.json").read_text())
for row in tab["rows"]:
    print("table bullet counts:", [c.count("•") for c in row])
refs = json.loads((root / "parsed" / "references.json").read_text())
print("reference list reaches 39:", "39." in " ".join(r["raw_citation"] for r in refs))
