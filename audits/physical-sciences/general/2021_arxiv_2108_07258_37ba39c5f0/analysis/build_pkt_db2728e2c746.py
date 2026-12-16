import json, subprocess, sys, pathlib

GPU_SCRIPT = r'''# Standalone check of the hardware-growth claim in "On the Opportunities and Risks of Foundation Models".
# Paper claim (Introduction): "GPU throughput and memory have increased 10x over the last four years".
# Spec-sheet memory sizes for the generations named in the paper's Systems figure
# (NVIDIA P100, V100 and A100; manufacturer comparison table):
#   P100: 16 GB, FP32 10.6 TFLOPS, FP16 (CUDA cores) 21.2 TFLOPS
#   V100: 32 GB variant, FP32 15.7 TFLOPS, FP16 (CUDA cores) 31.4 TFLOPS
#   A100: 40 GB (80 GB variant also sold), FP32 19.5 TFLOPS, FP16 (CUDA cores) 78 TFLOPS
memory_gb = {"P100": 16, "V100_32GB_variant": 32, "A100_40GB": 40, "A100_80GB_variant": 80}
fp32_tflops = {"P100": 10.6, "V100": 15.7, "A100": 19.5}
fp16_cuda_tflops = {"P100": 21.2, "V100": 31.4, "A100": 78.0}
claimed_multiple = 10.0

memory_ratio_p100_to_a100_40gb = memory_gb["A100_40GB"] / memory_gb["P100"]
memory_ratio_v100_to_a100_40gb = memory_gb["A100_40GB"] / memory_gb["V100_32GB_variant"]
# Most generous possible mixing of variants named above: smallest P100 to largest A100 variant.
max_memory_ratio = memory_gb["A100_80GB_variant"] / memory_gb["P100"]
fp32_ratio_p100_to_a100 = fp32_tflops["A100"] / fp32_tflops["P100"]
fp16_cuda_ratio_p100_to_a100 = fp16_cuda_tflops["A100"] / fp16_cuda_tflops["P100"]

print(f"claimed_multiple={claimed_multiple}")
print(f"memory_ratio_P100_to_A100_40GB={memory_ratio_p100_to_a100_40gb}")
print(f"memory_ratio_V100_to_A100_40GB={memory_ratio_v100_to_a100_40gb}")
print(f"max_memory_ratio_any_variant_mix={max_memory_ratio}")
print(f"fp32_throughput_ratio_P100_to_A100={fp32_tflops['A100']}/{fp32_tflops['P100']}={round(fp32_tflops['A100']/fp32_tflops['P100'],4)}")
print(f"fp16_cuda_throughput_ratio_P100_to_A100={round(fp16_cuda_ratio_p100_to_a100,4)}")
print("result: memory reaches at most 5.0x even mixing the smallest and largest variants, below the claimed 10x")

assert memory_ratio_p100_to_a100_40gb == 2.5
assert memory_ratio_v100_to_a100_40gb == 1.25
assert max_memory_ratio == 5.0
assert max_memory_ratio < claimed_multiple
'''

ARISTO_SCRIPT = r'''# Standalone check of the science-exam example in the Language capabilities section
# of "On the Opportunities and Risks of Foundation Models".
# Paper claim: a system "could get 73.1% on the NY Regents 8th grade science exam" and
# a year later "an adapted foundation model scored 91.6%".
# Cited source (Clark et al., Aristo project): the >90% grade-8 result is on the exam's
# non-diagram multiple-choice (NDMC) questions only; diagram and direct-answer questions
# are omitted. For grade 8 the question-type ratio NDMC/DMC/NDDA/DDA is about 25/25/5/45.
baseline_percent = 73.1
reported_percent = 91.6
ndmc = 25
diagram_multiple_choice = 25
non_diagram_direct_answer = 5
diagram_direct_answer = 45
total = ndmc + diagram_multiple_choice + non_diagram_direct_answer + diagram_direct_answer

ndmc_share = ndmc / total
excluded_share = 1.0 - ndmc_share
improvement_percentage_points = round(reported_percent - baseline_percent, 1)

print(f"baseline_percent={baseline_percent}")
print(f"reported_percent={reported_percent}")
print(f"improvement_percentage_points={improvement_percentage_points}")
print(f"ndmc_share_of_grade8_questions={ndmc_share}")
print(f"excluded_share_of_grade8_questions={excluded_share}")
print("result: the 91.6% figure covers only the NDMC subset (about 25% of grade-8 questions), not the whole exam or open-ended answering")

assert improvement_percentage_points == 18.5
assert ndmc_share == 0.25
assert excluded_share == 0.75
'''

def run(script):
    p = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True, check=True)
    return p.stdout.strip()

gpu_stdout = run(GPU_SCRIPT)
aristo_stdout = run(ARISTO_SCRIPT)
print("---GPU---\n"+gpu_stdout)
print("---ARISTO---\n"+aristo_stdout)

submission = {
    "new_tickets": [
        {
            "violation_type": "impossible_statistic",
            "severity": "low",
            "title": "Tenfold GPU memory growth claim exceeds what the cited P100, V100 and A100 generations deliver",
            "summary": "The Introduction lists faster hardware as one of the ingredients behind scale and states that graphics-processor throughput and memory each increased tenfold over the last four years. The Systems section figure that statement points to plots the NVIDIA P100, V100 and A100 generations. Their spec-sheet memory sizes are 16 GB for the P100, 32 GB for the larger V100 variant, and 40 GB for the A100 (80 GB for a later A100 variant), so memory grows by 2.5 times from P100 to the standard A100 and by at most 5 times even if the smallest and largest variants are mixed. A tenfold rise in memory within those generations is therefore not correct, and the tenfold figure in the Systems caption is framed for computational capacity rather than for memory. Hardware did improve markedly, so the broader point that better hardware helped enable larger models survives, but the joint tenfold claim for throughput and memory is overstated and unspecified about precision.",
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
            "math_or_logic_trace": "Claimed multiple = 10.0 for both throughput and memory. Spec-sheet memory ratios for the named generations are 40/16 = 2.5 (P100 to A100 40 GB), 40/32 = 1.25 (V100 32 GB variant to A100), and even the most generous variant mix is 80/16 = 5.0, all below 10. For reference, like-for-like FP32 throughput rises 19.5/10.6 = 1.84 times and FP16 CUDA-core throughput 78/21.2 = 3.68 times from P100 to A100; reaching about tenfold throughput requires switching to tensor-core or sparsity accounting, which the sentence does not state. Hence the memory half of the joint claim fails under every variant choice, so the sentence as written cannot hold. The standalone script hardcodes the spec-sheet numbers above, prints the ratios, and asserts the maximum memory ratio is 5.0, below 10.",
            "verification_script": GPU_SCRIPT,
            "verification_stdout": gpu_stdout,
            "related_flag_ids": []
        },
        {
            "violation_type": "citation_misrepresentation",
            "severity": "low",
            "title": "The 91.6 percent science-exam example omits that the score covered only non-diagram multiple-choice questions",
            "summary": "The Language section illustrates the gains from adapted foundation models by saying the best earlier system could get 73.1% on the New York Regents eighth-grade science exam and that a year later an adapted foundation model scored 91.6%, describing the questions as open-ended. The cited Aristo work reports its grade-8 score of more than 90% specifically on the exam's non-diagram multiple-choice questions, deliberately omits diagram questions and questions requiring a direct answer, and itself stresses that the questions are multiple choice and the domain is restricted, so it is not a full solution to general question answering. Non-diagram multiple-choice items are only about a quarter of eighth-grade questions (about 25 of 25/25/5/45 across the four question types). Presenting the 91.6% figure as an exam score for open-ended questions therefore overstates the scope of the result; the improvement on that narrow subset may be real, but the sentence's absolute capability claim is mis-scoped.",
            "headline": "A 91.6% exam score covered only one narrow question type",
            "impact_tier": "minor",
            "claim_ids": ["C1"],
            "direction": "weakens",
            "anchors": [
                {
                    "exact_quote": "the best system for answering open-ended science questions in 2018, before foundation models, could get 73.1\\% on the NY Regents 8th grade science exam. A year later in 2019, an adapted foundation model scored 91.6\\% \\citep{clark2019aristo}.",
                    "location": "Capabilities - Language, Impact of foundation models on NLP",
                    "source_kind": "text",
                    "file_path": "raw/latex/capabilities/language.tex"
                },
                {
                    "exact_quote": "AI is undergoing a paradigm shift with the rise of models (e.g., BERT, DALL-E, GPT-3) that are trained on broad data at scale and are adaptable to a wide range of downstream tasks.",
                    "location": "Abstract",
                    "source_kind": "text"
                }
            ],
            "math_or_logic_trace": "Arithmetic of the two quoted scores is correct (91.6 - 73.1 = 18.5 percentage points), but their scope is not the whole exam. The cited Aristo source restricts the grade-8 result to non-diagram multiple-choice (NDMC) questions and omits diagram and direct-answer questions. Grade-8 question-type shares are about 25/25/5/45 for NDMC, diagram multiple-choice, non-diagram direct-answer and diagram direct-answer, so NDMC is 25/100 = 0.25 of questions and the omitted types are 0.75. A score measured on that 25% subset cannot be stated as a whole-exam, open-ended answering score without qualification. The standalone script hardcodes 73.1, 91.6 and the 25/25/5/45 split, prints the 18.5-point difference and the 0.25 subset share, and asserts both.",
            "verification_script": ARISTO_SCRIPT,
            "verification_stdout": aristo_stdout,
            "related_flag_ids": []
        }
    ],
    "checks_performed": [
        "Checked claim C1 (paradigm shift and adaptability) against the Abstract, Introduction definition, and the Capabilities sections on language, vision, robotics, reasoning, human interaction and philosophy of understanding; those sections mostly hedge vision and robotics as nascent or potential and note multilingual limits, so no general ticket was opened on adaptability wording, apart from the mis-scoped science-exam example in the Language section.",
        "Checked claim C2 scale numbers: 175 billion divided by 1.5 billion equals about 116.7, so the GPT-3 to GPT-2 parameter comparison is arithmetically correct; the accompanying in-context-learning statement is presented alongside the paper's own list of three scale ingredients (hardware, Transformer architecture and more data), so no separate causal-attribution ticket was opened.",
        "Checked the hardware-growth statement supporting C2 against the P100, V100 and A100 generations named in the Systems figure; memory ratios are at most 5.0 even mixing variants, below the claimed tenfold, which is the basis for the first ticket, and this was confirmed with a standalone script hardcoding the spec-sheet numbers.",
        "Checked other numerical statements in the Capabilities text and found them arithmetically consistent: about 100 multilingual-model languages out of over 6,000 is about 1.7%, matching the tiny-percentage description; a 1080p frame is 1920 by 1080 equals 2,073,600 pixels, over 2 million as stated; a 19 by 19 Go board has 361 grid points as stated; and 91.6 minus 73.1 equals 18.5 percentage points, although the scope of the 91.6% figure was misstated as described in the second ticket.",
        "Checked deterministic forensics (0 flags) and confirmed there are no data tables, p-values, regressions or sample sizes in this narrative review to recompute, so no statistical, GRIM or table-arithmetic ticket was warranted; qualitative emergence, reasoning and philosophy claims were read for internal consistency and are framed as open questions or possibilities rather than tested results.",
        "Ran both standalone verification scripts embedded in the tickets (exit code 0) and confirmed every quoted anchor is verbatim in the Abstract, Introduction, Language section or Systems figure caption of the paper."
    ]
}

out = pathlib.Path("/tmp/apr-swarm-work/paper_7fd93867846a/data/papers/arxiv_2108_07258_37ba39c5f0/analysis/pkt_db2728e2c746_submission.json")
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False)+"\n")
print("wrote", out)
