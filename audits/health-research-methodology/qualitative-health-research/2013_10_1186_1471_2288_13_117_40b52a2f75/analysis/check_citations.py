import json
import re
from pathlib import Path

ws = Path("/home/epsilon/Desktop/auto-peer-review/data/papers/10_1186_1471_2288_13_117_40b52a2f75")
paper_md = (ws / "parsed/paper.md").read_text(encoding="utf-8")
refs_data = json.loads((ws / "parsed/references.json").read_text(encoding="utf-8"))
raw_refs = refs_data[0]["raw_citation"]

# Split raw_refs cleanly by reference number 1. .. 41.
parts = re.split(r"(?=(?:^|\s)\d{1,2}\.\s+[A-Z])", raw_refs)
refs = {}
for p in parts:
    p = p.strip()
    m = re.match(r"^(\d{1,2})\.\s+(.*)$", p, flags=re.S)
    if m:
        num = int(m.group(1))
        text = m.group(2).strip()
        # strip trailing page/doi boilerplate from ref 41
        text = re.split(r"doi:10\.1186|Gale et al\. BMC", text)[0].strip()
        refs[num] = text

for i in range(1, 42):
    print(f"[{i}] {refs.get(i, 'MISSING')}")

print("\n--- CITATION CONTEXTS ---")
flat = re.sub(r"\s+", " ", paper_md)
for m in re.finditer(r"([^.!?]*\[[0-9,\-\s]+\][^.!?]*[.!?])", flat):
    print("CTX:", m.group(1).strip())
