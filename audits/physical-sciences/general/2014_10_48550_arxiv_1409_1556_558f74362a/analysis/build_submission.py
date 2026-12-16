import json, io, contextlib, pathlib

def run(script):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(script, {})
    return buf.getvalue().strip()

script_t1 = '''# Table 3: ConvNet performance at a single test scale (validation top-1/top-5 error, %).
# Rows grouped by training smallest side S. D has 16 weight layers, E has 19.
# S=256:        D 27.0/8.8,  E 27.3/9.0
# S=384:        D 26.8/8.7,  E 26.9/8.7
# jitter [256;512] (test Q=384): D 25.6/8.1, E 25.5/8.0
# Table 4: ConvNet performance at multiple test scales (validation, %).
# Fixed S=256: D 26.6/8.6, E 26.9/8.7; fixed S=384: D 26.5/8.6, E 26.7/8.6
# jitter:      D 24.8/7.5, E 24.8/7.5
# Positive (E minus D) means the 19-layer model has HIGHER error.
table3 = {
    "S=256": ((27.0, 8.8), (27.3, 9.0)),
    "S=384": ((26.8, 8.7), (26.9, 8.7)),
    "jitter": ((25.6, 8.1), (25.5, 8.0)),
}
table4 = {
    "S=256": ((26.6, 8.6), (26.9, 8.7)),
    "S=384": ((26.5, 8.6), (26.7, 8.6)),
    "jitter": ((24.8, 7.5), (24.8, 7.5)),
}
for name, table in (("Table 3", table3), ("Table 4", table4)):
    for scale, (d, e) in table.items():
        print(f"{name} {scale}: E minus D top-1 = {e[0]-d[0]:+.1f} pp, top-5 = {e[1]-d[1]:+.1f} pp")
'''

script_t2 = '''# Numbers are validation top-1 error (%) from Table 3 (single test scale).
# A: 11 weight layers, trained at S=256.
a_256 = 29.6
# D: 16 weight layers. E: 19 weight layers.
d_384 = 26.8
d_jitter = 25.6
e_384 = 26.9
e_jitter = 25.5
# Section 3.1 stages stated in the paper:
# (1) train at S=256; (2) initialise the S=384 network from the S=256
#     network with initial learning rate 1e-3; (3) fine-tune all layers
#     for multi-scale/jitter training from the S=384 model.
# Deeper networks also start from net A layers (see trace).
print(f"A at S=256 top-1 error: {a_256:.1f}%")
print(f"E with jitter top-1 error: {e_jitter:.1f}%")
print(f"Total A-to-E-jitter difference: {a_256-e_jitter:.1f} pp")
print(f"E jitter minus E at S=384: {e_384-e_jitter:.1f} pp improvement")
print(f"D to E within jitter models: {d_jitter-e_jitter:.1f} pp improvement")
print(f"E minus D within S=384 models: {e_384-d_384:+.1f} pp (positive means E is worse)")
print("Stages in the E jitter chain: S=256 train -> S=384 initialise -> jitter fine-tune = 3 stages")
print("No equal-extra-training fixed-scale control or stage iteration counts are reported")
'''

script_t3 = '''import math
# Table 3, single test scale, validation set (50,000 images, Section 4):
# A:     top-1 29.6%, top-5 10.4%
# A-LRN: top-1 29.7%, top-5 10.5%
n = 50000
for label, p_a, p_lrn in (("top-1", 0.296, 0.297), ("top-5", 0.104, 0.105)):
    diff_pp = (p_lrn - p_a) * 100
    se_pp = math.sqrt(p_a * (1 - p_a) / n) * 100
    se_diff_unpaired = math.sqrt(2) * se_pp
    print(f"{label}: A-LRN minus A = {diff_pp:.1f} pp; binomial SE for one rate = {se_pp:.3f} pp; "
          f"unpaired difference SE approx = {se_diff_unpaired:.3f} pp; difference/SE = {diff_pp/se_diff_unpaired:.2f}")
print("A paired comparison on the same images would need discordant-image counts, which are not reported.")
print("LRN was then dropped for deeper networks B-E without a deeper-network LRN test in Table 3.")
'''

script_t4 = '''# Table 5 (validation only): E, multi-crop & dense: top-1 24.4%, top-5 val. error 7.1%.
# Table 7: VGG 1 net (multi-crop & dense): top-5 val. 7.1%, top-5 test 7.0%.
# Table 7: VGG ILSVRC submission, 7 nets, dense: top-5 val. 7.5%, top-5 test 7.3%.
# Table 6: post-submission 2-net multi-crop & dense: top-5 test 6.8%.
# Section 4.2 text after Table 4 (which shows validation errors only):
# "the configuration E achieves 7.3% top-5 error" on the test set.
table5_e_combined_top5_val = 7.1
table7_single_top5_val = 7.1
table7_single_top5_test = 7.0
table7_seven_net_top5_test = 7.3
print("Section 4.2 attributes a 7.3% test error to configuration E (one network).")
print(f"Table 7 seven-network submission top-5 test error: {table7_seven_net_top5_test:.1f}%")
print(f"Table 7 one-network top-5 test error: {table7_single_top5_test:.1f}%")
print(f"Difference: {table7_seven_net_top5_test-table7_single_top5_test:.1f} pp")
print(f"Table 5 E multi-crop & dense top-5 value: {table5_e_combined_top5_val:.1f}% (validation column)")
print(f"Table 7 one-network top-5 validation value: {table7_single_top5_val:.1f}%")
print("Section 4.4 sentence 'achieves 7.1% error (model E, Table 5)' therefore cites a validation figure in a test-error paragraph.")
'''

script_t5 = '''# Section 4.1: shallow net (five 5x5 conv. layers replacing pairs of 3x3
# layers in B) "top-1 error ... 7% higher than that of B (on a center crop)".
# B has 10 conv. layers in Table 1, so 10/2 = 5 replacement layers: that count checks.
# But B's center-crop top-1 error is never reported. Table 3 B value below is a
# DIFFERENT protocol (dense single-scale, validation): 28.7% top-1.
b_conv_layers = 10
b_dense_top1_table3 = 28.7
print(f"Replacement layers: {b_conv_layers}/2 = {b_conv_layers//2} (matches 'five 5x5 conv. layers')")
print(f"B center-crop top-1 error in the paper: not reported")
print(f"B dense single-scale top-1 error in Table 3 (different protocol): {b_dense_top1_table3:.1f}%")
print(f"If '7% higher' meant relative and were (incorrectly) applied to 28.7: {b_dense_top1_table3*1.07:.1f}%")
print(f"If '7% higher' meant 7 percentage points and were (incorrectly) applied to 28.7: {b_dense_top1_table3+7:.1f}%")
print(f"Gap between the two readings: {(b_dense_top1_table3+7)-b_dense_top1_table3*1.07:.1f} pp")
print("No shallow-net top-1/top-5 value, B center-crop baseline, or shallow training details are tabulated.")
'''

def anchor(quote, location, kind="text"):
    return {"exact_quote": quote, "location": location, "source_kind": kind}

tickets = []

tickets.append({
    "violation_type": "identification_flaw",
    "severity": "high",
    "title": "19-layer E does not improve on 16-layer D at matched training/test scales in Tables 3-4",
    "headline": "The 19-layer network does not beat the 16-layer network at the same image size",
    "impact_tier": "major",
    "claim_ids": ["C1", "C3"],
    "direction": "weakens",
    "summary": "The paper says the error decreases as depth rises from 11 layers in network A to 19 layers in network E and only saturates at 19 layers. At matched settings in Table 3, network E (19 layers) is worse than network D (16 layers) when both are trained at smallest side 256 (top-1 error 27.3% versus 27.0%) and slightly worse at 384 (26.9% versus 26.8%); under scale jitter it is only 0.1 percentage points better. Table 4 at multiple test scales shows the same pattern: E is worse at fixed 256, worse on top-1 at fixed 384, and tied with D under jitter at 24.8% top-1 and 7.5% top-5. The improvement from 11 to 16 layers is clear, but an improvement from pushing depth all the way to 19 layers is not shown at matched settings.",
    "anchors": [
        anchor("Second, we observe that the classification error decreases with the increased ConvNet depth: from", "Section 4.1 Single Scale Evaluation, first paragraph on depth"),
        anchor("11 layers in A to 19 layers in E. Notably, in spite of the same depth, the configuration C (which", "Section 4.1 Single Scale Evaluation"),
        anchor("Table 3: ConvNet performance at a single test scale.", "Section 4.1, Table 3 caption", "table"),
        anchor("Table 4: ConvNet performance at multiple test scales.", "Section 4.2, Table 4 caption", "table"),
    ],
    "math_or_logic_trace": "Using E minus D (positive means E has higher error, i.e. is worse): Table 3 single-scale: S=256: +0.3 pp top-1, +0.2 pp top-5; S=384: +0.1 pp top-1, 0.0 pp top-5; jitter: -0.1 pp on both. Table 4 multi-scale: S=256: +0.3/+0.1 pp; S=384: +0.2/0.0 pp; jitter: 0.0/0.0 pp. So at every matched fixed-scale protocol the 19-layer model fails to improve on the 16-layer model, and under jitter it at best ties (Table 4) or improves by a single rounding unit, 0.1 pp (Table 3). This contradicts a monotonic decrease to 19 layers; 'saturates at 19' understates that saturation/reversal already appears in the 16-to-19 step at matched scales.",
    "verification_script": script_t1,
    "verification_stdout": run(script_t1),
    "related_flag_ids": [],
})

tickets.append({
    "violation_type": "identification_flaw",
    "severity": "high",
    "title": "Depth and scale-jitter comparisons are confounded by staged pre-training and fine-tuning",
    "headline": "Deeper and jitter-trained networks also got extra stages of training, so the causes are mixed together",
    "impact_tier": "major",
    "claim_ids": ["C1", "C3"],
    "direction": "weakens",
    "summary": "The paper frames depth as changed while other parameters are fixed, in a fair setting. In practice deeper networks were started from parts of the already-trained network A, the networks trained at image size 384 were started from networks already trained at 256, and the jitter-trained networks were then fine-tuned from the 384 models. The paper does not report an equal-extra-training control (for example, continuing a fixed-size model for the same extra iterations) or the iteration counts for these later stages. Improvements credited to depth up to 19 layers or to jitter alone may therefore partly reflect this head start and extra training. This does not erase the large improvement from 11 to 16 layers, but it weakens attribution of the smaller gains at 19 layers and for jitter.",
    "anchors": [
        anchor("we fix other parameters of the architecture, and steadily increase the", "Introduction, paragraph describing the depth study"),
        anchor("training deeper architectures, we initialised the first four convolutional layers and the last three fullyconnected layers with the layers of net A (the intermediate layers were initialised randomly). We did", "Section 3.1 Training, weight initialisation"),
        anchor("using S = 256. To speed-up training of the S = 384 network, it was initialised with the weights", "Section 3.1 Training, training image size"),
        anchor("pre-trained with S = 256, and we used a smaller initial learning rate of 10−3.", "Section 3.1 Training, training image size"),
        anchor("multi-scale models by fine-tuning all layers of a single-scale model with the same configuration,", "Section 3.1 Training, multi-scale training"),
        anchor("pre-trained with fixed S = 384.", "Section 3.1 Training, multi-scale training"),
    ],
    "math_or_logic_trace": "Stage chain actually used: (1) network A trained from random initialisation at S=256; deeper B-E networks initialised in their first four convolutional and last three fully-connected layers from trained A (intermediate layers random); (2) each S=384 network initialised from its S=256 network at initial learning rate 1e-3; (3) jitter/multi-scale models fine-tuned in all layers from the S=384 model. Arithmetic from Table 3: the total A-at-256 (29.6%) to E-with-jitter (25.5%) gap is 4.1 pp, but within jitter models the D-to-E gap is only 0.1 pp and within E the jitter-versus-384 gap is 1.4 pp; the latter coincides exactly with the extra fine-tuning stage, and the former with the extra depth stage. Because stage iteration counts and an equal-iterations fixed-scale continuation are absent, the 4.1 pp total and the 1.4 pp jitter step cannot be decomposed into depth, image-size curriculum, and extra training from the reported evidence.",
    "verification_script": script_t2,
    "verification_stdout": run(script_t2),
    "related_flag_ids": [],
})

tickets.append({
    "violation_type": "other",
    "severity": "medium",
    "title": "LRN conclusion rests on one 0.1-point single run and is then applied to deeper networks",
    "headline": "The test of one normalisation method comes down to a single tenth of a point",
    "impact_tier": "minor",
    "claim_ids": ["C1"],
    "direction": "weakens",
    "summary": "Network A and network A-LRN differ by only 0.1 percentage points on both measures in Table 3 (top-1 error 29.6% versus 29.7%; top-5 error 10.4% versus 10.5%) on the 50,000-image validation set. A simple binomial calculation gives a standard error of about 0.20 percentage points for a top-1 rate near 29.6%, and about 0.29 points for the difference of two independent rates, so a 0.1-point gap from a single training run is well within ordinary variation (a paired test on the same images could be sharper, but the paper reports neither paired counts nor repeated runs). The paper nevertheless drops this normalisation for all deeper networks B-E without testing it at those depths. The results are consistent with no benefit for network A, but they do not firmly prove no benefit at any depth.",
    "anchors": [
        anchor("First, we note that using local response normalisation (A-LRN network) does not improve on the", "Section 4.1 Single Scale Evaluation, LRN paragraph"),
        anchor("model A without any normalisation layers. We thus do not employ normalisation in the deeper", "Section 4.1 Single Scale Evaluation"),
        anchor("architectures (B–E).", "Section 4.1 Single Scale Evaluation"),
        anchor("validation (50K images)", "Section 4 Classification Experiments, Dataset paragraph"),
        anchor("Table 3: ConvNet performance at a single test scale.", "Section 4.1, Table 3 caption", "table"),
    ],
    "math_or_logic_trace": "Table 3: A top-1/top-5 = 29.6/10.4, A-LRN = 29.7/10.5, differences = +0.1/+0.1 pp on n=50,000. Binomial SE for p=0.296 is sqrt(0.296*0.704/50000)=0.204 pp; for p=0.104 it is 0.137 pp. The unpaired difference SEs are sqrt(2) times these, about 0.289 pp (top-1) and 0.193 pp (top-5), giving difference/SE ratios of about 0.35 and 0.52. This is a benchmark, not an exact paired test: the exact paired precision needs the discordant-image counts (one model right, the other wrong), which are not reported, and training-run variation is not reported either. The evidential point stands: a single 0.1 pp gap, extrapolated from the 11-layer A pair to B-E, cannot support a firm general conclusion.",
    "verification_script": script_t3,
    "verification_stdout": run(script_t3),
    "related_flag_ids": [],
})

tickets.append({
    "violation_type": "other",
    "severity": "low",
    "title": "Text attaches 7.3% and 7.1% to the wrong kind of result (ensemble/single, test/validation)",
    "headline": "Two headline percentages are attached to the wrong kind of result",
    "impact_tier": "minor",
    "claim_ids": ["C3", "C4"],
    "direction": "weakens",
    "summary": "After Table 4, which reports validation errors only, the text says that on the test set configuration E achieves a 7.3% top-5 error. In Tables 6 and 7, however, 7.3% is tabulated as the seven-network ILSVRC submission result, while the tabulated single-network test result is 7.0% (Section 4.5 also calls 7.0% the single-network test error). Similarly, Section 4.4 says the best single model achieves 7.1% error, citing Table 5, in a paragraph about test errors; Table 5's 7.1% is a validation top-5 error, and that model's test error in Table 7 is 7.0%. The tables themselves contain the correct figures and the ranking is unchanged, but as published the text mislabels which result each percentage belongs to (or relies on a separate test run that is never tabulated).",
    "anchors": [
        anchor("top-1/top-5 error (highlighted in bold in Table 4). On the test set, the configuration E achieves 7.3%", "Section 4.2 Multi-Scale Evaluation, paragraph after Table 4"),
        anchor("layers rather than all layers). The resulting ensemble of 7 networks has 7.3% ILSVRC test error.", "Section 4.4 ConvNet Fusion"),
        anchor("achieves 7.1% error (model E, Table 5).", "Section 4.4 ConvNet Fusion, final sentence"),
        anchor("top-5 val. error (%)", "Section 4.3, Table 5 column heading", "table"),
        anchor("result (7.0% test error), outperforming a single GoogLeNet by 0.9%. Notably, we did not depart", "Section 4.5 Comparison with the State of the Art"),
        anchor("VGG (ILSVRC submission, 7 nets, dense eval.)", "Section 4.5, Table 7 row label", "table"),
    ],
    "math_or_logic_trace": "Cross-check of the four printed values: Table 5, model E with multi-crop & dense: top-5 validation = 7.1%. Table 7, VGG 1 net multi-crop & dense: top-5 validation = 7.1%, top-5 test = 7.0%. Table 7, VGG ILSVRC submission (7 nets): top-5 test = 7.3%; Table 6 gives the same 7.3% for the 7-network submission and 7.0% for the post-submission 2-network dense ensemble. Hence the only tabulated 7.3% test results are seven-network ensembles, the only tabulated single-network test result is 7.0%, and the 7.1% cited from Table 5 is a validation figure. Section 4.2's single-configuration-E attribution of 7.3% on the test set is therefore not reconciled by any table in Sections 4.2-4.5.",
    "verification_script": script_t4,
    "verification_stdout": run(script_t4),
    "related_flag_ids": [],
})

tickets.append({
    "violation_type": "other",
    "severity": "medium",
    "title": "Shallow-versus-deep 5x5/3x3 comparison is unverifiable: no centre-crop baseline and ambiguous '7%'",
    "headline": "The shallow-network comparison gives a percentage without giving the starting error it is based on",
    "impact_tier": "minor",
    "claim_ids": ["C2"],
    "direction": "weakens",
    "summary": "The only direct shallow-versus-deep test reported replaces network B's paired 3x3 layers with five 5x5 layers and states that the shallow network's top-1 error was 7% higher than B's on a centre crop. The paper never reports B's centre-crop error, the shallow network's error, its top-5 error, or its training details in a table, and centre-crop testing differs from the dense testing used in Tables 3 and 4. The phrase '7% higher' is also ambiguous between 7 percentage points and 7% in relative terms, which differ by about 5 points if illustratively applied to B's tabulated dense value of 28.7% (itself a different protocol). This sentence therefore cannot be checked from the paper and cannot by itself confirm that deep small filters beat shallow large filters, although the separate C-versus-D comparison in Table 3 does support 3x3 over 1x1 layers at 16 layers.",
    "anchors": [
        anchor("The top-1 error of the shallow net was measured to be 7% higher than that", "Section 4.1 Single Scale Evaluation, shallow-network paragraph"),
        anchor("of B (on a center crop), which confirms that a deep net with small filters outperforms a shallow net", "Section 4.1 Single Scale Evaluation"),
        anchor("with larger filters.", "Section 4.1 Single Scale Evaluation"),
        anchor("Table 3: ConvNet performance at a single test scale.", "Section 4.1, Table 3 caption", "table"),
    ],
    "math_or_logic_trace": "Network B has 10 convolutional layers in Table 1, so replacing pairs gives 5 layers of 5x5, matching the text; that part checks. The quantitative claim does not: neither B's centre-crop top-1 error nor the shallow net's top-1 error is printed anywhere in Tables 1-7, and Table 3's B value (28.7% top-1) uses dense single-scale evaluation, not a centre crop. Illustrative arithmetic on 28.7% shows the unit ambiguity alone: relative reading 28.7 x 1.07 = 30.7%; percentage-point reading 28.7 + 7 = 35.7%; the readings differ by 5.0 pp. Without the baseline, protocol match, training details, and units, '7% higher' is an unverifiable assertion rather than tabulated evidence.",
    "verification_script": script_t5,
    "verification_stdout": run(script_t5),
    "related_flag_ids": [],
})

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Recomputed Table 1 depth counts (11, 11, 13, 16, 16, 19 weight layers) and Table 2 parameter counts from the layer lists in Table 1 (convolution sizes/channels plus fully-connected layers 25088-to-4096, 4096-to-4096, 4096-to-1000): totals round to 133, 133, 134, 138 and 144 million for A/A-LRN, B, C, D and E, matching Table 2.",
        "Checked the receptive-field arithmetic in Section 2.3: three stacked 3x3 layers give a 7x7 effective field, and 3*(3x3*C*C)=27*C*C weights versus 49*C*C for one 7x7 layer is 81.5% more, matching the text's '81% more'.",
        "Recomputed every matched Table 3 and Table 4 difference grouped by training scale and test protocol, including the D-versus-E steps at fixed 256, fixed 384 and jitter (used in the first ticket) and the jitter gains at a common test scale Q=384 in Table 3 (C: 0.8/0.5 pp, D: 1.2/0.6 pp, E: 1.4/0.7 pp top-1/top-5 versus fixed 384).",
        "Recomputed the Table 3 C-versus-D comparisons at the same 16-layer depth: D is better than C by 1.1/0.6 pp at fixed 256, 1.3/0.6 pp at fixed 384, and 1.7/0.7 pp under jitter (top-1/top-5), supporting the 3x3-over-1x1 sub-claim; C is better than B at fixed 256 by 0.6/0.5 pp.",
        "Recomputed Table 5 evaluation-technique differences: combining multi-crop & dense improves on dense by 0.4 pp top-1 for both D and E and by 0.3 pp (D) / 0.4 pp (E) top-5, while multi-crop alone ties dense on D top-5 (7.5% both) and improves E top-5 by 0.1 pp, so the combination claim is supported but the multi-crop-alone claim is measure-dependent.",
        "Recomputed Table 6 and Table 7 ensemble/competitor differences: 2-net VGG multi-crop & dense test error 6.8% versus GoogLeNet 7-net 6.7% (0.1 pp gap, 'competitive' wording matches); 1-net VGG test 7.0% versus 1-net GoogLeNet 7.9% (0.9 pp gap as printed in the text); 7-net submission test 7.3% in both tables.",
        "Triaged the deterministic forensics summary (0 flags) for this scope and confirmed that no replication materials were available to re-run training, so all checks above are recomputations from the printed tables and text; every ticket anchor was checked as an exact substring of the paper text.",
        "Checked the reporting of training stages in Section 3.1 against the comparisons in Section 4 (pre-initialisation from network A, S=256-to-384 initialisation, jitter fine-tuning from the 384 model, and the fully-connected-only fine-tuning exception for the submission's multi-scale D model in Section 4.4).",
    ],
}

out = pathlib.Path("/tmp/apr-swarm-work/paper_3c50db8a22c1/data/papers/10_48550_arxiv_1409_1556_558f74362a/analysis/pkt_b3c594c28615_submission.json")
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n")
print("wrote", out, "tickets", len(tickets))
for t in tickets:
    print("---", t["headline"])
    print(t["verification_stdout"])
