import json, subprocess, sys, pathlib

root = pathlib.Path('/tmp/apr-swarm-work/paper_d7f5458381f6/data/papers/arxiv_2008_05711_94012762f1')
paper = (root/'parsed/paper.md').read_text()

def q(s):
    assert s in paper, f"QUOTE NOT FOUND: {s!r}"
    return s

def run_script(script):
    # standalone: must not read local files
    assert 'open(' not in script and 'parsed/' not in script and 'read_text' not in script
    out = subprocess.run([sys.executable, '-c', script], capture_output=True, text=True, check=True)
    return out.stdout.rstrip('\n')

script1 = '''# Numbers hardcoded from Table 5 (tab:planning): Lift-Splat, Lidar (1 scan), Lidar (10 scans).
lift_splat = {5: 15.52, 10: 19.94, 20: 27.99}
lidar_1_scan = {5: 19.27, 10: 28.88, 20: 41.93}
lidar_10_scans = {5: 24.99, 10: 35.39, 20: 49.84}
for name, values in [("Lift-Splat", lift_splat), ("Lidar (1 scan)", lidar_1_scan), ("Lidar (10 scans)", lidar_10_scans)]:
    print(name + ": top-1 accuracy <= top-5 accuracy = " + format(values[5], ".2f") + "%")
    print(name + ": top-20 miss rate = " + format(100.0 - values[20], ".2f") + "%")
print("The top-1 (argmax) event is a subset of the top-5 event, so the driven argmax trajectory's exact-template accuracy is bounded above by the top-5 value and is not reported directly.")
'''

script2 = '''# Numbers hardcoded from Table 5 (tab:planning): Lift-Splat, Lidar (1 scan), Lidar (10 scans).
lift_splat = {5: 15.52, 10: 19.94, 20: 27.99}
lidar_1_scan = {5: 19.27, 10: 28.88, 20: 41.93}
lidar_10_scans = {5: 24.99, 10: 35.39, 20: 49.84}
for k in (5, 10, 20):
    gain_10_vs_1 = lidar_10_scans[k] - lidar_1_scan[k]
    gap_to_1_scan = lidar_1_scan[k] - lift_splat[k]
    gap_to_10_scans = lidar_10_scans[k] - lift_splat[k]
    print(f"top-{k}: 10-scan minus 1-scan gain = {gain_10_vs_1:.2f} pp; Lift-Splat gap to 1-scan = {gap_to_1_scan:.2f} pp; gap to 10 scans = {gap_to_10_scans:.2f} pp")
'''

script3 = '''# Paper setup hardcoded: bird's-eye-view grid is -50 to 50 metres in both axes; trajectories are 5 seconds long.
# The trajectory-template figure plots template points past the 80 metre tick on its forward axis, so 80 m is used only as a lower-bound extent.
grid_limit_m = 50.0
horizon_s = 5.0
figure_extent_lower_bound_m = 80.0
speed_to_reach_grid_edge_mps = grid_limit_m / horizon_s
print(f"Straight-line average speed to reach the {grid_limit_m:.0f} m grid edge in {horizon_s:.0f} s: {speed_to_reach_grid_edge_mps:.2f} m/s")
print(f"Lower-bound plotted template extent past the 80 m tick exceeds the grid limit by at least {figure_extent_lower_bound_m - grid_limit_m:.0f} m")
print("The cost equation sums c_o(x, y) over trajectory points, but the stated setup provides no cost value or clipping rule outside [-50, 50] metres.")
'''

out1, out2, out3 = run_script(script1), run_script(script2), run_script(script3)
print(out1); print('---'); print(out2); print('---'); print(out3)

tickets = [
  {
    "violation_type": "other",
    "severity": "high",
    "title": "Reported planning score does not measure the trajectory that would actually be driven",
    "summary": "The paper says that at test time it chooses the highest-probability (argmax) template and acts on it, but Table 5 reports only whether the correct template appears somewhere in the top 5, top 10 or top 20. It does not report the accuracy or the geometric distance error of the single argmax trajectory that would actually be driven, and a miss by a few centimetres counts exactly the same as a miss by many metres. The numbers therefore support a relative ranking on this top-k score, but they do not by themselves show how well the driven trajectory matches the expert trajectory or whether it is safe.",
    "headline": "The planning score does not test the single trajectory the car would actually follow",
    "impact_tier": "major",
    "claim_ids": ["C5"],
    "direction": "weakens",
    "anchors": [
      {"exact_quote": q("During testing, we choose the argmax of this distribution and act according to the chosen template."), "location": "Shoot: Motion Planning, trajectory-template figure caption", "source_kind": "text", "file_path": "parsed/paper.md"},
      {"exact_quote": q("Since planning is framed as classification among a set of 1K template trajectories, we measure top-5, top-10, and top-20 accuracy."), "location": "Table 5 (tab:planning) caption", "source_kind": "table", "file_path": "parsed/paper.md"},
      {"exact_quote": q("At test time, we measure how well the network is able to predict the template that is closest to the ground truth trajectory under the L2 norm."), "location": "Experiments and Results > Motion Planning", "source_kind": "text", "file_path": "parsed/paper.md"},
      {"exact_quote": q("| Lift-Splat (Us) | 15.52 | 19.94 | 27.99 |"), "location": "Table 5 (tab:planning), Lift-Splat row", "source_kind": "table", "file_path": "parsed/paper.md"}
    ],
    "math_or_logic_trace": "Let A1 be the event that the argmax (top-1) template is the nearest template to the ground truth, and A5 and A20 the corresponding top-5/top-20 events. Then A1 is a subset of A5, which is a subset of A20, so P(A1) <= P(A5). From Table 5, P(A5) is 15.52% for Lift-Splat, 19.27% for lidar with 1 scan and 24.99% for lidar with 10 scans; hence the exact-template accuracy of the trajectory actually acted on is at most those values and is never reported. The top-20 miss rate for Lift-Splat is 100 - 27.99 = 72.01%. No distance (for example mean or final displacement error in metres), collision or rule-compliance measure for the argmax template is given, so a near-miss template and a far or unsafe template are indistinguishable in the reported score. This distorts the evidence for usable end-to-end planning, although it does not by itself overturn the reported top-k ordering.",
    "verification_script": script1,
    "verification_stdout": out1,
    "related_flag_ids": []
  },
  {
    "violation_type": "identification_flaw",
    "severity": "medium",
    "title": "Ten-scan lidar comparison mixes sensor type with extra time information the camera model is denied",
    "summary": "The camera model uses observations from a single timestamp and explicitly has no access to the car's speed, yet it must rank templates for 5-second trajectories, which encode how position evolves over time. The lidar with 10 scans row uses ten scans rather than one, so its larger gap to Lift-Splat partly reflects having repeated measurements over time (motion cues) that the single-timestamp camera model cannot use, not camera sensing alone. Lift-Splat still lags the 1-scan lidar row, so this does not erase the single-scan gap; it limits how the 10-scan gap should be interpreted.",
    "headline": "The strongest lidar row uses ten scans over time, while the camera model sees one moment without the car's speed",
    "impact_tier": "major",
    "claim_ids": ["C5"],
    "direction": "weakens",
    "anchors": [
      {"exact_quote": q("| Lidar (10 scans) | 24.99 | 35.39 | 49.84 |"), "location": "Table 5 (tab:planning), Lidar (10 scans) row", "source_kind": "table", "file_path": "parsed/paper.md"},
      {"exact_quote": q("| Lidar (1 scan) | 19.27 | 28.88 | 41.93 |"), "location": "Table 5 (tab:planning), Lidar (1 scan) row", "source_kind": "table", "file_path": "parsed/paper.md"},
      {"exact_quote": q("Our model does not have access to the speed of the car"), "location": "Motion Planning, qualitative-results figure caption", "source_kind": "text", "file_path": "parsed/paper.md"},
      {"exact_quote": q("instead of a single time step as we consider in this work."), "location": "Conclusion", "source_kind": "text", "file_path": "parsed/paper.md"},
      {"exact_quote": q("The trajectories that we generate are 5 seconds long spaced by 0.25 seconds."), "location": "Experiments and Results > Motion Planning", "source_kind": "text", "file_path": "parsed/paper.md"}
    ],
    "math_or_logic_trace": "From Table 5, moving lidar from 1 scan to 10 scans gains 24.99-19.27=5.72 pp at top-5, 35.39-28.88=6.51 pp at top-10 and 49.84-41.93=7.91 pp at top-20. The Lift-Splat gap grows accordingly: to 1-scan lidar it is 3.75, 8.94 and 13.94 pp, whereas to 10-scan lidar it is 9.47, 15.45 and 21.85 pp. The paper states the camera model works from a single time step and has no speed input, while a 5-second template encodes position as a function of time. The extra gain in the 10-scan row therefore bundles repeated temporal measurements together with the change of sensor, so the 10-scan gap cannot be attributed to camera versus lidar sensing alone. The 1-scan comparison remains like-for-like on this dimension and still shows a lag.",
    "verification_script": script2,
    "verification_stdout": out2,
    "related_flag_ids": []
  },
  {
    "violation_type": "other",
    "severity": "medium",
    "title": "Cost-map scoring is undefined in the paper for template points outside the stated 50-metre grid",
    "summary": "The implementation section states a bird's-eye-view grid from -50 to 50 metres in both axes, and planning scores a trajectory by looking up cost-map values at its points. But the trajectories are 5 seconds long and the template figure plots forward points past the 80-metre tick, well outside that square. The paper never states whether out-of-grid points are clipped to the edge, ignored, padded as zero, or scored on a larger planning map. As written, the scoring formula cannot be reproduced for those long templates, and the undisclosed choice could change their scores.",
    "headline": "Some scored trajectories run past the edge of the stated driving map, with no rule given for handling them",
    "impact_tier": "minor",
    "claim_ids": ["C5"],
    "direction": "weakens",
    "anchors": [
      {"exact_quote": q("we set bins in both $x$ and $y$ from -50 meters to 50 meters with cells of size 0.5 meters $\\times$ 0.5 meters."), "location": "Implementation > Architecture Details", "source_kind": "text", "file_path": "parsed/paper.md"},
      {"exact_quote": q("where $c_o(x, y)$ is defined by indexing into the cost map predicted given observations $o$ at location $x,y$"), "location": "Shoot: Motion Planning, cost-map probability definition", "source_kind": "text", "file_path": "parsed/paper.md"},
      {"exact_quote": q("The trajectories that we generate are 5 seconds long spaced by 0.25 seconds."), "location": "Experiments and Results > Motion Planning", "source_kind": "text", "file_path": "parsed/paper.md"},
      {"exact_quote": q("The set of template trajectories used for ``shooting'' onto the cost map that we use in our experiments are visualized in Figure \\ref{fig:trajs}."), "location": "Shoot: Motion Planning, trajectory-template figure introduction", "source_kind": "text", "file_path": "parsed/paper.md"}
    ],
    "math_or_logic_trace": "The stated grid covers 100 metres / 0.5 metres = 200 cells per axis, so a cost value c_o(x, y) exists in the stated setup only for x and y in [-50, 50] metres. A straight 5-second trajectory reaches the 50-metre forward edge at an average speed of only 50/5 = 10.00 m/s, and the template figure (introduced by the last anchor) plots forward template points past its 80-metre tick, at least 30 metres beyond the stated limit. The probability formula sums c_o over points of each template with no masking, clipping or padding term, and the paper gives no rule for points outside the square. Different undisclosed rules (drop the points, clamp to the edge cell, zero-padding, or a larger planning-only map) give different summed costs and hence different softmax probabilities and top-k outcomes for long/fast templates. This is a localized reproducibility gap; it does not by itself show the reported ordering is wrong.",
    "verification_script": script3,
    "verification_stdout": out3,
    "related_flag_ids": []
  }
]

submission = {
  "new_tickets": tickets,
  "clean_audit_summary": None,
  "checks_performed": [
    "Checked every Table 5 row for internal consistency: top-5 < top-10 < top-20 for lidar (1 scan), lidar (10 scans) and Lift-Splat, and computed all pairwise gaps in the verification scripts.",
    "Checked the nine Table 5 percentages against the stated nuScenes validation size of 6019 samples: each percentage corresponds to an integer count within two-decimal rounding (for example Lift-Splat top-5/top-10/top-20 correspond to 934/1200/1685 of 6019), so no impossible percentage was found on that assumption; the planning section itself does not restate its test-set size.",
    "Computed uniform-random top-k baselines over 1000 templates (0.5%, 1.0% and 2.0% for top-5/10/20): all reported Table 5 values are far above uniform guessing, so no arithmetic impossibility arises there.",
    "Triaged forensics.json (0 flags across statcheck, grim, table_math, sample_drift, p_density, retractions, prompt_injection, seeded_rng and matrix_sem) and confirmed there are no p-values in the motion-planning section to recheck.",
    "Verified template provenance as stated: K-Means templates with K=1000 were fit to ego trajectories from the nuScenes training set, so no test-set template fitting is stated in the paper.",
    "Audited the deployed-decision description (argmax template is acted on) against the reported top-5/top-10/top-20 metrics and the absence of any displacement-error metric for the argmax trajectory.",
    "Audited the camera-only versus lidar comparison for temporal information: single-timestamp/no-speed camera input versus 1-scan and 10-scan lidar rows, including the stated need for multiple time steps.",
    "Checked the stated -50 to 50 metre bird's-eye-view grid against the 5-second trajectory horizon and the forward extent shown in the trajectory-template figure, and searched the planning description for any out-of-grid handling rule (none stated).",
    "Noted that no replication code, checkpoints or seeds for the planning experiment are present in the workspace, so training-level reproduction was not possible and the audit is limited to the paper text, Table 5 and figures."
  ]
}

out_path = root/'analysis/pkt_64f8c2b9a0a3_submission.json'
out_path.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + '\n')
print('WROTE', out_path)
