import pymupdf

doc = pymupdf.open("/home/epsilon/Desktop/auto-peer-review/data/papers/10_1126_science_1201609_79c4d37585/raw/paper.pdf")

for pno in [0, 1, 6, 7]:
    print(f"================ PAGE {pno+1} ================")
    txt = doc[pno].get_text("text")
    if pno == 0:
        idx = txt.find("Global forest C stocks")
        print(txt[idx:])
    elif pno == 1:
        print(txt)
    elif pno == 6:
        print(txt)
    elif pno == 7:
        # Print lines around Canada, Temperate Subtotal, Tropical Regrowth Americas
        for line in txt.splitlines():
            if any(k in line for k in ["Canada", "Subtotal", "Americas", "Temperate", "Boreal", "Regrowth"]):
                print(line)
        print("\n--- Full Table 2 blocks for Canada and Tropical Regrowth ---")
        # Render Table 2 crop or inspect blocks
        blocks = doc[pno].get_text("blocks")
        for b in blocks:
            s = b[4].replace("\n", " | ")
            if any(k in s for k in ["Canada", "858", "807", "777", "673", "493", "499"]):
                print(f"  bbox={b[:4]}: {s}")
