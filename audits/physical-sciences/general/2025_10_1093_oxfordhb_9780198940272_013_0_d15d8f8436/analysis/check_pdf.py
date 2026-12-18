import pymupdf, re
doc=pymupdf.open("raw/paper.pdf")
print("pages", len(doc))
for i,page in enumerate(doc):
    t=page.get_text()
    if "Figure 1" in t or "Evaluation Categories and Connections" in t:
        print(f"\n=== PAGE {i+1} contains Figure 1 ===")
        print(t[:9000])
    if "References" in t[:2000] or "[1]" in t[:3000]:
        print(f"\n=== POSSIBLE REFS PAGE {i+1} ===")
        print(t[:5000])

# Extract figure page images info
for i,page in enumerate(doc):
    imgs=page.get_images(full=True)
    txt=page.get_text()
    if "Figure 1" in txt:
        print(f"Page {i+1} images: {imgs}")
        # render text blocks
        print("--- blocks ---")
        for b in page.get_text("blocks"):
            print(b[:5], repr(b[4][:250]))
