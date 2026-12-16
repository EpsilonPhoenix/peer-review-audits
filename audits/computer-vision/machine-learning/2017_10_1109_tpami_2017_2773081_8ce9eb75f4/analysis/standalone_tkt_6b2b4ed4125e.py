"""Section 4.2 (p.9) network expansion claim vs. Tables 1(a) p.7, 2(a) p.9."""
# (pair, LwF new Table 1a, Feat.Extr. delta Table 1a, expansion Table 2a)
rows = [
    ("ImageNet->CUB", 57.7, -5.2, 54.0),
    ("ImageNet->Scenes", 64.5, -3.3, 62.5),
    ("Places365->VOC", 70.2, -1.4, 67.1),
]
for pair, lwf, delta, expn in rows:
    feat = lwf + delta  # feature-extraction absolute new-task score
    print(f"{pair}: feat.extr.={feat:.1f} expansion={expn:.1f} "
          f"diff={expn - feat:+.1f}")
print("Places365->VOC: expansion 67.1 vs feat.extr. 68.8 = -1.7 mAP.")
print("Old task identical on Places365->VOC: both 51.7% (Tables 1a/2a).")
print("Section 4.2 (p.9) claims expansion beats feat.extr. unqualifiedly.")
