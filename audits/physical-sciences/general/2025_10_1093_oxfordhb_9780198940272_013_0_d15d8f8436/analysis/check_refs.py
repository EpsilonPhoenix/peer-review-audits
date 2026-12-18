import pymupdf, re
doc=pymupdf.open("raw/paper.pdf")
full=""
for i,p in enumerate(doc):
    t=p.get_text()
    full+=f"\n---PAGE {i+1}---\n"+t

# Find Ecosystem section text
idx=full.find("Geographic and Regional Activity")
print(full[idx-500:idx+1200])
print("\n\n=== refs 250,294,239,38,300 ===")
for n in [38,239,250,294,300]:
    m=re.search(rf"\[{n}\]\s*.{{0,400}}", full, re.S)
    if m:
        print(f"\n[{n}]", m.group(0)[:500].replace("\n"," "))
# Check all bracket citations in whole doc vs ref list entries [n] at line starts in refs pages (page>=25)
refs_text=full[full.find("References"):]
ref_entries=re.findall(r"\[(\d+)\]\s+[A-Z]", refs_text)
print("\nref entries found", len(ref_entries), ref_entries[:20], ref_entries[-10:])
print("missing in 1..387:", [i for i in range(1,388) if str(i) not in ref_entries][:50])
# duplicates in ref entries?
from collections import Counter
c=Counter(ref_entries)
print("dup ref entries:", [k for k,v in c.items() if v>1])
