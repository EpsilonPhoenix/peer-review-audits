import math
import fitz

doc = fitz.open("/home/epsilon/Desktop/auto-peer-review/data/papers/10_1126_science_1201609_79c4d37585/raw/paper.pdf")
print(f"PDF pages: {len(doc)}")
for i, page in enumerate(doc):
    txt = page.get_text("text")
    print(f"--- Page {i+1} (len={len(txt)}) ---")
    if i >= 9 or "Fig" in txt:
        print(txt[:1500])
