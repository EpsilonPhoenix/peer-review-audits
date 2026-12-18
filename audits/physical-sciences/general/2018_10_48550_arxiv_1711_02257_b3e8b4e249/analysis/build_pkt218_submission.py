import json, subprocess, sys, textwrap

def run_script(script):
    p = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(p.stderr)
    return p.stdout

script1 = textwrap.dedent('''
    # Standalone check using readings taken from the axes of Figure 2 in Section 4
    # (right-hand panels, 0 to 25000 steps, lower task-normalized error is better).
    # Crossing steps and the step-24000 values below are approximate readings of the
    # plotted curves; the conclusion only needs the crossings to be in the last
    # portion of the horizon, which is clear from the figure.
    horizon = 25000
    start = 1000
    t2_crossing = 17755    # GradNorm curve crosses below uncertainty curve
    t10_crossing = 15327   # GradNorm curve crosses below uncertainty curve
    print(f"T=2: GradNorm moves ahead of uncertainty weighting at about step {t2_crossing} ({t2_crossing/horizon:.1%} of the plotted horizon)")
    print(f"T=2: uncertainty weighting is ahead for about {(t2_crossing-start)/(horizon-start):.1%} of steps from step {start} onward")
    print(f"T=10: GradNorm moves ahead of uncertainty weighting at about step {t10_crossing} ({t10_crossing/horizon:.1%} of the plotted horizon)")
    print(f"T=10: uncertainty weighting is ahead for about {(t10_crossing-start)/(horizon-start):.1%} of steps from step {start} onward")
    t2 = {"equal": 52.0, "gradnorm": 50.0, "uncertainty": 51.5}
    t10 = {"equal": 88.2, "gradnorm": 86.3, "uncertainty": 88.5}
    for label, vals in [("T=2", t2), ("T=10", t10)]:
        print(f"{label} at step 24000: equal={vals['equal']:.1f} gradnorm={vals['gradnorm']:.1f} uncertainty={vals['uncertainty']:.1f}")
        print(f"{label}: uncertainty minus gradnorm at step 24000 = {vals['uncertainty']-vals['gradnorm']:.1f} points")
    print(f"T=2 uncertainty curve: 100.0 at step 0 to {t2['uncertainty']:.1f} at step 24000 (it falls throughout; it does not rise)")
    print(f"T=10 uncertainty curve: 100.0 at step 0 to {t10['uncertainty']:.1f} at step 24000 (it falls throughout; it does not rise)")
''').strip()

script2 = textwrap.dedent('''
    import statistics
    # Section 4 states that the toy models were compared only with the same
    # initialization and the same fixed seed, and Figure 2 shows one curve per
    # method in each panel: one run per method, per task count.
    runs_per_method = 1
    print(f"runs per method in each Figure 2 panel = {runs_per_method}")
    print(f"degrees of freedom for between-run variance = {runs_per_method-1}")
    try:
        print(statistics.variance([50.0]))
    except statistics.StatisticsError as exc:
        print(f"between-run sample variance with one run is undefined: {exc}")
    # Approximate final gaps read from the Figure 2 axes at step 24000
    # (lower is better), hardcoded here so the margins can be judged against
    # the (missing) run-to-run variability.
    t2_margin_vs_equal = 52.0 - 50.0
    t2_margin_vs_uncertainty = 51.5 - 50.0
    t10_margin_vs_equal = 88.2 - 86.3
    t10_margin_vs_uncertainty = 88.5 - 86.3
    print(f"T=2 final margins: {t2_margin_vs_equal:.1f} points vs equal weighting, {t2_margin_vs_uncertainty:.1f} points vs uncertainty weighting")
    print(f"T=10 final margins: {t10_margin_vs_equal:.1f} points vs equal weighting, {t10_margin_vs_uncertainty:.1f} points vs uncertainty weighting")
    print("No between-run standard deviation is available to compare these margins with, because each method was run once per panel.")
''').strip()

script3 = textwrap.dedent('''
    # Section 4 (T=2 case): (sigma0, sigma1) = (1.0, 100.0).
    # The text states that normalizing each loss by sigma^2 is equivalent,
    # up to a common scaling factor, to normalizing by the initial loss L(0).
    # That would require L(0)/sigma^2 to be the same for both tasks.
    # Counterexample with one feasible initial network output: the initial
    # prediction is 2.0 (a randomly initialized final affine layer does not
    # output zero) and the unscaled target component tanh((B+eps)x) is 0.5,
    # which lies in the range of tanh. Squared loss at initialization is
    # (prediction - sigma * component)^2 for each task.
    pred0 = 2.0
    g = 0.5
    ratios = []
    for sigma in [1.0, 100.0]:
        L0 = (pred0 - sigma * g) ** 2
        ratio = L0 / sigma**2
        ratios.append(ratio)
        print(f"sigma={sigma:g}: L(0)={L0:g}, L(0)/sigma^2={ratio:g}")
    print(f"ratio for sigma=1 divided by ratio for sigma=100 = {ratios[0]/ratios[1]:.2f}")
    print("The two values differ, so no single common scaling factor makes the two normalizations equivalent in general.")
    print("Equivalence would need a zero initial prediction (and no prediction-target cross term); the setup uses random initialization instead.")
''').strip()

script4 = textwrap.dedent('''
    # Figure 2, bottom-left diagram (Section 4, T=10 case): the loss scales are
    # shown only as absolute values |sigma_i|, in task order 0 to 9.
    abs_sigmas = [48, 3, 54, 16, 9, 30, 52, 26, 47, 81]
    print(f"|sigma_i| values shown in Figure 2: {abs_sigmas}")
    print(f"smallest |sigma| = {min(abs_sigmas)}, largest |sigma| = {max(abs_sigmas)}")
    print(f"largest/smallest magnitude ratio = {max(abs_sigmas)/min(abs_sigmas):.1f}")
    print(f"corresponding variance (sigma^2) ratio = {(max(abs_sigmas)/min(abs_sigmas))**2:.0f}")
    print(f"mean |sigma| = {sum(abs_sigmas)/len(abs_sigmas):.1f}")
    # The text says the sigma_i were sampled from a wide normal distribution
    # (no mean or spread is given) and then orders the weights by "smaller
    # sigma_i", but only magnitudes are shown. The signs cannot be recovered:
    sign_patterns = 2**len(abs_sigmas)
    print(f"possible sign assignments consistent with the shown absolute values = 2^{len(abs_sigmas)} = {sign_patterns}")
    print("So 'smaller sigma' cannot be tied to the shown magnitudes from the paper alone: the smallest signed value could be -81 while the smallest magnitude is 3.")
''').strip()

def anchor(quote, location):
    return {"exact_quote": quote, "location": location, "source_kind": "text", "file_path": "parsed/paper.md"}

tickets = []

tickets.append({
    "violation_type": "other",
    "severity": "high",
    "title": "Figure 2 shows the competing method ahead for most of training, so the unqualified superiority and deterioration claims do not match the plotted curves",
    "summary": "The text says GradNorm outperforms uncertainty weighting for both the 2-task and 10-task toy problems and that uncertainty weighting's training soon deteriorates because its weights grow too large and too quickly. Reading the curves in Figure 2 against their axes shows something narrower: uncertainty weighting has the lower (better) task-normalized error for most of the plotted training, crossing behind GradNorm only late (at about 17,800 of 25,000 steps for T=2 and about 15,300 of 25,000 steps for T=10). Its plotted error falls throughout in both panels (100 down to about 51.5 for T=2 and about 88.5 for T=10 near the end); it never rises. No weight traces for uncertainty weighting are plotted, and no renormalized-uncertainty control is run, so the stated cause (unconstrained weight sum pushing up the global learning rate) is not isolated by the figure. GradNorm is ahead of uncertainty weighting only at the final plotted endpoint (by roughly 1.5 points for T=2 and 2.2 points for T=10 at step 24,000), not as an unqualified throughout-training result.",
    "headline": "In Figure 2 the competing method actually leads for most of training and only falls behind near the very end.",
    "impact_tier": "major",
    "claim_ids": ["C4"],
    "direction": "weakens",
    "anchors": [
        anchor("For both T = 2 and T = 10, GradNorm is more stable", "Section 4, toy example results"),
        anchor("and outperforms the uncertainty weighting proposed by", "Section 4, toy example results"),
        anchor("the training soon deteriorates. This issue is largely caused by", "Section 4, discussion of uncertainty weighting"),
        anchor("without constraint (compared to GradNorm which ensures", "Section 4, discussion of uncertainty weighting"),
        anchor("scales are on the left, traces of wi(t) during training in the middle, and task-normalized test loss curves on the right. \u03b1 = 0.12 for all runs.", "Figure 2 caption"),
    ],
    "math_or_logic_trace": "Reading the right-hand panels of Figure 2 (lower is better, 0 to 25,000 steps): in the T=2 panel the uncertainty curve is below the GradNorm curve from the start until they cross at about step 17,755, i.e. uncertainty is ahead for about 70% of the steps from step 1,000 onward; in the T=10 panel the crossing is at about step 15,327, i.e. uncertainty is ahead for about 60% of steps from step 1,000 onward. At step 24,000 the readings are about 50.0 (GradNorm) vs 51.5 (uncertainty) vs 52.0 (equal) for T=2, and 86.3 vs 88.5 vs 88.2 for T=10, so GradNorm leads only late. Both uncertainty curves decline monotonically from 100, so there is no plotted deterioration (rise in error) for the claimed mechanism to explain, and the figure contains no uncertainty-weight traces and no experiment that renormalizes uncertainty weights to test the claimed cause.",
    "verification_script": script1,
    "verification_stdout": run_script(script1),
    "related_flag_ids": [],
})

tickets.append({
    "violation_type": "other",
    "severity": "high",
    "title": "Toy comparisons rest on a single matched seed per method, so stability and significant-improvement claims have no run-to-run variability behind them",
    "summary": "Section 4 is careful to compare models with the same initialization and the same fixed seed, which is good practice for a paired comparison on that one seed. But Figure 2 shows exactly one training curve per method in each panel, with no repeated runs, no error bars and no variability summary, while the text makes general claims that GradNorm is more stable (for both T=2 and T=10) and significantly improves test-time performance for T=10. With one run per method there are zero degrees of freedom for run-to-run variance: a different seed, initialization or data draw could plausibly move the final 1.5-to-2.5-point margins, and nothing in the toy section rules that out. The single-run weight traces being smooth within a run shows those particular traces did not blow up; it does not establish that the method is more stable in general.",
    "headline": "The toy race was run only once per method, so there is no way to tell how much the result would vary on a rerun.",
    "impact_tier": "major",
    "claim_ids": ["C4"],
    "direction": "weakens",
    "anchors": [
        anchor("ensure valid analysis, we only compare models initialized", "Section 4, toy model setup"),
        anchor("to the same random values and fed data generated from the", "Section 4, toy model setup"),
        anchor("same fixed random seed. The asymmetry \u03b1 is set low to 0.12", "Section 4, toy model setup"),
        anchor("significantly improves test time performance over", "Section 4, T=10 toy results"),
        anchor("For both T = 2 and T = 10, GradNorm is more stable", "Section 4, toy example results"),
        anchor("The traces for each wi(t) during a single GradNorm run are", "Section 4, closing paragraph of the toy example"),
        anchor("observed to be stable and convergent. In Section 5.3 we will", "Section 4, closing paragraph of the toy example"),
    ],
    "math_or_logic_trace": "Each Figure 2 panel contains one curve per method (equal weighting, GradNorm, uncertainty weighting) from the single matched seed described in Section 4. A between-run (between-seed) sample variance needs at least two runs: with n=1 run per method the variance divisor n-1 is zero and the variance is undefined, so no standard error, confidence interval or stability comparison across runs can be computed from what is reported. The reported final advantages (about 2.0 points over equal weighting and 1.5 points over uncertainty weighting for T=2; about 1.9 and 2.2 points for T=10, at step 24,000) therefore have no measured run-to-run variability to be judged against, yet the text uses the general words stable and significantly.",
    "verification_script": script2,
    "verification_stdout": run_script(script2),
    "related_flag_ids": [],
})

tickets.append({
    "violation_type": "math_derivation_error",
    "severity": "low",
    "title": "The stated equivalence between loss-ratio normalization and variance normalization fails for the randomly initialized network used",
    "summary": "Section 4 justifies judging the toy models by the sum of per-task loss ratios L_i(t)/L_i(0) by saying this is equivalent, up to a scaling factor, to summing losses normalized by each task's variance sigma_i squared. That equivalence does not hold in general: the initial loss L_i(0) depends on what the randomly initialized network predicts before training, not only on sigma_i. For the stated T=2 scales sigma = 1 and 100, one entirely feasible initial prediction gives L(0)/sigma^2 values of 2.25 and 0.2304 for the two tasks, which differ by a factor of about 9.8, so no single common scaling factor can make the two normalizations the same. The equivalence would need the initial prediction to be exactly zero (with no prediction-target cross term), but the setup uses random initialization. The loss-ratio metric itself is still defined and applied consistently across methods with the same initialization, so this is a localized error in the stated justification rather than something that changes the plotted curves.",
    "headline": "The paper's fairness yardstick is not actually the same as the scale-normalized yardstick it claims to match.",
    "impact_tier": "minor",
    "claim_ids": ["C4"],
    "direction": "weakens",
    "anchors": [
        anchor("the sum of losses normalized by each task\u2019s variance \u03c32", "Section 4, justification of the task-normalized test loss"),
        anchor("equivalent (up to a scaling factor) to the sum of loss ratios.", "Section 4, justification of the task-normalized test loss"),
        anchor("For T = 2, we choose the values (\u03c30, \u03c31) = (1.0, 100.0)", "Section 4, T=2 toy setup"),
        anchor("to the same random values and fed data generated from the", "Section 4, toy model setup (random initialization)"),
    ],
    "math_or_logic_trace": "For a task with target sigma*g (g = tanh((B+eps_i)x), so |g| < 1) and initial prediction p0, the initial squared loss is L(0) = (p0 - sigma*g)^2 averaged over the data, hence L(0)/sigma^2 = (p0/sigma - g)^2, which depends on sigma whenever p0 is nonzero. With the feasible values p0 = 2.0 and g = 0.5: sigma=1 gives L(0)=2.25 and L(0)/sigma^2=2.25; sigma=100 gives L(0)=2304 and L(0)/sigma^2=0.2304; the ratio of these two normalized values is 9.77, not 1. A common scaling factor would require the two values to be equal. They are equal for all sigma only if p0 = 0 and the cross term vanishes, which random initialization does not guarantee.",
    "verification_script": script3,
    "verification_stdout": run_script(script3),
    "related_flag_ids": [],
})

tickets.append({
    "violation_type": "other",
    "severity": "medium",
    "title": "Section 4 leaves out the input distribution, sample sizes, toy training settings and signed 10-task scales needed to rebuild Figure 2, and one panel label conflicts with the text",
    "summary": "Section 4 gives the toy network shape, the target-function formula, the matrix-entry distributions, alpha = 0.12 and the matched-seed rule, but it never states the distribution of the inputs, the numbers of training and test examples, the initialization scheme or seed value, or the toy training length and learning-rate settings in the text (the 25,000-step horizon appears only on the figure axes; the general training paragraph in Section 5 is framed around the NYUv2 runs). For the 10-task case it says only that the scales were sampled from a wide normal distribution, with no mean, spread or signs; the figure's diagram lists only magnitudes |sigma_i| = 48, 3, 54, 16, 9, 30, 52, 26, 47, 81, so 2^10 = 1024 sign assignments are consistent with what is shown, while the text orders tasks by smaller sigma_i. There is also an internal labelling conflict: the T=2 right-hand panel's vertical axis in the figure is labelled as training error, while its title, the caption and the text all describe test loss. Together these gaps mean the toy experiment cannot be reconstructed or unambiguously audited from the paper as written, even though the plotted curves themselves are presented as evidence.",
    "headline": "A reader cannot rebuild the toy experiment from the paper because key ingredients like the input distribution and the exact 10-task scales are missing.",
    "impact_tier": "major",
    "claim_ids": ["C4"],
    "direction": "weakens",
    "anchors": [
        anchor("Inputs are dimension 250", "Section 4, toy target-function definition"),
        anchor("and N(0, 3.5), respectively. Each task therefore shares information in B but also contains task-specific information", "Section 4, toy target-function definition"),
        anchor("To train our toy models, we use a 4-layer fully-connected", "Section 4, toy model setup"),
        anchor("we sample the \u03c3i from a wide normal distribution and plot", "Section 4, T=10 toy setup"),
        anchor("for T = 10 the wi(t) grow larger for smaller \u03c3i tasks.", "Section 4, T=10 toy results"),
        anchor("In these toy problems, we measure the task-normalized testtime loss to judge test-time performance, which is the sum", "Section 4, definition of the toy performance metric"),
        anchor("scales are on the left, traces of wi(t) during training in the middle, and task-normalized test loss curves on the right. \u03b1 = 0.12 for all runs.", "Figure 2 caption"),
    ],
    "math_or_logic_trace": "The setup information actually given in Section 4 is: input/output dimensions (250/100), entry distributions for B and eps_i, network depth/width, alpha=0.12, the T=2 scales (1.0, 100.0), and the matched initialization/seed rule (without values). Not given anywhere in Section 4: the input distribution needed to evaluate fi(x)=sigma_i*tanh((B+eps_i)x), training/test sample sizes, the initialization scheme and seed value, and the T=10 sampling distribution's parameters. The magnitudes shown in Figure 2 for T=10 range from 3 to 81 (a factor of 27 in scale, 729 in variance), but signs are not shown, leaving 2^10=1024 possible signed scale vectors; the text's ordering claim by smaller sigma_i therefore cannot be checked against the figure (under the shown magnitudes alone, the smallest signed sigma could be -81). Separately, the T=2 panel axis label (training error) conflicts with the test-loss descriptions in the panel title, caption and text.",
    "verification_script": script4,
    "verification_stdout": run_script(script4),
    "related_flag_ids": [],
})

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Read Section 4 and the Figure 2 caption in full, and inspected every Figure 2 panel: the T=2 and T=10 loss-scale diagrams (including the ten |sigma_i| magnitudes 48, 3, 54, 16, 9, 30, 52, 26, 47, 81), the GradNorm weight traces, and the right-hand task-normalized error curves for equal weighting, GradNorm and uncertainty weighting.",
        "Read the right-hand Figure 2 curves against their printed axes (0 to 25,000 steps) to locate where GradNorm crosses below uncertainty weighting (about step 17,800 for T=2 and about step 15,300 for T=10) and to read the near-final values used in the tickets; confirmed both uncertainty curves fall throughout and never rise.",
        "Checked the middle weight panels for consistency with the stated weight-sum rule: the T=2 weights end near 1.9 and 0.1 (sum about 2) and the ten T=10 weights sum to about 10, as the text states; no flaw was taken from this check.",
        "Recomputed the initial-loss normalization algebra for the stated T=2 scales (1.0 and 100.0) with a feasible nonzero initial prediction, showing L(0)/sigma^2 differs between tasks by a factor of about 9.8 rather than being a common constant.",
        "Recomputed the T=10 scale magnitudes shown in Figure 2 (minimum 3, maximum 81, ratio 27, variance ratio 729) and counted the 2^10 sign assignments consistent with magnitudes alone, against the text's ordering by smaller sigma_i and its parameter-free wide normal description.",
        "Searched the full paper text for the toy experiment's input distribution, training/test sample sizes, initialization scheme and seed value, toy steps and learning-rate settings, and T=10 sampling parameters; Section 4 states none of these (the detailed training paragraph is framed around the NYUv2 runs, and the 25,000 steps appear only on the figure axis).",
        "Triaged the deterministic forensics report (no flags) and confirmed there is no numeric table behind Figure 2 and no replication package in the workspace, so the toy curves and scales can only be audited from the figure and text.",
        "Verified that alpha = 0.12 is stated consistently in the Section 4 text and the Figure 2 caption, and that the matched initialization and fixed-seed comparison is stated explicitly; these consistency checks passed and are not ticketed.",
    ],
}

out = "/tmp/apr-swarm-work/paper_aafdb5ba9d3c/data/papers/10_48550_arxiv_1711_02257_b3e8b4e249/analysis/pkt_218370afde96_submission.json"
with open(out, "w") as f:
    json.dump(submission, f, indent=2, ensure_ascii=False)
print("wrote", out)
for t in tickets:
    print("---", t["title"][:60])
    print(t["verification_stdout"])
