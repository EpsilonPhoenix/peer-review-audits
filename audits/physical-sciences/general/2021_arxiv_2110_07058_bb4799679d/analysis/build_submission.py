import json, re
from pathlib import Path

root = Path("/tmp/apr-swarm-work/paper_2f4103440335/data/papers/arxiv_2110_07058_bb4799679d")
paper = (root / "parsed/paper.md").read_text(encoding="utf-8")
norm_paper = re.sub(r"\s+", " ", paper)

def quote(start_marker, end_marker=None):
    # find a verbatim substring in paper.md (single-line region preferred)
    idx = norm_paper.find(start_marker)
    assert idx != -1, f"quote start not found: {start_marker[:80]}"
    if end_marker is None:
        # take up to end of sentence containing marker (next '. ' boundary handled by caller passing full)
        return start_marker
    end = norm_paper.find(end_marker, idx)
    assert end != -1, f"quote end not found: {end_marker[:80]}"
    q = norm_paper[idx:end+len(end_marker)]
    # q must be a verbatim (whitespace-normalized) substring; also check raw lines contain core
    return q

# Quotes built from exact substrings present in paper.md; assert each in normalized paper
quotes = {}

quotes["C1"] = (
    "Ego4D is an order of magnitude larger than today's largest egocentric datasets both in terms of hours of video (\\numhours hours vs. 100 in \\cite{Damen2020RESCALING}) and unique camera wearers (\\numpeople people vs. 71 in \\cite{charades-ego})"
)
quotes["C2"] = (
    "The narrations are temporally dense: on average we received 13.2 sentences per minute of video, for a total of \\numnarrationsentences sentences. In total the narrations describe the Ego4D video using 1,772 unique verbs (activities) and 4,336 unique nouns (objects)."
)
quotes["C3"] = (
    "The five benchmarks tackle the past, present, and future of first-person video. See Figure \\ref{fig:benchmarks}. The following sections introduce each task and its annotations. The first dataset release has annotations for \\FEB{48-1,000 hours} of data per benchmark, on top of the \\numhours hours of data that is narrated."
)
quotes["C4"] = "In total, we have $\\sim$74K total queries spanning $800$ hours of video."
quotes["C5"] = (
    "The short-term object interaction anticipation results highlight that the proposed task is challenging, with the baseline achieving an overall Top-5 $mAP$ of \\FEB{$2.07%$} on the validation set and \\FEB{$2.45%$} on the test set."
)

for k, q in quotes.items():
    assert re.sub(r"\s+", " ", q) in norm_paper, f"{k} quote not in paper: {q[:120]}"
    print(k, "OK", q[:80])

submission = {
    "paper_type": "methodological",
    "discipline": "Computer Vision / Machine Learning — egocentric video understanding",
    "identification_strategy": "None (no causal identification) — dataset construction and descriptive benchmark baseline evaluation with train/val/test splits",
    "claims": [
        {
            "claim_id": "C1",
            "text": "Ego4D's first release (Ego4D-3K) is an order of magnitude larger than prior largest egocentric datasets: 3,670 hours of video from 931 unique camera wearers across 74 locations and 9 countries, spanning hundreds of scenarios/environments, versus 100 hours for EPIC-KITCHENS and 71 people for Charades-Ego.",
            "location": "Abstract; Introduction; Related Work — Egocentric video datasets; Ego4D Dataset — Collection strategy and camera wearers",
            "supporting_tables": ["Table 1"],
            "supporting_stats": [
                "3,670 hours of video vs. 100 hours in EPIC-KITCHENS",
                "931 unique camera wearers vs. 71 in Charades-Ego",
                "74 worldwide locations",
                "9 countries",
                "hundreds of scenarios/environments; participants wore cameras 1 to 10 hours at a time"
            ],
            "exact_quote": quotes["C1"]
        },
        {
            "claim_id": "C2",
            "text": "All Ego4D video is narrated before other annotation, with two independent narrations per video; narrations average 13.2 sentences per minute, total 3.85 million sentences, using 1,772 unique verbs and 4,336 unique nouns, forming the basis for taxonomies and benchmark data selection.",
            "location": "Narrations of Camera Wearer Activity; Appendix — Narrations / Narration analysis",
            "supporting_tables": ["Table 1", "Table 2"],
            "supporting_stats": [
                "13.2 sentences per minute of video on average",
                "3.85M total narration sentences (source macro \\numnarrationsentences)",
                "1,772 unique verbs (activities)",
                "4,336 unique nouns (objects)",
                "two independent narrations per video from different annotators"
            ],
            "exact_quote": quotes["C2"]
        },
        {
            "claim_id": "C3",
            "text": "The benchmark suite comprises five benchmarks covering past (Episodic Memory), present (Hands and Objects, Audio-Visual Diarization, Social Interactions) and future (Forecasting), with first-release annotated amounts in Table 3 ranging from 47.7 hours for AVD/Social to 432.9 hours for EM VQ-2D, on top of the narrated full dataset.",
            "location": "Ego4D Benchmark Suite; Appendix — Benchmark Data Splits (Table 3)",
            "supporting_tables": ["Table 3"],
            "supporting_stats": [
                "EM VQ-2D: 432.9 hours, 5,831 clips, 6.1 min avg",
                "EM VQ-3D: 13 hours, 159 clips, 4.9 min avg",
                "EM Moments: 328.7 hours, 2,522 clips, 7.9 min avg",
                "EM NLQ: 227.1 hours, 1,659 clips, 8.2 min avg",
                "Hands+Obj.: 196.2 hours, 88,585 clips, 8.0 sec avg",
                "Forecasting: 110.5 hours, 1,498 clips, 4.4 min avg",
                "AVD: 47.7 hours, 572 clips, 5 min avg",
                "Social: 47.7 hours, 572 clips, 5 min avg",
                "Text states 48-1,000 hours of annotations per benchmark in first release, on top of narrated \\numhours hours"
            ],
            "exact_quote": quotes["C3"]
        },
        {
            "claim_id": "C4",
            "text": "Episodic Memory contains roughly 74K queries spanning 800 hours of video across NLQ, visual queries (VQ-2D/VQ-3D) and moment queries, and its baselines localize answers poorly: the best Table 9 VQ2D row reaches Succ 39.8% (val) / 41.6% (test) but tAP 0.12 and stAP 0.04/0.05; Moment Queries average mAP is 6.03% val / 5.68% test (Table 12); NLQ r@1 at IoU=0.3 is about 5-6% (Table 11).",
            "location": "Ego4D Benchmark Suite — Episodic Memory (Annotations); Appendix — Episodic Memory Benchmark (Data Analysis, Baselines, Discussion); Tables 6-13",
            "supporting_tables": ["Table 6", "Table 7", "Table 8", "Table 9", "Table 11", "Table 12", "Table 13"],
            "supporting_stats": [
                "~74K total Episodic Memory queries spanning 800 hours of video",
                "VQ: 13.6k train / 4.5k val / 4.4k test queries; 262/87/84 video hours (Table 6)",
                "NLQ: 11.3k / 3.9k / 4.0k queries; 136/45/46 hours (Table 7)",
                "MQ: 22.2k instances total; 326.4 hours total (Table 8)",
                "VQ2D best (Siam-RCNN + KYS, Residual): Succ 39.8 val / 41.6 test, tAP 0.12/0.12, stAP 0.04/0.05 (Table 9)",
                "MQ average mAP 6.03% val / 5.68% test across tIoU 0.1-0.5 (Table 12)",
                "NLQ r@1 at IoU=0.3 about 5.04-5.80% for 2D-TAN/VSLNet val/test (Table 11)"
            ],
            "exact_quote": quotes["C4"]
        },
        {
            "claim_id": "C5",
            "text": "Forecasting short-term object interaction anticipation is very hard for the baseline: FRCNN+SF achieves Overall Top-5 mAP of only 2.07% val / 2.45% test, well above the detector-plus-random-verb/TTC baseline (0.34% / 0.44%), while noun-only mAP is identical for both methods (17.55% val / 20.45% test), so the gain comes from predicted verbs/TTC.",
            "location": "Appendix — Forecasting Benchmark (Short-Term Object Interaction Anticipation Results and Discussion); Table 36",
            "supporting_tables": ["Table 36"],
            "supporting_stats": [
                "FRCNN+SF Overall Top-5 mAP 2.07% val / 2.45% test",
                "FRCNN+Rnd. Overall 0.34% val / 0.44% test",
                "Noun mAP 17.55% val / 20.45% test for both FRCNN+Rnd. and FRCNN+SF",
                "Noun+Verb mAP 5.19% val / 6.78% test for FRCNN+SF vs 1.56% / 2.22% for random"
            ],
            "exact_quote": quotes["C5"]
        }
    ],
    "tables_summary": (
        "39 tables. Table 1: modality hours (RGB/narrations/features = 3,670 resolved from macros; audio 2,535h, faces 612h, 3D scans 491h, stereo 80h, gaze 45h, IMU 836h, multi-cam 224h). "
        "Table 2: narration text examples. Table 3: annotated amount per benchmark (EM VQ-2D 432.9h, VQ-3D 13h, Moments 328.7h, NLQ 227.1h, Hands+Obj. 196.2h/88,585 clips, Forecasting 110.5h, AVD/Social 47.7h each). "
        "Tables 4-5: EM visual-query entropy verb list and NLQ templates. Tables 6-8: EM split statistics for VQ, NLQ, MQ. Tables 9-13: EM baseline results (VQ2D Succ/tAP/stAP, VQ3D L2/angle/Succ, NLQ recall, MQ mAP by tIoU, MQ recall@k). "
        "Tables 14-18: Hands+Objects positive/negative clip counts, state-change classification accuracy, PNR temporal localization error, box counts, and single-frame state-change object detection AP. "
        "Tables 19-29: Audio-Visual Diarization speaker statistics, localization/tracking (MOTA/MOTP/IDF1), active-speaker detection with AVA pretraining vs Ego4D training on val/test, camera-wearer speaking detection, diarization DER on test/val, audio-only VAD, and ASR WER. "
        "Tables 30-31: Social LAM (looking-at-me) and TTM (talking-to-me) baseline Acc/mAP. "
        "Tables 32-39: Forecasting locomotion split by scene, locomotion mean/median trajectory error and probability-of-correct-trajectory, future hand displacement error, short-term object interaction anticipation (Table 36), and long-term action anticipation edit distance including pretraining (Kinetics-400 vs +Ego4D) and number-of-input-clips ablations (Tables 37-39). "
        "Note: parsed/paper.md leaves macros such as \\numhours unresolved; raw/latex/main.tex resolves \\numhours=3,670, \\numpeople=931, \\numlocations=74, \\numcountries=9, \\numnarrationsentences=3.85M."
    ),
    "replication_notes": (
        "No replication files are present in replication/ (packet lists 0 replication files; forensics.json reports 0 flags across statcheck, grim, table_math, sample_drift, p_density, retractions, prompt_injection, seeded_rng, matrix_sem). "
        "The paper states Ego4D is publicly available under an Ego4D license via https://ego4d-data.org/, with precomputed SlowFast 8x8 ResNet-101 (Kinetics-400) action features, options to download per-benchmark/modality subsets, and benchmark test annotations withheld via a submission server (Appendix: Benchmark Data Splits). "
        "No code, data manifest, or executable replication bundle is included in this workspace beyond parsed paper/tables and raw LaTeX source."
    ),
    "recommended_subpackets": [
        {
            "scope_label": "dataset_and_narrations",
            "description": "Audit collection scale/diversity, demographics, scenarios, cameras/modalities, privacy/de-identification, bias, benchmark splits, and narration density/taxonomy.",
            "target_sections": ["Ego4D Dataset", "Collection strategy and camera wearers", "Scenarios composing the dataset", "Cameras and modalities", "Privacy and ethics", "Possible sources of bias", "Narrations of Camera Wearer Activity", "Appendix: Data Collection", "Appendix: Demographics", "Appendix: Narrations", "Appendix: Benchmark Data Splits"],
            "target_tables": ["Table 1", "Table 2", "Table 3"],
            "target_claims": ["C1", "C2", "C3"],
            "priority": 1
        },
        {
            "scope_label": "episodic_memory",
            "description": "Audit Episodic Memory query construction (VQ/NLQ/MQ), templates/taxonomy, split statistics, metrics, and VQ2D/VQ3D/NLQ/MQ baselines including text-table consistency.",
            "target_sections": ["Ego4D Benchmark Suite — Episodic Memory", "Appendix: Episodic Memory Benchmark"],
            "target_tables": ["Table 4", "Table 5", "Table 6", "Table 7", "Table 8", "Table 9", "Table 10", "Table 11", "Table 12", "Table 13"],
            "target_claims": ["C3", "C4"],
            "priority": 2
        },
        {
            "scope_label": "hands_and_objects",
            "description": "Audit Hands and Objects state-change/PNR annotation, clip and box counts, and classification, temporal localization, and detection baselines.",
            "target_sections": ["Ego4D Benchmark Suite — Hands and Objects", "Appendix: Hands and Objects Benchmark"],
            "target_tables": ["Table 14", "Table 15", "Table 16", "Table 17", "Table 18"],
            "target_claims": ["C3"],
            "priority": 3
        },
        {
            "scope_label": "audio_visual_diarization",
            "description": "Audit AVD speaker localization/tracking, active speaker detection, diarization DER and ASR WER baselines, including AVA-pretrained vs Ego4D-trained variants on val/test.",
            "target_sections": ["Ego4D Benchmark Suite — Audio-Visual Diarization", "Appendix: Audio-Visual Diarization Benchmark"],
            "target_tables": ["Table 19", "Table 20", "Table 21", "Table 22", "Table 23", "Table 24", "Table 25", "Table 26", "Table 27", "Table 28", "Table 29"],
            "target_claims": ["C3"],
            "priority": 4
        },
        {
            "scope_label": "social_interactions",
            "description": "Audit Social LAM/TTM definitions, annotation statistics, splits, and baseline Acc/mAP results.",
            "target_sections": ["Ego4D Benchmark Suite — Social Interactions", "Appendix: Social Interaction Benchmark"],
            "target_tables": ["Table 30", "Table 31"],
            "target_claims": ["C3"],
            "priority": 5
        },
        {
            "scope_label": "forecasting",
            "description": "Audit Forecasting locomotion, future hand, short-term object interaction, and long-term action anticipation tasks, metrics, and baselines/ablations (pretraining and input-context).",
            "target_sections": ["Ego4D Benchmark Suite — Forecasting", "Appendix: Forecasting Benchmark"],
            "target_tables": ["Table 32", "Table 33", "Table 34", "Table 35", "Table 36", "Table 37", "Table 38", "Table 39"],
            "target_claims": ["C3", "C5"],
            "priority": 6
        }
    ]
}

out = root / "analysis/pkt_9d363fc7659e_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print("wrote", out)
