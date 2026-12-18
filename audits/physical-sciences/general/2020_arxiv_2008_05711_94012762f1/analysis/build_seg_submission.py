import json, subprocess, sys, pathlib

root = pathlib.Path('/tmp/apr-swarm-work/paper_d7f5458381f6/data/papers/arxiv_2008_05711_94012762f1')
paper = (root / 'parsed/paper.md').read_text()

def q(s):
    assert s in paper, f"QUOTE NOT FOUND: {s!r}"
    return s

def run_script(script):
    assert 'open(' not in script and 'parsed/' not in script and 'read_text' not in script
    out = subprocess.run([sys.executable, '-c', script], capture_output=True, text=True, check=True)
    return out.stdout.rstrip('\n')

script1 = '''# Numbers hardcoded from the object-segmentation table (Table 1, tab:obj): reported scores for Lift-Splat and for the two concurrent works marked with an asterisk.
lift_splat = {"nuScenes Car": 32.06, "nuScenes Vehicles": 32.07, "Lyft Car": 43.09, "Lyft Vehicles": 44.64}
pon = {"nuScenes Car": 24.70}
fishing = {"nuScenes Vehicles": 30.00, "Lyft Vehicles": 56.00}
for name, values in [("PON", pon), ("FISHING", fishing)]:
    for task, value in values.items():
        gap = value - lift_splat[task]
        print(f"{name} {task}: rival {value:.2f} minus Lift-Splat {lift_splat[task]:.2f} = {gap:+.2f} points")
print(f"FISHING Lyft Vehicles exceeds Lift-Splat by {(56.00 - 44.64) / 44.64 * 100:.1f}% relative to the Lift-Splat score.")
'''

script2 = '''# Numbers hardcoded from the oracle-depth comparison table (Table 4, tab:maplidar): single-scan oracle score and Lift-Splat score for each of the six tasks.
tasks = {
    "Drivable Area": (74.91, 70.81),
    "Lane Boundary": (25.12, 19.58),
    "nuScenes Car": (40.26, 32.06),
    "nuScenes Vehicle": (44.48, 32.07),
    "Lyft Car": (74.96, 43.09),
    "Lyft Vehicle": (76.16, 44.64),
}
for task, (oracle_1_scan, lift_splat) in tasks.items():
    gap = oracle_1_scan - lift_splat
    print(f"{task}: gap = {gap:.2f} points ({gap / oracle_1_scan * 100:.2f}% below the single-scan oracle)")
print(f"The Lyft Car gap is {(74.96 - 43.09) / (74.91 - 70.81):.2f} times the Drivable Area gap.")
'''

script3 = '''# Row and column labels hardcoded from the oracle-depth comparison table (Table 4, tab:maplidar).
map_columns = ["Drivable Area", "Lane Boundary"]
rows_present = ["Oracle Depth (1 scan)", "Oracle Depth (>1 scan)", "Lift-Splat (Us)"]
internal_baselines = ["CNN", "Frozen Encoder", "OFT"]
print("Map columns in the table: " + ", ".join(map_columns))
print("Rows shown for those columns: " + ", ".join(rows_present))
missing = [name for name in internal_baselines if name not in rows_present]
print("Internal baselines with no row in this table: " + ", ".join(missing))
'''

out1, out2, out3 = run_script(script1), run_script(script2), run_script(script3)
print(out1); print('---'); print(out2); print('---'); print(out3)

tickets = [
  {
    "violation_type": "citation_misrepresentation",
    "severity": "high",
    "title": "Claim of outperforming all prior work conflicts with the paper's own comparison table and its own comparability caveat",
    "summary": "The abstract and the baselines section say the model outperforms all prior and concurrent work, but the object-segmentation table lists a rival score of 56.00 for Lyft Vehicles against 44.64 for Lift-Splat, a higher number on the same-looking scale. The results text then admits the rival works used a different bird's-eye-view grid definition and a different Lyft validation split, so a true comparison is not yet possible. Both cannot stand together: if the settings differ, superiority over prior work is not established, and on the one headline cell shown the rival number is higher anyway. Beats over the paper's own CNN, Frozen Encoder and OFT baselines in the same table are a separate, internally consistent claim.",
    "headline": "The claim of beating all prior work conflicts with a higher rival score in the paper's own table",
    "impact_tier": "major",
    "claim_ids": ["C1"],
    "direction": "weakens",
    "anchors": [
      {"exact_quote": q("On standard bird's-eye-view tasks such as object segmentation and map segmentation, our model outperforms all baselines and prior work."), "location": "Abstract", "source_kind": "text", "file_path": "parsed/paper.md"},
      {"exact_quote": q("We also outperform concurrent work that benchmarks on the same segmentation tasks \\cite{zoox} \\cite{roddick}."), "location": "Experiments and Results > Description of Baselines", "source_kind": "text", "file_path": "parsed/paper.md"},
      {"exact_quote": q("| FISHING$^*$ \\cite{zoox} | - | 30.0 | - | 56.0 |"), "location": "Table 1 (tab:obj), FISHING row", "source_kind": "table", "file_path": "parsed/paper.md"},
      {"exact_quote": q("| Lift-Splat (Us) | 32.06 | 32.07 | 43.09 | 44.64 |"), "location": "Table 1 (tab:obj), Lift-Splat row", "source_kind": "table", "file_path": "parsed/paper.md"},
      {"exact_quote": q("although both of these papers use different definitions of the bird's-eye-view grid and a different validation split for the Lyft dataset so a true comparison is not yet possible."), "location": "Experiments and Results > Segmentation", "source_kind": "text", "file_path": "parsed/paper.md"}
    ],
    "math_or_logic_trace": "From Table 1 (tab:obj): FISHING Lyft Vehicles = 56.00 and Lift-Splat Lyft Vehicles = 44.64, so the rival score exceeds Lift-Splat by 56.00 - 44.64 = 11.36 points, i.e. 25.4% relative to the Lift-Splat score. The other two available rival cells go the other way (PON nuScenes Car 24.70 vs 32.06; FISHING nuScenes Vehicles 30.00 vs 32.07), so the table shows one rival win out of three reported rival cells. The paper itself states the rival numbers use a different bird's-eye-view grid definition and a different Lyft validation split and that a true comparison is not yet possible. Therefore the unqualified statements that the model outperforms all prior work and outperforms concurrent work are not supported: under non-identical settings no superiority ranking over prior work can be drawn, and the single largest-cell comparison shown points in the opposite direction. This weakens the prior-work part of claim C1; it does not overturn the internally-run comparisons against CNN, Frozen Encoder and OFT.",
    "verification_script": script1,
    "verification_stdout": out1,
    "related_flag_ids": []
  },
  {
    "violation_type": "other",
    "severity": "medium",
    "title": "'Slightly worse than lidar across all tasks' understates the Table 4 gaps, especially on Lyft",
    "summary": "Discussing the comparison with single-scan lidar, the paper says its camera-only model performs slightly worse across all tasks and only notes that it approaches lidar on drivable-area segmentation. The table itself shows the drivable-area gap is indeed small (70.81 versus 74.91), but the other gaps are much larger: lane boundary trails by about a fifth, nuScenes car and vehicle by roughly a fifth to a quarter, and Lyft car and vehicle by about 31 to 32 points, over 40% below the single-scan lidar scores. Describing that pattern as slightly worse across all tasks misstates how close the camera model is to lidar outside the one favourable task the text singles out.",
    "headline": "Calling the camera model only slightly behind lidar hides a very large gap on Lyft data",
    "impact_tier": "major",
    "claim_ids": ["C4"],
    "direction": "weakens",
    "anchors": [
      {"exact_quote": q("across all tasks, our architecture performs slightly worse than pointpillars trained with a single scan of LIDAR."), "location": "Experiments and Results > Benchmarking Against Oracle Depth", "source_kind": "text", "file_path": "parsed/paper.md"},
      {"exact_quote": q("at least on drivable area segmentation, we note that we approach the performance of LIDAR."), "location": "Experiments and Results > Benchmarking Against Oracle Depth", "source_kind": "text", "file_path": "parsed/paper.md"},
      {"exact_quote": q("| Oracle Depth (1 scan) | 74.91 | 25.12 | 40.26 | 44.48 | 74.96 | 76.16 |"), "location": "Table 4 (tab:maplidar), Oracle Depth (1 scan) row", "source_kind": "table", "file_path": "parsed/paper.md"},
      {"exact_quote": q("| Lift-Splat (Us) | 70.81 | 19.58 | 32.06 | 32.07 | 43.09 | 44.64 |"), "location": "Table 4 (tab:maplidar), Lift-Splat row", "source_kind": "table", "file_path": "parsed/paper.md"}
    ],
    "math_or_logic_trace": "Subtracting Lift-Splat from the single-scan oracle in Table 4 (tab:maplidar) gives gaps of 4.10 points on Drivable Area (5.47% below), 5.54 on Lane Boundary (22.05% below), 8.20 on nuScenes Car (20.37% below), 12.41 on nuScenes Vehicle (27.90% below), 31.87 on Lyft Car (42.52% below) and 31.52 on Lyft Vehicle (41.39% below). The Lyft Car gap is 31.87 / 4.10 = 7.77 times the Drivable Area gap that the text highlights as approaching lidar. A single description of being slightly worse across all tasks therefore fits only the drivable-area task; on the remaining five tasks the shortfall is between roughly one fifth and two fifths of the lidar score. The table numbers themselves support the conclusion that the camera model trails lidar on every task, so this distorts the size of the gap rather than reversing its direction.",
    "verification_script": script2,
    "verification_stdout": out2,
    "related_flag_ids": []
  },
  {
    "violation_type": "other",
    "severity": "medium",
    "title": "Map-segmentation wins over the internal baselines are claimed but no baseline map scores are shown anywhere",
    "summary": "The paper says it outperforms its baselines on all tasks, pointing to the object-segmentation table and a second table for map tasks, and repeats that the map results are in that second table. No such baseline map table appears in the paper: the only table containing the two map tasks (drivable area and lane boundary) compares Lift-Splat solely with the lidar oracle rows, with no CNN, Frozen Encoder or OFT scores for those tasks. As presented, the claim of beating the internal baselines on map segmentation has no supporting numbers anywhere in the paper, even though the object-segmentation wins and the lidar comparison are shown.",
    "headline": "The paper claims wins on map tasks too, but shows no rival map scores to support that claim",
    "impact_tier": "major",
    "claim_ids": ["C1", "C4"],
    "direction": "weakens",
    "anchors": [
      {"exact_quote": q("We outperform these baselines on all tasks, as shown in Tables \\ref{tab:obj} and \\ref{tab:map}."), "location": "Experiments and Results > Description of Baselines", "source_kind": "text", "file_path": "parsed/paper.md"},
      {"exact_quote": q("while results on the map segmentation tasks are in Table \\ref{tab:map}."), "location": "Experiments and Results > Segmentation", "source_kind": "text", "file_path": "parsed/paper.md"},
      {"exact_quote": q("On all benchmarks, we outperform our baselines."), "location": "Experiments and Results > Segmentation", "source_kind": "text", "file_path": "parsed/paper.md"},
      {"exact_quote": q("|  | Drivable Area | Lane Boundary | Car | Vehicle | Car | Vehicle |"), "location": "Table 4 (tab:maplidar), header row", "source_kind": "table", "file_path": "parsed/paper.md"},
      {"exact_quote": q("| Oracle Depth (1 scan) | 74.91 | 25.12 | 40.26 | 44.48 | 74.96 | 76.16 |"), "location": "Table 4 (tab:maplidar), Oracle Depth (1 scan) row", "source_kind": "table", "file_path": "parsed/paper.md"}
    ],
    "math_or_logic_trace": "The baselines section attributes the all-tasks claim to two tables, the object table and a map table, and the Segmentation section repeats that the map results are in the map table. The paper contains five tables in total; the only one with Drivable Area and Lane Boundary columns is the oracle-depth table (tab:maplidar), whose rows are Oracle Depth (1 scan), Oracle Depth (>1 scan) and Lift-Splat (Us). CNN, Frozen Encoder and OFT have no row there and no map scores appear in any other table. Hence the set of reported map-task comparisons is {Lift-Splat vs lidar oracle} only, and the proposition that Lift-Splat outperforms CNN, Frozen Encoder and OFT on map tasks is asserted with no supporting numbers. This does not affect the object-segmentation ordering in Table 1 or the oracle gaps in Table 4, which are shown; it leaves the all-tasks part of the claim unverifiable as written.",
    "verification_script": script3,
    "verification_stdout": out3,
    "related_flag_ids": []
  }
]

submission = {
  "new_tickets": tickets,
  "clean_audit_summary": None,
  "checks_performed": [
    "Triaged forensics.json: 0 flags across statcheck, grim, table_math, sample_drift, p_density, retractions, prompt_injection, seeded_rng and matrix_sem; the segmentation sections report no p-values, so there was nothing for statcheck to recheck, and the reported scores are pixel-overlap (IoU) values over a validation set rather than proportions of samples, so GRIM-style integer-count checks do not apply to them.",
    "Recomputed every ordering in Table 1 (tab:obj): Lift-Splat is numerically highest among the internally run CNN, Frozen Encoder and OFT baselines in all four object columns on both datasets, with margins over the strongest internal baseline (OFT) of 2.34 points (nuScenes Car), 2.02 (nuScenes Vehicles), 3.61 (Lyft Car) and 4.21 (Lyft Vehicles); those internal orderings check out as written.",
    "Cross-checked Table 1 against Table 4 (tab:maplidar): the four Lift-Splat object scores (32.06, 32.07, 43.09, 44.64) are identical in both tables, and the multi-scan oracle row is at or above the single-scan oracle row in all six Table 4 columns, so no cross-table transcription error was found.",
    "Checked the stated bird's-eye-view geometry: -50 to 50 metres in both axes with 0.5-metre cells gives 100 / 0.5 = 200 cells per axis, matching the stated 200 x 200 grid; the depth range 4.0 to 45.0 metres spaced by 1.0 metre gives 42 depth values if both endpoints are included.",
    "Computed all six single-scan-oracle gaps in Table 4 in points and as a percentage of the oracle score (see the second ticket), and all three available rival-work comparisons in Table 1 (see the first ticket).",
    "Audited the training-equivalence statements: the paper states an EfficientNet-B0 pretrained on ImageNet is used in all experiments for all models including baselines, that all cases train for 300k Adam steps, and that the CNN baseline was designed to have roughly the same number of parameters as the 14.3M-parameter Lift-Splat network; no per-baseline parameter counts or OFT voxel settings are given, so the size-match assertion for the CNN could not be independently verified from the paper, but no contradictory numbers are reported.",
    "Checked the stated splits: nuScenes validation is the standard split (6019 samples) and Lyft uses a custom split holding out 48 whole scenes (6048 samples), which avoids splitting a single scene across train and validation as described; the rival-work rows in Table 1 are flagged in the text as using a different Lyft split and grid definition.",
    "Searched the full text for seeds, repeated runs, standard deviations or error bars and found none reported; the roughly 2-point nuScenes margins over OFT therefore come with no variability information in the paper. This was recorded as an unverifiable-uncertainty limitation rather than ticketed, because without run-to-run data there is no concrete evidence that the ordering would reverse.",
    "Noted a wording slip in the task definitions: the sentence defining the Lyft vehicle class set repeats 'nuScenes' where the surrounding context indicates Lyft, but the class set itself is listed in full, so the intended definition is recoverable and this was not ticketed as a results-affecting flaw.",
    "Confirmed no replication code, checkpoints or seeds are present in the workspace, so the audit is limited to the paper text, tables and internal arithmetic consistency."
  ]
}

out_path = root / 'analysis/pkt_753221dfa9d9_submission.json'
out_path.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + '\n')
print('WROTE', out_path)
