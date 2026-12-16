import json, pathlib, subprocess, sys

root = pathlib.Path("/tmp/apr-swarm-work/paper_7fd93867846a/data/papers/arxiv_2108_07258_37ba39c5f0")

def run_script(name):
    p = root / "analysis" / name
    code = p.read_text()
    out = subprocess.run([sys.executable, str(p)], capture_output=True, text=True, check=True)
    return code, out.stdout.strip()

def norm(s):
    return " ".join(s.split())

def check_anchor(quote, rel=None):
    if rel:
        txt = (root / rel).read_text()
    else:
        txt = (root / "parsed/paper.md").read_text() + "\n" + (root / "parsed/document.json").read_text()
    assert norm(quote) in norm(txt) or quote in txt, f"anchor not found: {quote[:120]} in {rel}"
    print("OK anchor:", quote[:80])

gpu_code, gpu_out = run_script("verify_gpu_memory.py")
c3_code, c3_out = run_script("verify_c3_universal.py")
clip_code, clip_out = run_script("verify_clip_resnet.py")

# verify anchors locally before writing
check_anchor("GPU throughput and memory have increased 10$\\times$ over the last four years")
check_anchor("memory capacity and peak device throughput of NVIDIA P100, V100, and A100 GPUs (shown in red) with time. The rate of growth (slope of each line) of state-of-the-art language models (roughly $10\\times$ a year) far exceeds the rate of increase in computational capacity of hardware (roughly $10\\times$ in four years)", "raw/latex/technology/systems.tex")
check_anchor("Homogenization provides powerful leverage but demands caution, as the defects of the foundation model are inherited by all the adapted models downstream.")
check_anchor("any flaws in the model are blindly inherited by all adapted models")
check_anchor("For example, a problematic model capable of generating toxic content might be tolerable")
check_anchor("if appropriate precautions are taken downstream.")
check_anchor("The extra application-specific logic is crucial for mitigating harms.")
check_anchor("have shown some success in mitigating harmful behavior", "raw/latex/technology/adaptation.tex")
check_anchor("AI is undergoing a paradigm shift with the rise of models (e.g., BERT, DALL-E, GPT-3) that are trained on broad data at scale and are adaptable to a wide range of downstream tasks.")
check_anchor("both CLIP and a standard ResNet50 obtain 76\\% accuracy on ImageNet, but CLIP achieves 6\\% higher accuracy on ImageNetV2 \\citep{recht2019doimagenet} and 35\\% higher accuracy on ImageNet Sketch~\\citep{radford2021learning}", "raw/latex/technology/robustness.tex")

submission = {
    "new_tickets": [
        {
            "violation_type": "impossible_statistic",
            "severity": "low",
            "title": "Tenfold GPU memory growth claim exceeds what the named P100, V100 and A100 chips deliver",
            "summary": "The Introduction lists faster hardware as one ingredient behind scale and states that graphics-processor throughput and memory each increased tenfold over the last four years. The Systems section figure that statement points to plots NVIDIA P100, V100 and A100 chips and says its memory sizes come from specification sheets. Those memory sizes are 16 GB for the P100 and 40 GB for the standard A100, a 2.5-fold rise, and at most 5-fold even using the later 80 GB A100 variant (6.67-fold only if every variant is mixed, including a 12 GB P100 variant). The tenfold-in-four-years figure in the Systems caption is framed for computational capacity, not memory, and throughput depends on which precision is counted, which the sentence does not state. Hardware did improve markedly, so the broader point that better hardware helped enable larger models survives, but the memory half of the joint tenfold claim is wrong as written.",
            "headline": "Chip memory did not jump tenfold in four years",
            "impact_tier": "minor",
            "claim_ids": ["C2"],
            "direction": "weakens",
            "anchors": [
                {
                    "exact_quote": "GPU throughput and memory have increased 10$\\times$ over the last four years",
                    "location": "Introduction - Emergence and homogenization",
                    "source_kind": "text"
                },
                {
                    "exact_quote": "memory capacity and peak device throughput of NVIDIA P100, V100, and A100 GPUs (shown in red) with time. The rate of growth (slope of each line) of state-of-the-art language models (roughly $10\\times$ a year) far exceeds the rate of increase in computational capacity of hardware (roughly $10\\times$ in four years)",
                    "location": "Technology - Systems, Figure 1 caption",
                    "source_kind": "text",
                    "file_path": "raw/latex/technology/systems.tex"
                }
            ],
            "math_or_logic_trace": "Claimed multiple = 10.0 for both throughput and memory. Spec-sheet memory ratios for the named generations are 40/16 = 2.5 (P100 to standard A100), 40/32 = 1.25 (larger V100 variant to standard A100), 80/16 = 5.0 for the most generous standard-variant mix, and 80/12 = 6.67 even mixing in the 12 GB PCIe P100 variant, all below 10. Like-for-like throughput also depends on precision: FP32 rises 19.5/10.6 = 1.84-fold and FP16 CUDA-core throughput rises 78/21.2 = 3.68-fold from P100 to A100, so reaching about tenfold throughput needs unstated tensor-core accounting, which in any case does not rescue the memory claim. Hence the joint sentence cannot hold as written. The standalone script hardcodes the spec-sheet numbers above, prints every ratio, and asserts the maximum is below 10.",
            "verification_script": gpu_code,
            "verification_stdout": gpu_out,
            "related_flag_ids": []
        },
        {
            "violation_type": "other",
            "severity": "medium",
            "title": "Claim that every adapted model blindly inherits every flaw contradicts the paper's own safeguards discussion",
            "summary": "The Abstract says a foundation model's defects are inherited by all adapted models downstream, and the Introduction strengthens this to flaws being blindly inherited by all adapted models. In the same Introduction, the paper explains that a deployed system can add output restrictions, toxicity classifiers and validation against other sources, that a model capable of generating toxic content might be tolerable if appropriate precautions are taken downstream, and that extra application-specific logic is crucial for mitigating harms. The Technology Adaptation section likewise says curated fine-tuning and controllable generation have shown some success in mitigating harmful behavior. So a flaw in a shared model concentrates and correlates risk, but it is not automatically and blindly passed to every downstream system. The caution about homogenization remains sound in that weaker form, but the universal wording overstates the risk and contradicts the paper's own responsible-deployment and adaptation advice.",
            "headline": "Flaws in a shared model are not automatically passed to every downstream app",
            "impact_tier": "major",
            "claim_ids": ["C3"],
            "direction": "weakens",
            "anchors": [
                {
                    "exact_quote": "Homogenization provides powerful leverage but demands caution, as the defects of the foundation model are inherited by all the adapted models downstream.",
                    "location": "Abstract",
                    "source_kind": "text"
                },
                {
                    "exact_quote": "any flaws in the model are blindly inherited by all adapted models",
                    "location": "Introduction - Emergence and homogenization",
                    "source_kind": "text"
                },
                {
                    "exact_quote": "For example, a problematic model capable of generating toxic content might be tolerable",
                    "location": "Introduction - Social impact and the foundation models ecosystem, Adaptation",
                    "source_kind": "text"
                },
                {
                    "exact_quote": "if appropriate precautions are taken downstream.",
                    "location": "Introduction - Social impact and the foundation models ecosystem, Adaptation",
                    "source_kind": "text"
                },
                {
                    "exact_quote": "The extra application-specific logic is crucial for mitigating harms.",
                    "location": "Introduction - Social impact and the foundation models ecosystem, Adaptation",
                    "source_kind": "text"
                },
                {
                    "exact_quote": "have shown some success in mitigating harmful behavior",
                    "location": "Technology - Adaptation, Applying constraints",
                    "source_kind": "text",
                    "file_path": "raw/latex/technology/adaptation.tex"
                }
            ],
            "math_or_logic_trace": "Logic: the Abstract and Introduction claim is universal, namely for every adapted downstream model, every foundation-model flaw is inherited blindly. The paper itself gives existential counterexamples: there exists a deployed downstream system with output restrictions, a toxicity classifier or validation against documents for which a toxic-generation flaw might be tolerable if precautions are taken downstream, because extra application-specific logic mitigates the harm; and adaptation strategies such as further fine-tuning on curated data or controllable generation have shown some success in mitigating harmful behavior. An existential counterexample falsifies a universal claim, so 'all' and 'blindly' cannot hold as written. The defensible claim is probabilistic (homogenization concentrates and correlates risk across many uses), which still supports caution. The standalone script hardcodes the cited statements and evaluates exists_downstream_mitigation=True and universal_claim_holds=False.",
            "verification_script": c3_code,
            "verification_stdout": c3_out,
            "related_flag_ids": []
        },
        {
            "violation_type": "citation_misrepresentation",
            "severity": "low",
            "title": "CLIP robustness gains of 6 and 35 points are attributed to a ResNet50 comparison they did not come from",
            "summary": "The Robustness section says both CLIP and a standard ResNet50 obtain 76% accuracy on ImageNet, but CLIP achieves 6% higher accuracy on ImageNetV2 and 35% higher accuracy on ImageNet Sketch. Those exact rounded gains match a different comparison in the cited CLIP paper's Figure 13: the best zero-shot CLIP model, ViT-L/14 at 336px, versus ResNet-101, where both score 76.2% on ImageNet, ImageNetV2 differs by 70.1 minus 64.3 = 5.8 points, and ImageNet Sketch differs by 60.2 minus 25.2 = 35.0 points. ResNet-101 is not ResNet50, and the CLIP variant in that table is the largest ViT-L model, not an unspecified CLIP model. CLIP models are genuinely more robust on these shifts in other comparisons too, so the qualitative robustness point survives, but presenting these specific gains as a ResNet50 comparison misidentifies both models behind the numbers.",
            "headline": "A 35-point robustness gain was credited to the wrong comparison model",
            "impact_tier": "minor",
            "claim_ids": ["C1"],
            "direction": "weakens",
            "anchors": [
                {
                    "exact_quote": "AI is undergoing a paradigm shift with the rise of models (e.g., BERT, DALL-E, GPT-3) that are trained on broad data at scale and are adaptable to a wide range of downstream tasks.",
                    "location": "Abstract",
                    "source_kind": "text"
                },
                {
                    "exact_quote": "both CLIP and a standard ResNet50 obtain 76\\% accuracy on ImageNet, but CLIP achieves 6\\% higher accuracy on ImageNetV2 \\citep{recht2019doimagenet} and 35\\% higher accuracy on ImageNet Sketch~\\citep{radford2021learning}",
                    "location": "Technology - Robustness to distribution shifts, Advantages",
                    "source_kind": "text",
                    "file_path": "raw/latex/technology/robustness.tex"
                }
            ],
            "math_or_logic_trace": "Arithmetic in the cited source table (Radford et al. CLIP paper, Figure 13, right-hand table): ImageNet 76.2 - 76.2 = 0.0 points, ImageNetV2 70.1 - 64.3 = 5.8 points (rounds to the paper's 6), ImageNet Sketch 60.2 - 25.2 = 35.0 points (the paper's 35). Those three numbers jointly identify the source comparison as ViT-L/14@336px CLIP versus ResNet-101, per that figure's caption. The foundation-model paper instead names the comparator as a standard ResNet50 and does not name the ViT-L variant, so the stated pairing does not match the models that produced the quoted gains. The standalone script hardcodes the Figure 13 table values, prints the three differences, and asserts they round to 6 and 35 while ResNet50 differs from ResNet-101.",
            "verification_script": clip_code,
            "verification_stdout": clip_out,
            "related_flag_ids": []
        }
    ],
    "checks_performed": [
        "Checked claims C1, C2 and C3 (paradigm shift and adaptability; scale, emergence and homogenization; flaws inherited downstream) against the Abstract, Introduction, and the full Technology sections on modeling, training, adaptation, evaluation, systems, data, security, robustness, AI safety, theory and interpretability.",
        "Checked the deterministic forensics summary (0 flags) and confirmed this narrative review has no data tables, p-values, regressions or sample sizes to recompute, so no statistical, GRIM or table-arithmetic ticket was warranted on that basis.",
        "Checked claim C2 scale arithmetic: 175 billion divided by 1.5 billion is about 116.7, so the GPT-3 to GPT-2 parameter comparison is arithmetically correct; the hardware tenfold statement supporting the same claim fails for memory against the P100, V100 and A100 specification sizes named in the Systems figure, which is the basis for the first ticket.",
        "Checked other Technology numbers for internal consistency and found no further verifiable error: GPT-3 training compute of a few thousand petaFLOP-per-second-days is consistent with the stated over-1000 figure; roughly tenfold-per-year model growth in the Systems caption is consistent with three orders of magnitude over three years; transformer attention cost growing quadratically with sequence length is correctly stated; and the Theory section loss decomposition (downstream loss bounded by minimal adaptation loss plus a generalization-error sum) follows from empirical-loss minimality as described in its footnote.",
        "Checked claim C3 against the paper's own downstream-safeguard discussion in the Introduction ecosystem stages and the Technology Adaptation section on mitigating harmful behavior, and found the universal all/blindly inheritance wording contradicted, which is the basis for the second ticket.",
        "Checked the Robustness section CLIP example against the cited CLIP paper Figure 13 table and caption and found the 6-point and 35-point gains belong to a ViT-L/14@336px versus ResNet-101 comparison, not the ResNet50 comparison named in the paper, which is the basis for the third ticket.",
        "Ran all three standalone verification scripts (each hardcoding the cited numbers with no local file reads) and confirmed each exits successfully and prints the result quoted in its ticket, and confirmed every anchor quote is verbatim in the Abstract, Introduction or named Technology section of the paper."
    ]
}

out_path = root / "analysis/pkt_26ae4c7407d4_submission.json"
out_path.write_text(json.dumps(submission, indent=2))
print("wrote", out_path)
