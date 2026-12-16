"""Section 4.1 claim vs. Tables 1(a)-(c) p.7 and 2(b) p.9 (new task)."""
# Fine-tuning minus LwF on the new task (Table 1); negative = LwF wins
alex_val = {  # Table 1(a), AlexNet validation
    "ImageNet->VOC": -0.3, "ImageNet->CUB": -0.7,
    "ImageNet->Scenes": -0.8, "Places365->VOC": 0.1,
    "Places365->CUB": 1.0, "Places365->Scenes": -1.7,
    "ImageNet->MNIST": 0.0,
}
extra = {  # Table 1(b) test; Table 1(c) VGGnet
    "Places365->VOC test": 0.1,
    "VGG ImageNet->CUB": 0.6, "VGG ImageNet->Scenes": -0.3,
}
all_d = {**alex_val, **extra}
wins = sum(v < 0 for v in all_d.values())   # LwF higher
losses = sum(v > 0 for v in all_d.values())  # fine-tuning higher
ties = sum(v == 0 for v in all_d.values())
print(f"AlexNet val: LwF wins {sum(v<0 for v in alex_val.values())}/7")
print("AlexNet non-wins: Places365->VOC +0.1, Places365->CUB +1.0, "
      "MNIST 0.0")
print(f"All 10 evaluations: LwF {wins}/10 wins, {losses}/10 losses, "
      f"{ties}/10 tie")
print("Table 2(b) p.9 corroborates Places365->VOC: 70.3 vs 70.2.")
print("Section 4.1 (p.6-7) names only MNIST and Places365->CUB as exceptions.")
