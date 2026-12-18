import json, pathlib
root = pathlib.Path('/tmp/apr-swarm-work/paper_8e5dabb05d6f/data/papers/arxiv_1812_06499_e4dc785bec')
out = root / 'analysis/pkt_074bd35c0a54_submission.json'

script_a = """# Numbers hardcoded from the classification table (Table 5), CoNSeP DIST row:
# detection score Fd = 0.712, epithelial score = 0.617, miscellaneous score = 0.000.
# Values are reported to three decimal places, so rounding intervals are used.
Fd_low = 0.712 - 0.0005
Fc_epithelial_low = 0.617 - 0.0005
reported_misc_max = 0.000 + 0.0005

# Normalise the total number of correctly detected nuclei to 1.
# Ac + Bc = that total, where Ac is correctly classified and Bc is incorrectly classified.
# Total detection errors follow from Fd = 2 / (2 + total detection errors).
total_detection_errors_max = 2 / Fd_low - 2

# Under the printed definition, TPc + TNc = Ac and FPc + FNc = Bc for every type.
# With weights 2, 2, 1, 1 the epithelial denominator is at least 2,
# so Ac is at least the (rounded-down) epithelial score.
Ac_low = Fc_epithelial_low

# Per-type detection errors are part of the total detection errors, so the
# miscellaneous denominator is at most 2 + total_detection_errors_max.
misc_low = 2 * Ac_low / (2 + total_detection_errors_max)

print(f"minimum miscellaneous score under printed definition: {misc_low:.4f}")
print(f"maximum reported miscellaneous score after rounding: {reported_misc_max:.4f}")
print(f"lower bound exceeds reported maximum: {misc_low > reported_misc_max}")
"""

script_b = """# Hardcoded CRCHisto epithelial scores from Table 5.
scores = {
    "SC-CNN": 0.246,
    "DIST": 0.464,
    "Micro-Net": 0.422,
    "Mask-RCNN": 0.503,
    "HoVer-Net": 0.486,
}
best_method = max(scores, key=scores.get)
print(f"best CRCHisto epithelial score: {best_method} {scores[best_method]:.3f}")
print(f"HoVer-Net CRCHisto epithelial score: {scores['HoVer-Net']:.3f}")
print(f"gap: {scores[best_method] - scores['HoVer-Net']:.3f}")
"""

script_c = """# Hardcoded image counts stated for CoNSeP in the text and in Table 2.
train_images = 26
test_images = 14
total_images_reported = 41
accounted = train_images + test_images
print(f"train + test = {accounted}")
print(f"reported total = {total_images_reported}")
print(f"unaccounted images = {total_images_reported - accounted}")
"""

stdout_a = """minimum miscellaneous score under printed definition: 0.4386
maximum reported miscellaneous score after rounding: 0.0005
lower bound exceeds reported maximum: True"""

stdout_b = """best CRCHisto epithelial score: Mask-RCNN 0.503
HoVer-Net CRCHisto epithelial score: 0.486
gap: 0.017"""

stdout_c = """train + test = 40
reported total = 41
unaccounted images = 1"""

data = {
  "new_tickets": [
    {
      "violation_type": "math_derivation_error",
      "severity": "high",
      "title": "Printed per-class classification formula contradicts the reported classification scores",
      "summary": "The methods section defines each per-type classification score so that its numerator adds correctly classified nuclei of that type and correctly classified nuclei of all other types, and its denominator adds all incorrectly classified nuclei. In plain terms, that numerator counts every correctly classified nucleus regardless of type, so a rare type would receive credit for getting common types right and its score could not fall to zero while other types are classified well. Yet the classification table reports 0.000 for DIST on miscellaneous nuclei on CoNSeP, alongside 0.617 for epithelial nuclei and a detection score of 0.712 for DIST. A conservative calculation from those reported numbers gives a minimum miscellaneous score of 0.4386 under the printed definition, not 0.000. The table must therefore have been produced with a different calculation from the one printed, or the printed definitions are wrong; readers cannot reproduce the per-class scores in Table 5 from the stated formula, and the miscellaneous-class comparison cannot be interpreted using that formula.",
      "headline": "The formula printed for classifying nuclei cannot give the scores shown in the results table.",
      "impact_tier": "major",
      "claim_ids": ["C3"],
      "direction": "weakens",
      "anchors": [
        {
          "exact_quote": r"correctly classified instances of type $t$ (TP$_c$), correctly classified instances of types other than type $t$ (TN$_c$), incorrectly classified instances of type $t$ (FP$_c$) and incorrectly classified instances of types other than type $t$ (FN$_c$)",
          "location": "Nuclear Classification Evaluation section, definition of the per-type score",
          "source_kind": "text"
        },
        {
          "exact_quote": r"where we use $\alpha_0=\alpha_1=2$ and $\alpha_2=\alpha_3=1$ to give more emphasis to nuclear type classification.",
          "location": "Nuclear Classification Evaluation section, weights in the per-type score",
          "source_kind": "text"
        },
        {
          "exact_quote": r"| DIST \cite{naylor2018segmentation} | 0.372 | 0.712 | 0.617 | 0.534 | 0.505 | 0.000 | 0.616 | 0.464 | 0.514 | 0.275 | 0.000 |",
          "location": "Table 5, DIST row (CoNSeP detection, epithelial and miscellaneous scores)",
          "source_kind": "table"
        },
        {
          "exact_quote": r"F$_c^e$, F$_c^i$, F$_c^s$ and F$_c^m$ denote the F$_1$ classification score for the epithelial, inflammatory, spindle-shaped and miscellaneous classes respectively.",
          "location": "Table 5 caption",
          "source_kind": "table"
        }
      ],
      "math_or_logic_trace": "Let Ac be all correctly classified correctly-detected nuclei and Bc all incorrectly classified correctly-detected nuclei, so Ac+Bc is the total number of correctly detected nuclei. Under the printed definitions, for any type t, TPc+TNc is the correctly classified nuclei of type t plus the correctly classified nuclei of other types, i.e. Ac, and FPc+FNc is the incorrectly classified nuclei of type t plus those of other types, i.e. Bc. With the printed weights (2,2,1,1) the per-type score is therefore 2*Ac / (2*Ac+2*Bc+FPd_t+FNd_t) = 2*Ac / (2*(Ac+Bc)+FPd_t+FNd_t); only the per-type detection-error terms can differ by type. For DIST on CoNSeP, Table 5 reports detection score 0.712, epithelial score 0.617 and miscellaneous score 0.000. Normalising correctly detected nuclei to 1, the detection score implies total FPd+FNd is at most 2/0.7115-2 = 0.8110 after allowing for rounding. The epithelial denominator is at least 2, so Ac is at least 0.6165. Per-type detection errors are subsets of the total detection errors, so the miscellaneous denominator is at most 2.8110 and the miscellaneous score under the printed definition is at least 2*0.6165/2.8110 = 0.4386, far above the largest value (0.0005) that rounds to the reported 0.000. The printed formula and definitions therefore cannot have produced the reported per-class scores.",
      "verification_script": script_a,
      "verification_stdout": stdout_a,
      "related_flag_ids": []
    },
    {
      "violation_type": "other",
      "severity": "medium",
      "title": "Statement of best epithelial score does not hold on CRCHisto",
      "summary": "After presenting results for both CoNSeP and CRCHisto, the text states that HoVer-Net achieves the best epithelial, inflammatory and spindle scores compared with the other methods. That is true on CoNSeP, where its epithelial score is 0.635, but it is not true on CRCHisto: Mask-RCNN scores 0.503 for epithelial nuclei on CRCHisto, above HoVer-Net at 0.486, a gap of 0.017. HoVer-Net remains best on the other reported CRCHisto columns (detection, inflammatory, spindle-shaped and miscellaneous), so this is a localized overstatement rather than a reversal of the overall ranking.",
      "headline": "On one classification test set, another method beats HoVer-Net for epithelial nuclei, despite a blanket claim to the contrary.",
      "impact_tier": "minor",
      "claim_ids": ["C3"],
      "direction": "weakens",
      "anchors": [
        {
          "exact_quote": r"Furthermore, compared to other methods, our approach achieves the best F$_1$ score for epithelial, inflammatory and spindle classes.",
          "location": "Comparative Analysis of Classification Methods section",
          "source_kind": "text"
        },
        {
          "exact_quote": r"| Mask-RCNN \cite{mrcnn} | 0.450 | 0.692 | 0.595 | 0.590 | 0.520 | 0.098 | 0.639 | 0.503 | 0.537 | 0.294 | 0.077 |",
          "location": "Table 5, Mask-RCNN row (CRCHisto epithelial score 0.503)",
          "source_kind": "table"
        },
        {
          "exact_quote": r"| HoVer-Net | 0.516 | 0.748 | 0.635 | 0.631 | 0.566 | 0.426 | 0.688 | 0.486 | 0.573 | 0.302 | 0.178 |",
          "location": "Table 5, HoVer-Net row (CRCHisto epithelial score 0.486)",
          "source_kind": "table"
        },
        {
          "exact_quote": r"F$_c^e$, F$_c^i$, F$_c^s$ and F$_c^m$ denote the F$_1$ classification score for the epithelial, inflammatory, spindle-shaped and miscellaneous classes respectively.",
          "location": "Table 5 caption",
          "source_kind": "table"
        }
      ],
      "math_or_logic_trace": "CRCHisto epithelial scores in Table 5 are SC-CNN 0.246, DIST 0.464, Micro-Net 0.422, Mask-RCNN 0.503 and HoVer-Net 0.486. The maximum is therefore Mask-RCNN at 0.503, which exceeds HoVer-Net by 0.503-0.486 = 0.017. The unqualified best-epithelial statement is false for CRCHisto, even though HoVer-Net is best for epithelial nuclei on CoNSeP (0.635).",
      "verification_script": script_b,
      "verification_stdout": stdout_b,
      "related_flag_ids": []
    },
    {
      "violation_type": "sample_size_drift",
      "severity": "low",
      "title": "CoNSeP train and test counts add to one fewer image than the stated dataset total",
      "summary": "CoNSeP is described as consisting of 41 image tiles and Table 2 lists 41 CoNSeP images, but the experimental setup states a training set of 26 images and a test set of 14 images, which together make only 40 images. One image is therefore unaccounted for in the reported split, with no explanation of an exclusion or a separate validation use. The stated dataset total and the stated split cannot both be correct as printed.",
      "headline": "One of the 41 CoNSeP images is not accounted for in the reported training and test split.",
      "impact_tier": "minor",
      "claim_ids": ["C2", "C3"],
      "direction": "weakens",
      "anchors": [
        {
          "exact_quote": "consisting of 41 H&E stained image tiles",
          "location": "Datasets section, CoNSeP description",
          "source_kind": "text"
        },
        {
          "exact_quote": "For CoNSeP, we devise a suitable train and test set that contains 26 and 14 images respectively.",
          "location": "Comparative Analysis of Segmentation Methods section, experimental setting",
          "source_kind": "text"
        },
        {
          "exact_quote": "| Number of Images | 41 | 30 | 15 | 32 | 50 | 100 |",
          "location": "Table 2, Number of Images row (CoNSeP is the first data column, 41)",
          "source_kind": "table"
        }
      ],
      "math_or_logic_trace": "The reported split sums to 26 + 14 = 40 images. The reported CoNSeP total is 41 images. The difference is 41 - 40 = 1 unaccounted image (about 2.4% of 41).",
      "verification_script": script_c,
      "verification_stdout": stdout_c,
      "related_flag_ids": []
    }
  ],
  "checks_performed": [
    "Recomputed DQ x SQ against reported PQ for all 24 method-by-dataset cells in Table 4 (generalisation study); differences up to about 0.014 are consistent with the stated per-image averaging of each metric separately, so no arithmetic ticket was opened for Table 4 products, and HoVer-Net was verified as highest PQ on Combined CPM (0.606), TNBC (0.578) and All CoNSeP (0.408).",
    "Checked Table 4 ranking claims against the text: SegNet+WS DICE exceeds HoVer-Net on TNBC (0.758 vs 0.749) and All CoNSeP (0.681 vs 0.664) as the text itself states, while HoVer-Net remains highest on PQ in all three generalisation tests, so no generalisation-ranking ticket was opened.",
    "Checked every Table 5 column ranking for CoNSeP and CRCHisto; verified HoVer-Net is best in all six CoNSeP columns and in CRCHisto detection, inflammatory, spindle-shaped and miscellaneous columns, and cross-checked that the HoVer-Net rows in Table 5 and the classification-branch ablation table agree (CoNSeP PQ 0.516, detection 0.748; CRCHisto detection 0.688).",
    "Derived the printed per-type classification formula from its stated TPc, TNc, FPc and FNc definitions and weights, and tested it against the DIST CoNSeP scores in Table 5 with explicit rounding intervals; the resulting lower bound contradicts the reported 0.000 miscellaneous score.",
    "Checked the CRCHisto non-exhaustive labelling adjustment: Table 2 gives 29,756 total and 22,444 labelled nuclei, i.e. 7,312 unlabelled, and examined the stated subtraction from the misclassified sets; no standalone numeric contradiction could be proved from the reported numbers alone, so no ticket was opened on that adjustment beyond the formula ticket.",
    "Checked split arithmetic across datasets: Kumar training 16 plus test 14 equals the Table 2 total of 30, whereas CoNSeP training 26 plus test 14 equals 40 against a stated total of 41 in both the text and Table 2.",
    "Reviewed forensics.json (no deterministic flags) and confirmed there are no replication files to audit in this workspace."
  ]
}

out.write_text(json.dumps(data, indent=2))
print(f"wrote {out}")
