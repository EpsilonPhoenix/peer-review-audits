"""Verify Section 4.1 new-task claims against Table 1(a)-(c) and Table 2(b)."""
import json
from pathlib import Path

root = Path(__file__).resolve().parent.parent
t3 = json.loads((root / "parsed/tables/table_3.json").read_text())
t5 = json.loads((root / "parsed/tables/table_5.json").read_text())

# Table 1(a): AlexNet validation (LwF absolute, Fine-tuning relative to LwF)
t1a = {
    "ImageNet->VOC":     {"lwf_new": 76.1, "ft_delta_new": -0.3},
    "ImageNet->CUB":     {"lwf_new": 57.7, "ft_delta_new": -0.7},
    "ImageNet->Scenes":  {"lwf_new": 64.5, "ft_delta_new": -0.8},
    "Places365->VOC":    {"lwf_new": 70.2, "ft_delta_new": +0.1},
    "Places365->CUB":    {"lwf_new": 34.8, "ft_delta_new": +1.0},
    "Places365->Scenes": {"lwf_new": 75.2, "ft_delta_new": -1.7},
    "ImageNet->MNIST":   {"lwf_new": 99.3, "ft_delta_new":  0.0},
}

# Table 1(b): Places365->VOC test set
t1b = {"Places365->VOC (test)": {"lwf_new": 73.7, "ft_delta_new": +0.1}}

# Table 1(c): VGGnet
t1c = {
    "VGG ImageNet->CUB":    {"lwf_new": 72.5, "ft_delta_new": +0.6},
    "VGG ImageNet->Scenes": {"lwf_new": 74.9, "ft_delta_new": -0.3},
}

# Cross-check Places365->VOC absolute values in Table 2(b)
assert "70.2\n70.3\n69.5" in t5["raw_text"], "Expected Table 2(b) Places365->VOC new values (70.2 LwF, 70.3 fine-tuning)"
assert "-2.2 0.1" in t3["raw_text"], "Expected Table 1(a) Places365->VOC Fine-tuning (-2.2 old, 0.1 new)"
assert "-2.1\n1.3 | 0.1" in t3["raw_text"], "Expected Table 1(b) Places365->VOC test Fine-tuning (-2.1 old, 0.1 new)"
assert "-9.9\n0.3 | 0.6" in t3["raw_text"], "Expected Table 1(c) VGG ImageNet->CUB Fine-tuning (-9.9 old, 0.6 new)"

t1a_wins = [k for k, v in t1a.items() if v["ft_delta_new"] < 0]
t1a_non_wins = [(k, v["ft_delta_new"]) for k, v in t1a.items() if v["ft_delta_new"] >= 0]

all_evals = {**t1a, **t1b, **t1c}
all_wins = [k for k, v in all_evals.items() if v["ft_delta_new"] < 0]
all_losses = [(k, v["ft_delta_new"]) for k, v in all_evals.items() if v["ft_delta_new"] > 0]
all_ties = [(k, v["ft_delta_new"]) for k, v in all_evals.items() if v["ft_delta_new"] == 0]

print(f"Table 1(a) AlexNet val: LwF beats Fine-tuning on {len(t1a_wins)}/{len(t1a)} pairs; non-wins: {t1a_non_wins}")
print(f"Table 1(b) AlexNet test (Places365->VOC): Fine-tuning beats LwF by +0.1 (73.8 vs 73.7)")
print(f"Table 1(c) VGGnet: Fine-tuning beats LwF on ImageNet->CUB by +0.6 (73.1 vs 72.5); LwF wins ImageNet->Scenes by 0.3")
print(f"Overall Table 1(a)-(c): LwF wins {len(all_wins)}/10, Fine-tuning wins {len(all_losses)}/10 {all_losses}, ties {len(all_ties)}/10 {all_ties}")
assert len(t1a_wins) == 4
assert ("Places365->VOC", 0.1) in t1a_non_wins
assert len(all_wins) == 5 and len(all_losses) == 4 and len(all_ties) == 1
