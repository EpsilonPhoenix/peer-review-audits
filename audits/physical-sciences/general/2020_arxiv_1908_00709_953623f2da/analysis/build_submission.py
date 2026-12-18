import json, pathlib
base = pathlib.Path("analysis/scripts")
def script(name):
    return base.joinpath(name).read_text().strip("\n")
def stdout_of(name):
    import subprocess
    return subprocess.check_output(["python3", str(base/name)], text=True).rstrip("\n")

tickets = []

tickets.append({
    "violation_type": "citation_misrepresentation",
    "severity": "high",
    "title": "Table 3 credits the wrong sharpDARTS row and hides AutoAugment and Cutout behind its top accuracy",
    "headline": "The highest accuracy in the table comes from a different method than the one named, with extra training tricks hidden",
    "impact_tier": "major",
    "claim_ids": ["C2"],
    "direction": "weakens",
    "summary": (
        "Table 3 lists 'sharpDARTS' at 98.07% accuracy, 3.6 million parameters and 0.8 GPU days, with no '+c/o' marker, "
        "and the text presents gradient-based methods achieving state-of-the-art results as a main takeaway. In the original "
        "paper, the 3.6M-parameter / 0.8-GPU-day row is a different method, SharpSepConvDARTS. Its 98.07% figure is 100 minus "
        "the best single run's 1.93% validation error; the reported mean is 1.98 +/- 0.07% error (98.02%). That best result "
        "also used AutoAugment (a searched image-augmentation policy) on top of Cutout, with a 2,000-epoch training schedule. "
        "Without AutoAugment the same 3.6M / 0.8-day method is 97.55%, and the method actually named sharpDARTS is 97.03% "
        "without AutoAugment (1.98M parameters, 1.8 GPU days). The survey therefore credits the wrong row, uses a best single "
        "run rather than the reported mean, and hides the extra training tricks behind the table's highest accuracy."
    ),
    "anchors": [
        {"exact_quote": "| sharpDARTS \\cite{sharpdarts} | ArXiv19 | 3.6 | 98.07 | 0.8 | 1 2080Ti |  |", "location": "Table 3, sharpDARTS row", "source_kind": "table", "file_path": "parsed/paper.md"},
        {"exact_quote": "We also observe that gradient descent-based architecture optimization methods can substantially reduce the computational resource consumption for searching, and achieve SOTA results.", "location": "NAS Performance Comparison", "source_kind": "text", "file_path": "parsed/paper.md"},
        {"exact_quote": "``c/o'' indicates the use of Cutout \\cite{cutout}.", "location": "Table 3 caption", "source_kind": "table", "file_path": "parsed/paper.md"},
    ],
    "math_or_logic_trace": (
        "Survey row (3.6M, 98.07%, 0.8 days) matches original SharpSepConvDARTS row (3.6M, 0.8 days), not original sharpDARTS "
        "row (1.98M, 1.8 days). 100-1.93=98.07 is the best single SharpSepConvDARTS run; mean is 100-1.98=98.02. "
        "Comparable no-AutoAugment SharpSepConvDARTS error 2.45 gives 97.55, so survey overstates by 98.07-97.55=0.52 points. "
        "Original caption states AutoAugment rows use 2,000 epochs, non-AutoAugment rows use 1,000 epochs to match past work, "
        "and all algorithms use Cutout except ProgressiveNAS; survey row has no '+c/o' marker and no AutoAugment note."
    ),
    "verification_script": script("t1_sharpdarts.py"),
    "verification_stdout": stdout_of("t1_sharpdarts.py"),
    "related_flag_ids": [],
})

tickets.append({
    "violation_type": "citation_misrepresentation",
    "severity": "high",
    "title": "RandomNAS is said to outperform ENAS and DARTS, but the cited study and Table 3 show comparability at higher total cost",
    "headline": "Random search is presented as beating DARTS, but its own numbers show DARTS ahead and the true cost is nearly double",
    "impact_tier": "major",
    "claim_ids": ["C3", "C5"],
    "direction": "weakens",
    "summary": (
        "The text says random search with shared weights could outperform ENAS and DARTS. Table 3 itself lists RandomNAS at "
        "97.15% versus DARTS (second order) with Cutout at 97.23% (DARTS ahead by 0.08 points, about 8 images in a 10,000-image "
        "test set) and ENAS+micro with Cutout at 97.11% (ahead by only 0.04 points, about 4 images). The original RandomNAS "
        "paper calls its average result, 2.85 +/- 0.08% error (97.15%), comparable to DARTS and SNAS, not better; DARTS's "
        "average error there is 2.76 +/- 0.09%. The survey also reports only the 2.7 GPU-day stage-1 cost and no Cutout marker, "
        "whereas the original Table 1 says all methods were trained with Cutout and gives RandomNAS a 9.7 GPU-day total "
        "(P100) versus 5.0 for DARTS. The early-stopping claim likewise uses the original's best seed (2.85% error) while its "
        "average is 3.03 +/- 0.13% error (96.97%), below ENAS's best 97.11%."
    ),
    "anchors": [
        {"exact_quote": "The authors in \\cite{nas_random} demonstrated that RS with weight-sharing could outperform a series of powerful methods, such as ENAS \\cite{enas} and DARTS \\cite{darts_liu18}.", "location": "NAS Performance Comparison", "source_kind": "text", "file_path": "parsed/paper.md"},
        {"exact_quote": "| RandomNAS \\cite{nas_random} | UAI19 | 4.3 | 97.15 | 2.7 | - |  |", "location": "Table 3, RandomNAS row", "source_kind": "table", "file_path": "parsed/paper.md"},
        {"exact_quote": "| DARTS(second order)+c/o\\cite{darts_liu18} | ICLR19 | 3.3 | 97.23 | 4 | 4 1080Ti |  |", "location": "Table 3, DARTS (second order) row", "source_kind": "table", "file_path": "parsed/paper.md"},
        {"exact_quote": "Specifically, RS with an early-stopping strategy performs as well as ENAS \\cite{enas}, which is an RL-based leading NAS method.", "location": "Model Generation, Grid and Random Search", "source_kind": "text", "file_path": "parsed/paper.md"},
    ],
    "math_or_logic_trace": (
        "97.15-97.23=-0.08 points versus DARTS and 97.15-97.11=+0.04 versus ENAS in Table 3 itself; on 10,000 test images "
        "these are 8 and 4 images. Original averages: RandomNAS 100-2.85=97.15, DARTS 100-2.76=97.24, ENAS best 100-2.89=97.11, "
        "with reported spreads +/-0.08 to +/-0.14, so 'outperform DARTS' is unsupported. Cost: survey 2.7 is original stage-1; "
        "original total is 9.7, ratio 9.7/2.7=3.59x survey cost and 9.7/5.0=1.94x DARTS total in same original table. "
        "Original caption: all methods trained with cutout, so missing '+c/o' hides a shared training trick. ASHA average "
        "100-3.03=96.97 versus ENAS best 97.11 shows early-stopping claim rests on best seed 2.85 error."
    ),
    "verification_script": script("t2_randomnas.py"),
    "verification_stdout": stdout_of("t2_randomnas.py"),
    "related_flag_ids": [],
})

tickets.append({
    "violation_type": "citation_misrepresentation",
    "severity": "high",
    "title": "Hierarchical-random row mixes the accuracy of a 7,000-sample search with the cost of a 200-sample search",
    "headline": "A random-search row mixes the accuracy of a large search with the much lower cost of a small one",
    "impact_tier": "major",
    "claim_ids": ["C3"],
    "direction": "weakens",
    "summary": (
        "Table 3 pairs Hierarchical-random at 96.09% accuracy with only 8 GPU days on 200 GPUs, next to Hierarchical-EAS at "
        "96.25% and 300 GPU days, implying random search is 37.5 times cheaper for only 0.16 points less accuracy. In the "
        "original Liu et al. study, random search over 200 designs gives 95.96% (4.04% error) and costs 200 GPU-hours, about "
        "8.3 GPU days. Random search over 7,000 designs gives the survey's 96.09% (3.91% error) but costs about 7,000 "
        "GPU-hours, or 291.7 GPU days, essentially the same as evolution over 7,000 designs (96.25%, 300 GPU days). The "
        "survey row therefore takes its accuracy from the large random search and its cost from the small one."
    ),
    "anchors": [
        {"exact_quote": "| Hierarchical-random \\cite{liu_hierarchical_2018} | ICLR18 | 15.7 | 96.09 | 8 | 200 |  |", "location": "Table 3, Hierarchical-random row", "source_kind": "table", "file_path": "parsed/paper.md"},
        {"exact_quote": "| Hierarchical-EAS \\cite{liu_hierarchical_2018} | ICLR18 | 15.7 | 96.25 | 300 | 200 |  |", "location": "Table 3, Hierarchical-EAS row", "source_kind": "table", "file_path": "parsed/paper.md"},
    ],
    "math_or_logic_trace": (
        "Original errors: 200-sample random 4.04 gives 95.96%; 7,000-sample random 3.91 gives 96.09% (survey accuracy); "
        "evolution 3.75 gives 96.25% (survey). Original text: one design fitness evaluation takes 1 GPU-hour on one P100. "
        "Costs: 200x1/24=8.33 GPU days (survey cost 8); 7000x1/24=291.67 GPU days; evolution 200 GPUs x 1.5 days =300. "
        "Survey ratio 300/8=37.5x mixes runs; comparable 7,000-design ratio is 300/291.67=1.03x."
    ),
    "verification_script": script("t3_hierarchical.py"),
    "verification_stdout": stdout_of("t3_hierarchical.py"),
    "related_flag_ids": [],
})

tickets.append({
    "violation_type": "table_arithmetic_error",
    "severity": "medium",
    "title": "RENASNet accuracy in Table 3 is six points below the cited paper's result",
    "headline": "One method's accuracy is understated by six points, making a strong result look like the worst in the table",
    "impact_tier": "minor",
    "claim_ids": ["C2"],
    "direction": "weakens",
    "summary": (
        "Table 3 lists RENASNet with Cutout at 91.12% accuracy, 3.5 million parameters, 1.5 GPU days and 4 GPUs, making it "
        "the lowest accuracy in the whole CIFAR-10 table. In the original RENAS paper (CVPR 2019), the same row - "
        "RENASNet (6,32) with cutout, 4 GPUs, 1.5 days, 3.5M parameters - reports a 2.88 +/- 0.02% error rate, which is "
        "97.12% accuracy. Every other field matches the original, isolating the accuracy as a transcription/conversion "
        "error of exactly 6.00 points. This is a single hybrid-method row and does not overturn the survey's main "
        "cost-versus-accuracy trends, hence the minor tier, but it badly distorts that row."
    ),
    "anchors": [
        {"exact_quote": "| RENASNet+c/o\\cite{reinf_evolv} | CVPR19 | 3.5 | 91.12 | 1.5 | 4 | EA+RL |", "location": "Table 3, RENASNet row", "source_kind": "table", "file_path": "parsed/paper.md"},
    ],
    "math_or_logic_trace": (
        "Original error 2.88% converts to accuracy 100-2.88=97.12%. Survey prints 91.12%. Difference 97.12-91.12=6.00 "
        "points. Params (3.5M), GPU days (1.5), GPU count (4) and Cutout marker all match the original row, so the error "
        "is isolated to the converted accuracy figure."
    ),
    "verification_script": script("t4_renas.py"),
    "verification_stdout": stdout_of("t4_renas.py"),
    "related_flag_ids": [],
})

tickets.append({
    "violation_type": "other",
    "severity": "medium",
    "title": "GPU Days does not adjust for GPU type, so exact efficiency ratios in Table 3 mix algorithm and hardware progress",
    "headline": "The cost comparison treats a day on very different graphics cards as if it were the same amount of work",
    "impact_tier": "minor",
    "claim_ids": ["C2", "C5"],
    "direction": "weakens",
    "summary": (
        "The survey defines GPU Days as number of GPUs multiplied by days spent searching, and says it uses this measure "
        "because GPU numbers and types vary across studies. Multiplying by the count does not adjust for type: Table 3 "
        "mixes K40, P100, 1080Ti, Titan, V100 and 2080Ti cards from different generations, and several rows give a GPU-days "
        "value but '-' instead of the card count/type. Comparing AmoebaNet-B's 3,150 K40-days with PC-DARTS's 0.1 "
        "1080Ti-days as a 31,500-fold gain therefore mixes search-algorithm progress with hardware progress. The survey's "
        "fairness caveat mentions training settings and Cutout, but not this hardware non-normalisation. The qualitative "
        "drop from thousands of GPU days to under one is too large to be explained by hardware alone, so this is minor "
        "rather than fatal, but exact ratios in Table 3 are not comparable as printed."
    ),
    "anchors": [
        {"exact_quote": "As the number and types of GPUs used vary for different studies, we use GPU Days to approximate the efficiency", "location": "NAS Performance Comparison, GPU Days definition", "source_kind": "text", "file_path": "parsed/paper.md"},
        {"exact_quote": "| AmoebaNet-B (N=6, F=128)+c/o \\cite{amoebanet} | AAAI19 | 34.9 | 97.87 | 3,150 | 450 K40 |  |", "location": "Table 3, AmoebaNet-B row", "source_kind": "table", "file_path": "parsed/paper.md"},
        {"exact_quote": "| PC-DARTS+c/o \\cite{xu2019pcdarts} | CVPR20 | 3.6 | 97.43 | 0.1 | 1 1080Ti |  |", "location": "Table 3, PC-DARTS row", "source_kind": "table", "file_path": "parsed/paper.md"},
        {"exact_quote": "| P-DARTS+c/o\\cite{pdarts} | ICCV19 | 3.4 | 97.50 | 0.3 | - |  |", "location": "Table 3, P-DARTS row", "source_kind": "table", "file_path": "parsed/paper.md"},
    ],
    "math_or_logic_trace": (
        "Definition GPU Days=N x D adjusts only for count N, not card type or speed. Hardcoded Table 3 rows contain 6 "
        "distinct card types (K40, P100, 1080Ti, Titan, V100, 2080Ti) in just 7 rows. Implied days D=GPUdays/N range "
        "from 7.0 (AmoebaNet-B) to 0.1 (PC-DARTS) across different hardware. Naive ratio 3150/0.1=31500 compares K40-days "
        "with 1080Ti-days with no type adjustment. Rows such as P-DARTS (0.3, '-') cannot even be hardware-identified "
        "from Table 3."
    ),
    "verification_script": script("t5_gpudays.py"),
    "verification_stdout": stdout_of("t5_gpudays.py"),
    "related_flag_ids": [],
})

submission = {
    "new_tickets": tickets,
    "checks_performed": [
        "Cross-checked the Table 3 sharpDARTS row (accuracy, parameters, GPU days, Cutout marker) against Table 2 and text of the original sharpDARTS paper; recomputed 100-error conversions for its AutoAugment and no-AutoAugment rows.",
        "Cross-checked the Table 3 RandomNAS, ENAS and DARTS rows against Table 1 of Li and Talwalkar's Random Search and Reproducibility paper, including average versus best-seed errors, stage-1 versus total GPU days, and its all-methods-trained-with-Cutout caption.",
        "Cross-checked Hierarchical-random and Hierarchical-EAS rows against Table 1 and search-time text of Liu et al.'s Hierarchical Representations paper; recomputed GPU-hour to GPU-day conversions for the 200-sample and 7,000-sample random searches.",
        "Cross-checked the RENASNet Table 3 row against Table 1 of the RENAS CVPR 2019 paper; recomputed accuracy as 100 minus reported error.",
        "Recomputed implied search days D = GPU Days / number of GPUs for representative Table 3 rows and counted distinct GPU types and rows with GPU-days but missing GPU count/type, to test the GPU Days efficiency definition.",
        "Checked the survey's qualitative early EA/RL versus later gradient-based cost ordering in Table 3 (thousands of GPU days versus under one GPU day at similar accuracy); this ordering survives the corrections above, so no critical ticket was opened for the main trend.",
        "Reviewed the deterministic forensics summary (0 flags); there were no flagged items to triage, and no replication files were present to audit.",
        "Verified every evidence anchor above is copied verbatim from the paper text or Table 3, and ran each standalone verification script locally to confirm its printed output.",
    ],
}

out = pathlib.Path("analysis/pkt_948bff1a5c29_submission.json")
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n")
print(f"wrote {out} with {len(tickets)} tickets")
