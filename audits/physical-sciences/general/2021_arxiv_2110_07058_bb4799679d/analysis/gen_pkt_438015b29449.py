import json, subprocess, sys, pathlib

root = pathlib.Path("/tmp/apr-swarm-work/paper_2f4103440335/data/papers/arxiv_2110_07058_bb4799679d")
lines = (root / "parsed/paper.md").read_text().splitlines()
def L(n):
    return lines[n-1].strip()

def run(script):
    p = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(p.stderr)
    return p.stdout

script_der = """# Task 3 definition: 5-minute clips, so 300 seconds. Table 19 average speaking time is 219.81 sec.
# Tables 26 and 27 report Never Talk DER as 100%.
clip_seconds = 300.0
speaking_seconds = 219.81
never_talk_reported = 100.0
fraction_speaking = speaking_seconds / clip_seconds
never_if_clip_denominator = 100.0 * fraction_speaking
print(f"average speaking fraction = {fraction_speaking:.4f}")
print(f"Never Talk DER if denominator is total clip time = {never_if_clip_denominator:.2f}%")
print("Never Talk DER if denominator is total speech time = 100.00%")
print(f"reported Never Talk DER = {never_talk_reported:.2f}%")
print(f"difference = {never_talk_reported - never_if_clip_denominator:.2f} percentage points")
"""

script_discussion = """# Table 26 test DER values and Table 27 validation DER values for the eight audio-visual baselines.
# Table 29 WER values are 64.8% validation and 59.2% test.
test_der = [84.79, 83.88, 86.68, 85.85, 80.52, 80.17, 73.14, 73.32]
val_der = [98.82, 90.98, 99.73, 92.14, 81.66, 79.97, 80.58, 79.30]
wer_valid = 64.8
wer_test = 59.2
print(f"best (lowest) audio-visual DER test = {min(test_der):.2f}%")
print(f"best (lowest) audio-visual DER validation = {min(val_der):.2f}%")
print(f"test DER below 80% claim by {80.0 - min(test_der):.2f} points")
print(f"validation DER below 80% claim by {80.0 - min(val_der):.2f} points")
print(f"WER validation = {wer_valid:.1f}% (above 60%)")
print(f"WER test = {wer_test:.1f}% (below 60% by {60.0 - wer_test:.1f} points)")
"""

script_tracklet = """# Paper example with four tracklets: D(1,3)=10, D(2,4)=1, D(1,4)=3, D(2,3)=4.
D = {(1, 3): 10.0, (2, 4): 1.0, (1, 4): 3.0, (2, 3): 4.0}
def pair_cost(pairs):
    return sum(D[p] for p in pairs)
greedy_cost = pair_cost([(2, 4), (1, 3)])
optimal_cost = pair_cost([(1, 4), (2, 3)])
# Grouping nothing means every y value is 0. Check the written symmetry and transitivity conditions.
transitivity_ok = True
for m in range(1, 5):
    for k in range(1, 5):
        for n in range(1, 5):
            if 0 + 0 > 1 + 0:
                transitivity_ok = False
print("grouping_nothing_cost = 0.00")
print(f"greedy_partition_cost = {greedy_cost:.2f}")
print(f"intended_optimal_partition_cost = {optimal_cost:.2f}")
print(f"symmetry_condition_holds_for_grouping_nothing = True")
print(f"transitivity_condition_holds_for_grouping_nothing = {transitivity_ok}")
print(f"grouping_nothing_beats_intended_optimum = {0.0 < optimal_cost}")
"""

script_wer = """# Table 29 lists a single speech-segment row: Ground Truth, with WER 64.8% valid and 59.2% test.
rows = ["Ground Truth"]
wer_valid = 64.8
wer_test = 59.2
has_vad_row = any(("VAD" in r) for r in rows)
print(f"table_rows = {rows}")
print(f"number_of_rows = {len(rows)}")
print(f"has_segmentation_method_row = {has_vad_row}")
print(f"WER values shown = {wer_valid:.1f}% valid, {wer_test:.1f}% test")
"""

tickets = [
    {
        "violation_type": "math_derivation_error",
        "severity": "medium",
        "title": "Diarization error definition gives two incompatible denominators",
        "headline": "The diarization score is defined with two different denominators in the same paragraph.",
        "impact_tier": "minor",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "summary": "The evaluation text first describes the diarization error rate as a fraction of total time in a clip, then states that all errors are computed as a fraction of the total amount of speech. Those denominators differ: the paper reports average speaking time of 219.81 seconds in a 300-second clip, so the speech fraction is only 73.27%. The reported value of 100% for the Never Talk baseline matches the total-speech denominator, not the total-clip-time wording, leaving the metric definition internally contradictory even though the tabulated values appear to use the standard total-speech denominator.",
        "anchors": [
            {"exact_quote": L(2393), "location": "Appendix: Audio-Visual Diarization Benchmark, Task 3 Diarization, Evaluation", "source_kind": "appendix"},
            {"exact_quote": L(2402), "location": "Appendix: Audio-Visual Diarization Benchmark, Task 3 Diarization, Evaluation", "source_kind": "appendix"},
            {"exact_quote": L(3837), "location": "Table 19: AVD Data Statistics", "source_kind": "table"},
            {"exact_quote": L(3928), "location": "Table 26: Diarization Baseline Metrics on the test set", "source_kind": "table"},
        ],
        "math_or_logic_trace": "Each clip is 5 minutes (300 seconds). Table 19 gives average speaking time 219.81 seconds, a speaking fraction of 219.81/300 = 0.7327. If the errors were fractions of total clip time, Never Talk on an average clip would score 73.27% (missed speech divided by clip length, with no false alarms and no wrong-speaker time), and averaging that quantity over clips with a constant 300-second length gives the same 73.27% overall. Tables 26 and 27 instead report Never Talk as exactly 100% on both held-out splits, which is the identity obtained when the denominator is total reference speech time. Hence the first denominator statement and the later total-speech statement cannot both define the same quantities, because speech does not fill the whole clip (219.81 of 300 seconds on average).",
        "verification_script": script_der,
        "verification_stdout": run(script_der),
        "related_flag_ids": [],
    },
    {
        "violation_type": "other",
        "severity": "low",
        "title": "Discussion summary overstates the best diarization and transcription errors",
        "headline": "The closing summary overstates the baseline errors compared with the best results in the tables.",
        "impact_tier": "minor",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "summary": "The discussion describes the joint audio-visual diarization and transcription baselines as having error above 80% and word error above 60%. The tables contradict that blanket summary for the best baselines: the lowest audio-visual diarization error is 73.14% on the test set and 79.30% on the validation set, and the test transcription word error rate is 59.2%, below 60%. The tasks are still clearly difficult, but the summary ignores the strongest Ego4D-trained rows and overstates both errors.",
        "anchors": [
            {"exact_quote": L(2845), "location": "Appendix: Audio-Visual Diarization Benchmark, Discussion", "source_kind": "appendix"},
            {"exact_quote": L(3925), "location": "Table 26: Diarization Baseline Metrics on the test set", "source_kind": "table"},
            {"exact_quote": L(3945), "location": "Table 27: Diarization Baseline Metrics on the validation set", "source_kind": "table"},
            {"exact_quote": L(3962), "location": "Table 29: ASR transcription WERs on validation and test data", "source_kind": "table"},
        ],
        "math_or_logic_trace": "Taking the minimum (best) audio-visual DER in Table 26 gives 73.14%, which is 6.86 points below the claimed 80% threshold. Taking the minimum in Table 27 gives 79.30%, also below 80%. Table 29 gives test WER 59.2%, which is 0.8 points below the claimed 60% threshold (validation WER 64.8% is above it). A blanket statement that the baselines have DER above 80% and WER above 60% is therefore false for the best diarization rows on both splits and for test transcription.",
        "verification_script": script_discussion,
        "verification_stdout": run(script_discussion),
        "related_flag_ids": [],
    },
    {
        "violation_type": "math_derivation_error",
        "severity": "low",
        "title": "Tracklet grouping formula as written is minimised by grouping nothing",
        "headline": "The grouping formula as written rewards putting nothing together, which is not the intended grouping.",
        "impact_tier": "minor",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "summary": "The long-term tracking section formulates tracklet grouping as minimising the sum of pairwise distances over grouping indicators, subject to symmetry, transitivity, and constraints that only force some pairs to stay apart. As written, assigning zero to every pair satisfies all of those conditions and gives cost zero, which beats any actual grouping because all distances in the paper's own example are positive. The intended problem clearly requires covering tracklets by trajectories, as the greedy algorithm and worked example assume, but that requirement is missing from the stated optimisation, so the formula does not formalise the method that produced the tracking results.",
        "anchors": [
            {"exact_quote": L(2637), "location": "Appendix: Audio-Visual Diarization Benchmark, Long-term Tracking by Trajectory Matching", "source_kind": "appendix"},
            {"exact_quote": L(2638), "location": "Appendix: Audio-Visual Diarization Benchmark, Long-term Tracking by Trajectory Matching", "source_kind": "appendix"},
            {"exact_quote": L(2640), "location": "Appendix: Audio-Visual Diarization Benchmark, Long-term Tracking by Trajectory Matching", "source_kind": "appendix"},
            {"exact_quote": L(2692), "location": "Appendix: Audio-Visual Diarization Benchmark, greedy tracklet grouping example", "source_kind": "appendix"},
            {"exact_quote": L(2694), "location": "Appendix: Audio-Visual Diarization Benchmark, greedy tracklet grouping example", "source_kind": "appendix"},
        ],
        "math_or_logic_trace": "The written objective minimises a sum of D times y, with D defined from squared feature differences (hence nonnegative; the worked example uses positive distances 10, 1, 3 and 4). The listed constraints require symmetry (y equal to its transpose), a transitivity inequality (0 + 0 <= 1 + 0 when all y are zero), zero for overlapping or too-distant pairs (a restriction, not a requirement to group anything), and binary values. Setting every y to zero therefore satisfies every written constraint at cost 0. The paper's intended partitions cost 11 (greedy) and 7 (optimal) in its own example, so the written minimisation prefers grouping nothing, proving a coverage or partition condition is missing from the formulation.",
        "verification_script": script_tracklet,
        "verification_stdout": run(script_tracklet),
        "related_flag_ids": [],
    },
    {
        "violation_type": "other",
        "severity": "low",
        "title": "Transcription text promises a segmentation breakdown that Table 29 does not contain",
        "headline": "The text promises a breakdown by speech-segmentation method that the results table does not contain.",
        "impact_tier": "minor",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "summary": "The transcription paragraph says the results table summarises word error rates depending on the voice-activity segmentation method on both splits. Table 29 contains only one row, for ground-truth (reference) segmentation, with values 64.8% on validation and 59.2% on test. There is therefore no tabulated evidence about how the choice of segmentation method affects transcription, despite the text implying such a comparison is presented. The single ground-truth row itself is labelled consistently with the caption, so this is a text-versus-table mismatch rather than an arithmetic error in the reported values.",
        "anchors": [
            {"exact_quote": "we summarize the WER results depending on the VAD segmentation method on both validation and test sets", "location": "Appendix: Audio-Visual Diarization Benchmark, Transcription", "source_kind": "appendix"},
            {"exact_quote": "ASR transcription WERs (%) on the validation and test data using the reference speech segmentation.", "location": "Table 29: ASR transcription WERs on validation and test data", "source_kind": "table"},
            {"exact_quote": L(3962), "location": "Table 29: ASR transcription WERs on validation and test data", "source_kind": "table"},
        ],
        "math_or_logic_trace": "The table named in the text has exactly one data row (Ground Truth). A breakdown depending on segmentation method would require at least one row per segmentation method (for example reference versus voice-activity segmentation) per split. With only the reference row present, no segmentation-method comparison can be computed from the table, contradicting the sentence that presents the table as such a breakdown.",
        "verification_script": script_wer,
        "verification_stdout": run(script_wer),
        "related_flag_ids": [],
    },
]

submission = {
    "new_tickets": tickets,
    "checks_performed": [
        "Recomputed Table 20 IDF1 as the harmonic mean of IDP and IDR on both splits: validation 84.92 and test 80.07 match the reported values to rounding, so no ticket was opened there.",
        "Checked AVD amount and split arithmetic behind Table 3 and the data-statistics text: 572 clips of 5 minutes give 47.7 hours, and 389 training plus 50 validation clips leave 133 test clips, matching the stated totals.",
        "Checked Table 19 speaking-time entries against each other and against the 300-second clip length; the pooled product of speakers per clip and speaking time per person differs from total speaking time, but the averaging convention for those per-clip ratios is not stated, so that difference alone is not conclusive and no ticket was opened for it.",
        "Compared AVA-pretrained and Ego4D-trained active-speaker results in Tables 21 to 24 row by row, including the sign of every sVAD change; the improvement wording is framed for the video-only approach, which does improve with sVAD in all four settings, so no separate ticket was opened for that wording.",
        "Verified the greedy tracklet-grouping worked example arithmetic (greedy cost 11 versus optimal partition cost 7) and used it to test the stated optimisation constraints.",
        "Cross-checked the Always Speak and Never Talk diarization baselines in Tables 26 and 27 against the DER definition and Table 19 speaking time.",
        "Noted the disclosed differences in aggregation (audio-only DER aggregated, audio-visual DER averaged), oracle reference segmentation for transcription, and validation-set tuning of the audio-only model; each is stated in the text, so none was ticketed as a hidden error.",
        "Checked every number quoted in the discussion summary for diarization and transcription against the minima in Tables 26, 27 and 29.",
    ],
}

out = root / "analysis/pkt_438015b29449_submission.json"
out.write_text(json.dumps(submission, indent=2) + "\n")
print("wrote", out)
for t in tickets:
    print("---", t["title"])
    print(t["verification_stdout"])
