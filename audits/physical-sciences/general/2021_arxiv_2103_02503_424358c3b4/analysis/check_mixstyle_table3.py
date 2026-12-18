# Standalone check: Table 3 (Categorization of DG methods) gives opposite
# "Domain labels" marks for the same MixStyle reference.
# Numbers/rows below are hardcoded verbatim from Table 3 of the paper.
feature_based_row = {
    "row": "Feature-Based Augmentation",
    "domain_labels_mark": "\\cmark",  # requires domain labels
    "references": ["zhou2021mixstyle", "zhou2021mixstylenn", "mancini2020towards"],
}
rl_row = {
    "row": "Data augmentation (Reinforcement Learning section of Table 3)",
    "domain_labels_mark": "\\xmark",  # does not require domain labels
    "references": [
        "laskin2020reinforcement",
        "kostrikov2020image",
        "hansen2021generalization",
        "tobin2017domain",
        "lee2019network",
        "zhou2021mixstyle",
    ],
}

shared = sorted(set(feature_based_row["references"]) & set(rl_row["references"]))
print("Shared reference(s):", shared)
print("Feature-Based Augmentation mark:", feature_based_row["domain_labels_mark"])
print("RL Data augmentation mark:", rl_row["domain_labels_mark"])
conflict = (
    len(shared) == 1
    and shared[0] == "zhou2021mixstyle"
    and feature_based_row["domain_labels_mark"] != rl_row["domain_labels_mark"]
)
print("Opposite domain-label marks for same reference:", conflict)
assert conflict
