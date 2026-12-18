import json

paper = open("parsed/paper.md", encoding="utf-8").read()

def anchor(quote, location, kind):
    assert quote in paper, f"QUOTE NOT FOUND: {quote[:80]!r}"
    return {"exact_quote": quote, "location": location, "source_kind": kind, "file_path": "parsed/paper.md"}

scaling_anchors = [
    anchor(
        "When the number of classes increases from 100 to 1000, both iCaRL \\cite{rebuffi2016icarl} and EEIL\\cite{Castro_2018_ECCV} have more degradation.",
        "Introduction",
        "text",
    ),
    anchor(
        "The degradation is the gap between the accuracy of the final incremental step and the accuracy of a non-incremental classifier, which is trained using all data.",
        "Introduction, degradation figure caption",
        "footnote",
    ),
    anchor(
        "Although iCaRL has similar relative degratation with our method (increase by 50% from ImageNet-100 to ImageNet-1000), it performs poorly across the scales.",
        "Introduction, degradation figure caption",
        "footnote",
    ),
    anchor(
        "Compared with EEIL \\cite{Castro_2018_ECCV} and iCaRL \\cite{rebuffi2016icarl}, which have more performance degradation from the small scale to large scale, our BiC method is much more consistent.",
        "Comparison between Different Scales",
        "text",
    ),
    anchor(
        "The Upper Bound result, shown in the last step, is obtained by training a non-incremental model using all training samples from all classes.",
        "Comparison between Different Scales, ImageNet figure caption",
        "text",
    ),
    anchor(
        "| BiC(Ours) | {94.1} | {92.5} | 89.6 | 89.1 | 85.7 | 83.2 | 80.2 | 77.5 | 75.0 | 73.2 |",
        "Table 1, BiC row",
        "table",
    ),
]

balance_anchors = [
    anchor(
        "For our BiC method, the ratio of train/validation split on the exemplars is 9:1 for CIFAR-100 and ImageNet-1000.",
        "Datasets",
        "text",
    ),
    anchor(
        "Note that $val_{old}$ and $val_{new}$ are balanced, having the same number of samples per class.",
        "Ablation Study, The Split of Validation Set",
        "text",
    ),
    anchor(
        "We change the split ratio to 4:1 on Celeb-10000, allowing at least one validation image kept per person.",
        "Datasets",
        "text",
    ),
    anchor(
        "The stored exemplars from the old classes are split into a training subset (referred to $train_{old}$) and a validation subset (referred to $val_{old}$). The samples for the new classes are also split into a training subset (referred to $train_{new}$) and a validation subset (referred to $val_{new}$).",
        "Validation Set",
        "text",
    ),
    anchor(
        "As the portion for the validation set increases, the performance drops consistently due to the lack of exemplars (from the old classes) to train the feature layers.",
        "Ablation Study, The Split of Validation Set",
        "text",
    ),
    anchor(
        "iCaRL \\cite{rebuffi2016icarl}, EEIL \\cite{Castro_2018_ECCV} and our BiC method use the same amount of exemplars from the old classes.",
        "Table 1 caption",
        "table",
    ),
]

submission = {
    "challenged_responses": [
        {
            "ticket_id": "tkt_afbb20b787f9",
            "decision": "DEFENDED",
            "rationale": (
                "Concede the Meta-Reviewer's level definition and absolute-points ordering: shortfalls widen by 5.5 points "
                "for BiC versus 14.1 for iCaRL and 22.1 for EEIL, and the caption discloses iCaRL's relative widening. "
                "That concession does not settle the narrower headline. Defining a shortfall level as a gap fixes neither "
                "the growth functional form nor the ordering rule; the manuscript itself quantifies growth relatively in "
                "the caption (increase by 50%), and on that author-invoked relative rule the ordering flips against iCaRL: "
                "multiplicative ratios are 1.52 for BiC (16.0/10.5, +52.4%) versus 1.45 for iCaRL (45.2/31.1, +45.3%). "
                "The caption rescues consistency only by substituting a level criterion (performs poorly across the "
                "scales) for a growth criterion, while the Introduction body asserts rivals have more degradation without "
                "qualifying the functional form. Separately, the upper-bound marker and ImageNet-100 finals remain "
                "figure-only: the new script confirms the tabulated 1000-class shortfalls jointly imply a shared 89.2 "
                "bound (73.2+16.0 = 52.0+37.2 = 44.0+45.2), yet no tabulated 100-class finals or bound exist to audit "
                "10.5, 15.1 and 31.1. Minor yardstick-dependent wording and reporting gap; the absolute-points advantage stands."
            ),
            "anchors": scaling_anchors,
            "verification_command": {
                "command": "/home/epsilon/Desktop/auto-peer-review/.venv/bin/python verify_r3_scaling.py",
                "working_subdir": "analysis",
                "expected_exit_code": 0,
                "observed_summary": (
                    "BiC: absolute growth = 5.5 points; relative growth = 52.4%; ratio = 1.52. "
                    "EEIL: absolute growth = 22.1 points; relative growth = 146.4%; ratio = 2.46. "
                    "iCaRL: absolute growth = 14.1 points; relative growth = 45.3%; ratio = 1.45. "
                    "Implied ImageNet-1000 upper bound = 89.2 from all three methods. "
                    "Absolute ordering BiC < iCaRL < EEIL, but relative ordering iCaRL (+45.3%) < BiC (+52.4%) reverses BiC vs iCaRL. "
                    "No ImageNet-100 finals or upper bound are tabulated."
                ),
            },
        },
        {
            "ticket_id": "tkt_c1b67396452b",
            "decision": "WITHDRAWN",
            "rationale": (
                "Withdrawn because the Meta-Reviewer's anchors genuinely invalidate the impossibility framing. The 9:1 ratio "
                "is explicitly scoped to the exemplars (split on the exemplars), while balanced validation is stated as a "
                "matching rule (same number of samples per class); nothing requires val_new to be a proportional 10% or 20% "
                "slice of all new-class images, an assumption imported in R1. Matching is feasible: final-step targets are "
                "about 2.22 held-out images per ImageNet-1000 class and 1.11 per Celeb-10000 class, against roughly 1,281 "
                "training images per new ImageNet class and 29.3 per Celeb class, so val_new can be down-sampled to the "
                "val_old count (see verification script); the Celeb text even states the at-least-one-validation-image-per-person "
                "integer intention. The stage-1 reserve (18,000 of 20,000 and 40,000 of 50,000 stored exemplars used) follows "
                "from that disclosed split, is analysed openly as a training-data tradeoff in the ablation, leaves the total "
                "stored pool matched as captioned, and disadvantages BiC rather than inflating its scores. Unstated rounding "
                "or down-sampling detail is ordinary underspecification, not the claimed inability to reproduce balanced validation."
            ),
            "anchors": balance_anchors,
            "verification_command": {
                "command": "/home/epsilon/Desktop/auto-peer-review/.venv/bin/python verify_r3_balance.py",
                "working_subdir": "analysis",
                "expected_exit_code": 0,
                "observed_summary": (
                    "ImageNet-1000 final step: val_old target per class = 2.22; training images per new class = 1281.17 (576.5x target); "
                    "stage-1 exemplars used = 18000 of 20000. Celeb-10000 final step: val_old target per class = 1.11; "
                    "training images per new class (average) = 29.31 (26.4x target); stage-1 exemplars used = 40000 of 50000. "
                    "Balanced val_new is implementable by matching the val_old per-class count."
                ),
            },
        },
    ],
    "meta_ticket_decisions": [],
}

out = "analysis/pkt_84e691d97b76_submission.json"
with open(out, "w", encoding="utf-8") as f:
    json.dump(submission, f, indent=2, ensure_ascii=False)
print(f"Wrote {out}")
